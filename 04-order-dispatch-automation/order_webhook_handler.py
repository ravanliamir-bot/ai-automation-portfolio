"""Lean Order-to-Dispatch Micro-Automation Webhook Handler.

Connects storefront order webhooks to a Google Sheets ledger and dispatches
instant seller fulfillment alerts using sanitized REDACTED_* placeholders.
"""

from __future__ import annotations

import hashlib
import hmac
import json
import os
from typing import Any, Dict, Tuple

WEBHOOK_SECRET = os.getenv("WEBHOOK_SECRET", "REDACTED_WEBHOOK_SECRET")
SHEETS_SPREADSHEET_ID = os.getenv("SHEETS_SPREADSHEET_ID", "REDACTED_SHEET_ID")
ALERT_BOT_TOKEN = os.getenv("ALERT_BOT_TOKEN", "REDACTED_BOT_TOKEN")
SELLER_CHAT_ID = os.getenv("SELLER_CHAT_ID", "REDACTED_CHAT_ID")


def verify_hmac_signature(raw_body: bytes, signature_header: str) -> bool:
    """Verify incoming webhook authenticity using constant-time HMAC-SHA256."""
    expected = hmac.new(
        WEBHOOK_SECRET.encode("utf-8"),
        raw_body,
        hashlib.sha256,
    ).hexdigest()
    return hmac.compare_digest(expected, signature_header.strip())


def normalize_order_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Extract only non-PII operational fields required for dispatch."""
    return {
        "order_id": str(payload["order_id"]),
        "sku": str(payload.get("sku", "UNKNOWN_SKU")),
        "quantity": int(payload.get("quantity", 1)),
        "total_amount": float(payload.get("total_amount", 0.0)),
        "currency": str(payload.get("currency", "USD")),
        "fulfillment_status": "PENDING_DISPATCH",
    }


def append_to_sheets_ledger(order_row: Dict[str, Any]) -> Dict[str, Any]:
    """Stubbed Google Sheets append call using REDACTED_* configuration."""
    return {
        "spreadsheet_id": SHEETS_SPREADSHEET_ID,
        "range": "Orders!A:F",
        "appended_row": [
            order_row["order_id"],
            order_row["sku"],
            order_row["quantity"],
            order_row["total_amount"],
            order_row["currency"],
            order_row["fulfillment_status"],
        ],
    }


def send_seller_dispatch_alert(order_row: Dict[str, Any]) -> Dict[str, Any]:
    """Format an instant seller alert payload without exposing customer PII."""
    message = (
        f"New Order Ready for Dispatch | ID: {order_row['order_id']} | "
        f"SKU: {order_row['sku']} (x{order_row['quantity']})"
    )
    return {
        "bot_token": ALERT_BOT_TOKEN,
        "chat_id": SELLER_CHAT_ID,
        "text": message,
    }


def handle_order_webhook(
    raw_body: bytes, signature_header: str
) -> Tuple[int, Dict[str, Any]]:
    """Process an incoming order webhook end-to-end."""
    if not verify_hmac_signature(raw_body, signature_header):
        return 401, {"error": "Invalid webhook signature"}

    payload = json.loads(raw_body.decode("utf-8"))
    if "order_id" not in payload:
        return 422, {"error": "Missing required field: order_id"}

    normalized = normalize_order_payload(payload)
    ledger_receipt = append_to_sheets_ledger(normalized)
    alert_receipt = send_seller_dispatch_alert(normalized)
    return 200, {
        "status": "processed",
        "order_id": normalized["order_id"],
        "ledger": ledger_receipt,
        "alert": alert_receipt,
    }


if __name__ == "__main__":
    sample = json.dumps(
        {"order_id": "ORD-9001", "sku": "ITEM-42", "quantity": 2}
    ).encode("utf-8")
    sig = hmac.new(WEBHOOK_SECRET.encode("utf-8"), sample, hashlib.sha256).hexdigest()
    status_code, result = handle_order_webhook(sample, sig)
    print(status_code, json.dumps(result, indent=2))
