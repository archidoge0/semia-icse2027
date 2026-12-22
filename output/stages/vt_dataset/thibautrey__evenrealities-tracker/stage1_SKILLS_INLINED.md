---
name: evenrealities-tracker
description: Automate Evenrealities order monitoring (daily checks, status history, change-only alerts). Uses fast-browser-use to fill the tracker form, compare statuses, and notify Telegram only when something changes, while logging everything into `memory/evenrealities-status-history.json`.
---

# Evenrealities Order Tracker

## Summary

- **Automatic monitoring**: checks each saved order every morning at 9 AM using `memory/evenrealities-orders.json`.
- **Signal-only alerts**: Telegram notifications are sent only when an order's status changed since the last run.
- **Persistent history**: every order keeps the last known status plus timestamp so you can spot regressions.
- **Scriptable CLI**: `python3 scripts/tracker.py [--check|--config|--history]` lets you run the tracker or inspect config/history on demand.
- **Multi-shipment support**: Orders can have multiple shipments (e.g., smart rings with optional sizing kits).

The script quietly polls https://track.evenrealities.com, recomputes each order's status, and only speaks up when there's a meaningful change.

## Prerequisites & Installation

**System requirements:**
- Python 3.7+
- ~300-500MB disk space (for Playwright browser binaries)
- Internet access (to reach track.evenrealities.com)

**Install dependencies:**

```bash
# Install Python packages
pip install -r skills/evenrealities-tracker/requirements.txt

# Install Playwright browsers (one-time, required for browser automation)
playwright install
```

**Security notes:**
- Playwright will download chromium binaries (~300-500MB)
- Review Playwright's installation docs: https://playwright.dev/python/docs/intro
- No credentials are embedded in the script — it only accesses public tracking pages
- Telegram notifications are handled by OpenClaw cron delivery mechanism (not in script)
- All sensitive files (history, config) are stored locally in `memory/` directory

## Understanding Evenrealities Smart Ring Orders

Evenrealities manufactures **smart rings** in different sizes. When ordering, customers can optionally request a **sizing kit** — a collection of all sizes to try on and find the correct fit.

### Order Workflow

1. **Order 1: Sizing Kit (Optional)**
   - Customer receives ring in all available sizes
   - Status tracked separately from main order
   - Typically ships first

2. **Order 2: Final Ring (After Sizing)**
   - Once customer determines correct size, they return to Evenrealities
   - Specify the correct size on the order tracking page
   - Final ring ships separately with the customer's size
   - Typically ships after sizing kit is returned/processed

### How This Affects Tracking

- **Single Shipment Orders**: Only one status to track (no sizing kit requested)
  - Example: Direct purchase of known size → Single "SHIPPED" status

- **Multi-Shipment Orders**: Two separate shipments with independent statuses
  - Sizing kit shipment: `PROCESSING` → `SHIPPED`
  - Final ring shipment: `PENDING` (waiting for size confirmation) → `PROCESSING` → `SHIPPED`

### Important Note

The tracker will show the **combined order status** — if the order has been split into multiple shipments:
- First shipment status (sizing kit or direct ring)
- You may see: "SHIPPED (sizing kit received, waiting for final ring)"

Monitor both statuses for complete visibility of your order fulfillment.

## Quick Start

### 1. Set Up Orders Configuration

Copy the example file and add your orders:

```bash
cp skills/evenrealities-tracker/references/evenrealities-orders-example.json \
   memory/evenrealities-orders.json
```

Edit `memory/evenrealities-orders.json`:

```json
{
  "orders": [
    {
      "email": "your-email@example.com",
      "order_id": "ORD-123456"
    },
    {
      "email": "another-email@example.com",
      "order_id": "ORD-789012"
    }
  ]
}
```

### 2. Create Daily Cron Job

```bash
clawdbot cron add \
  --name "Evenrealities order check" \
  --schedule "0 9 * * *" \
  --task "python3 /Users/thibautrey/clawd/skills/evenrealities-tracker/scripts/tracker.py --check"
```

That's it! The cron will run every morning at 9 AM.

## How It Works

**Daily Flow (9 AM):**

1. Script loads your orders from `memory/evenrealities-orders.json`
2. For each order, uses browser automation to:
   - Navigate to https://track.evenrealities.com
   - Enter email + order number
   - Click confirm
   - Extract status text
3. Compares status against history
4. **If changed:** Sends Telegram notification
5. **If unchanged:** Silent (no notification)
6. Updates `memory/evenrealities-status-history.json`

## Commands

### Check All Orders Now

```bash
python3 scripts/tracker.py --check
```

Output example:
```
🔍 Checking 2 order(s)...
============================================================

📦 Checking: user@example.com / Order #ORD-123456
   Status: SHIPPED
   (No change)

📦 Checking: other@example.com / Order #ORD-789012
   Status: PROCESSING
   ✨ CHANGED: PENDING → PROCESSING

✨ 1 change(s) detected!
   📦 ORD-789012: PENDING → PROCESSING
```

### Show Configuration

```bash
python3 scripts/tracker.py --config
```

### Show Status History

```bash
python3 scripts/tracker.py --history
```

## Configuration Files

### evenrealities-orders.json

Location: `memory/evenrealities-orders.json`

```json
{
  "orders": [
    {
      "email": "email@example.com",
      "order_id": "ORD-123456"
    }
  ]
}
```

**Fields:**
- `email`: Email used for tracking
- `order_id`: Order number (format: ORD-XXXXXX or similar)

Add as many orders as needed.

### evenrealities-status-history.json

Location: `memory/evenrealities-status-history.json` (auto-generated)

```json
{
  "email@example.com:ORD-123456": {
    "email": "email@example.com",
    "order_id": "ORD-123456",
    "status": "SHIPPED",
    "last_checked": "2026-02-02T09:00:00.000Z"
  }
}
```

Updated automatically on each run.

## Notifications

### When You Get Notified

✨ **Status CHANGED** → Telegram message sent

Example notification:
```
📦 Order Update!

Order: ORD-789012
Email: user@example.com
Previous: PENDING
New: PROCESSING
Time: 2026-02-02 09:00 AM
```

### When You DON'T Get Notified

✓ Status unchanged
✓ First check (no previous status to compare)
✓ No orders configured

## Browser Automation (Playwright)

The skill uses **Playwright** (direct, not via fast-browser-use) for browser automation:

1. Navigate to https://track.evenrealities.com
2. Fill email field (validated before use)
3. Fill order ID field (validated before use)
4. Click confirmation button
5. Wait 1-2 seconds for page response
6. Extract status text from result
7. Close browser gracefully

**Why Playwright directly?**
- Dedicated, well-tested library for headless browser control
- No extra skill dependencies needed
- Direct access to page content and timing control

**Security:**
- Email and order ID are validated before being sent to the browser
- No sensitive credentials passed to browser
- Browser session is ephemeral (created/destroyed per check)

## Workflow

**Setup (one-time):**
1. Copy orders example
2. Edit with your orders
3. Create cron job

**Daily (automatic):**
1. 9 AM: Cron triggers
2. Script checks all orders
3. Compares to yesterday's status
4. If changed: You get notified
5. History updated

**Maintenance:**
- Add/remove orders: Edit `memory/evenrealities-orders.json`
- Check manually anytime: `python3 scripts/tracker.py --check`
- Review history: `python3 scripts/tracker.py --history`

## Troubleshooting

### "No orders configured"

Create/edit `memory/evenrealities-orders.json` with at least one order.

### "Failed to fetch status"

- Check that https://track.evenrealities.com is accessible
- Verify email and order ID are correct
- Browser automation might need adjustment if site layout changed

### "No notifications" (but orders exist)

- First run: Always silent (establishes baseline)
- Subsequent runs: Only notified if status changes
- Check history with `--history` to see stored statuses

### Change Cron Time

Edit the cron schedule. Example for 8 AM instead of 9 AM:

```bash
clawdbot cron remove <job-id>
clawdbot cron add \
  --name "Evenrealities order check" \
  --schedule "0 8 * * *" \
  --task "python3 /Users/thibautrey/clawd/skills/evenrealities-tracker/scripts/tracker.py --check"
```

## References

- Evenrealities tracking: https://track.evenrealities.com
- Fast Browser Use skill: Browser automation documentation
- Cron scheduling: Clawdbot cron documentation

## [Inlined Source Files]

### README.txt

```text
# Evenrealities Order Tracker - Skill Package

Automated tracking of Evenrealities orders with status history and change notifications.

## Files

- `SKILL.md` - Complete skill documentation
- `scripts/tracker.py` - Main tracking script
- `references/evenrealities-orders-example.json` - Configuration template

## Quick Setup

1. **Copy configuration template:**
   ```bash
   cp references/evenrealities-orders-example.json ../memory/evenrealities-orders.json
   ```

2. **Edit with your orders:**
   ```json
   {
     "orders": [
       {"email": "you@example.com", "order_id": "ORD-123456"}
     ]
   }
   ```

3. **Set up daily cron (9 AM):**
   ```bash
   clawdbot cron add \
     --name "Evenrealities order check" \
     --schedule "0 9 * * *" \
     --task "python3 /Users/thibautrey/clawd/skills/evenrealities-tracker/scripts/tracker.py --check"
   ```

4. **Done!** You'll get notified only when order statuses change.

## How It Works

- ✅ Checks orders daily at 9 AM
- ✅ Stores status history
- ✅ Notifies only on changes
- ✅ Uses browser automation (fast-browser-use skill)
- ✅ Fully automated

## Usage

**Check now:**
```bash
python3 scripts/tracker.py --check
```

**Show configuration:**
```bash
python3 scripts/tracker.py --config
```

**Show history:**
```bash
python3 scripts/tracker.py --history
```

## Files Generated

- `memory/evenrealities-orders.json` - Your order list
- `memory/evenrealities-status-history.json` - Status history (auto-generated)

## Next Steps

1. Add your orders to `memory/evenrealities-orders.json`
2. Create the cron job (see SKILL.md)
3. First run: Baseline established (no notification)
4. Subsequent runs: Notified only if status changes

See SKILL.md for complete documentation.
```

### _meta.json

```json
{
  "owner": "thibautrey",
  "slug": "evenrealities-tracker",
  "displayName": "Evenrealities Tracker",
  "latest": {
    "version": "1.2.0",
    "publishedAt": 1770802893124,
    "commit": "https://github.com/openclaw/skills/commit/96eec88b42be3bff2249773609be0bcd322bad84"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1770624623370,
      "commit": "https://github.com/openclaw/skills/commit/f81f96cbd5d0104e21fe051553f3db42212abedc"
    }
  ]
}
```

### references/evenrealities-orders-example.json

```json
{
  "orders": [
    {
      "email": "your-email@example.com",
      "order_id": "ORD-123456"
    },
    {
      "email": "another-email@example.com",
      "order_id": "ORD-789012"
    }
  ]
}
```

### requirements.txt

```text
# Evenrealities Tracker Requirements

playwright>=1.40.0

# Installation instructions:
# 1. pip install -r requirements.txt
# 2. playwright install
#    (This downloads browser binaries - ~300-500MB)
```

### scripts/tracker.py

```python
#!/usr/bin/env python3
"""
Evenrealities Order Tracker
Checks order status and notifies on changes

DEPENDENCIES:
- playwright (pip install playwright && playwright install)
- No environment variables required for the tracker script itself
- Telegram notifications handled by OpenClaw cron delivery mechanism

MULTI-SHIPMENT SUPPORT:
- Orders can have multiple shipments (e.g., smart ring sizing kit + final ring)
- Tracking page shows combined status across all shipments
- Status changes trigger notifications only when current status differs from history
- Supports PENDING, SHIPPED, PROCESSING, DELIVERED, IN_PRODUCTION statuses

SECURITY:
- Input validation: Email and order_id are validated before use
- No credential handling: This script only reads/writes local files and accesses public tracking page
- Notifications: Handled by cron delivery mechanism (not embedded in script)

Usage:
  python3 tracker.py --check        # Check all orders now
  python3 tracker.py --config       # Show configured orders
  python3 tracker.py --history      # Show status history
"""

import json
import os
import sys
import argparse
import re
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional

class EventrealitiesTracker:
    def __init__(self):
        self.skill_dir = Path(__file__).parent.parent
        # Go up to clawd root, then to memory
        self.memory_dir = self.skill_dir.parent.parent / "memory"
        self.memory_dir.mkdir(exist_ok=True)
        self.config_file = self.memory_dir / "evenrealities-orders.json"
        self.status_history = self.memory_dir / "evenrealities-status-history.json"
    
    def _is_valid_email(self, email: str) -> bool:
        """Validate email format to prevent injection"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return bool(re.match(pattern, email))
    
    def _is_valid_order_id(self, order_id: str) -> bool:
        """Validate order ID format (alphanumeric and common separators)"""
        # Allow digits, letters, hyphens, underscores (typical order ID formats)
        pattern = r'^[a-zA-Z0-9\-_]+$'
        if len(order_id) > 50:  # Reasonable length limit
            return False
        return bool(re.match(pattern, order_id))
    
    def load_orders(self) -> List[Dict]:
        """Load orders from config file"""
        if self.config_file.exists():
            with open(self.config_file) as f:
                data = json.load(f)
                return data.get("orders", [])
        return []
    
    def load_history(self) -> Dict:
        """Load status history"""
        if self.status_history.exists():
            with open(self.status_history) as f:
                return json.load(f)
        return {}
    
    def save_history(self, history: Dict):
        """Save status history"""
        with open(self.status_history, 'w') as f:
            json.dump(history, f, indent=2, default=str)
    
    def get_order_key(self, email: str, order_id: str) -> str:
        """Create unique key for order"""
        return f"{email}:{order_id}"
    
    def track_orders(self) -> List[Dict]:
        """
        Main tracking logic - uses playwright to check statuses
        Returns list of changed orders
        """
        orders = self.load_orders()
        history = self.load_history()
        changes = []
        
        if not orders:
            print("❌ No orders configured in evenrealities-orders.json")
            return changes
        
        print(f"🔍 Checking {len(orders)} order(s)...")
        print("=" * 60)
        
        for order in orders:
            email = order.get("email")
            order_id = order.get("order_id")
            
            # Validate inputs
            if not email or not self._is_valid_email(email):
                print(f"⚠️ Invalid email in order entry: {order}")
                continue
            
            if not order_id or not self._is_valid_order_id(order_id):
                print(f"⚠️ Invalid order ID in entry: {order}")
                continue
            
            key = self.get_order_key(email, order_id)
            print(f"\n📦 Checking: {email} / Order #{order_id}")
            
            # Fetch status via browser
            status = self.fetch_status_via_browser(email, order_id)
            
            if status:
                print(f"   Status: {status}")
                
                # Check if status changed
                previous_status = history.get(key, {}).get("status")
                
                if previous_status and previous_status != status:
                    print(f"   ✨ CHANGED: {previous_status} → {status}")
                    changes.append({
                        "email": email,
                        "order_id": order_id,
                        "previous_status": previous_status,
                        "new_status": status,
                        "timestamp": datetime.now().isoformat()
                    })
                elif not previous_status:
                    print(f"   (First check - baseline established)")
                else:
                    print(f"   (No change)")
                
                # Update history
                history[key] = {
                    "email": email,
                    "order_id": order_id,
                    "status": status,
                    "last_checked": datetime.now().isoformat()
                }
            else:
                print(f"   ❌ Failed to fetch status")
        
        print("\n" + "=" * 60)
        
        # Save updated history
        self.save_history(history)
        
        return changes
    
    def fetch_status_via_browser(self, email: str, order_id: str) -> Optional[str]:
        """
        Use Playwright to fetch order status from Evenrealities
        Returns the status text or None if failed
        """
        try:
            from playwright.sync_api import sync_playwright
            import time
            
            with sync_playwright() as p:
                browser = p.chromium.launch()
                page = browser.new_page()
                
                # Navigate to tracking page
                print(f"   → Loading https://track.evenrealities.com...")
                page.goto('https://track.evenrealities.com', wait_until='networkidle')
                
                # Wait for page to fully load
                page.wait_for_load_state('networkidle')
                time.sleep(0.5)
                
                # Fill email input
                print(f"   → Filling email: {email}")
                try:
                    email_selectors = [
                        'input[type="email"]',
                        'input[name="email"]',
                        'input[placeholder*="email" i]',
                        'input[placeholder*="Email" i]',
                        '#email',
                    ]
                    
                    email_input = None
                    for selector in email_selectors:
                        elements = page.locator(selector)
                        if elements.count() > 0:
                            email_input = elements.first
                            break
                    
                    if email_input:
                        email_input.fill(email)
                    else:
                        print(f"   ⚠️ Could not find email input field")
                        browser.close()
                        return None
                
                except Exception as e:
                    print(f"   ⚠️ Error filling email: {e}")
                    browser.close()
                    return None
                
                # Fill order ID input
                print(f"   → Filling order ID: {order_id}")
                try:
                    order_selectors = [
                        'input[name="order"]',
                        'input[name="order_id"]',
                        'input[placeholder*="order" i]',
                        'input[placeholder*="Order" i]',
                        'input[placeholder*="numéro" i]',
                        'input:nth-of-type(2)',
                        '#order_id',
                        '#orderNumber',
                    ]
                    
                    order_input = None
                    for selector in order_selectors:
                        elements = page.locator(selector)
                        if elements.count() > 0 and elements.first != email_input:
                            order_input = elements.first
                            break
                    
                    if order_input:
                        order_input.fill(order_id)
                    else:
                        print(f"   ⚠️ Could not find order ID input field")
                        browser.close()
                        return None
                
                except Exception as e:
                    print(f"   ⚠️ Error filling order ID: {e}")
                    browser.close()
                    return None
                
                # Click submit button
                print(f"   → Clicking submit button...")
                try:
                    submit_selectors = [
                        'button:has-text("Submit")',
                        'button:has-text("Check")',
                        'button:has-text("Confirm")',
                        'button:has-text("Vérifier")',
                        'button:has-text("Rechercher")',
                        'button[type="submit"]',
                        'button:nth-of-type(1)',
                        '#searchButton',
                    ]
                    
                    submit_btn = None
                    for selector in submit_selectors:
                        elements = page.locator(selector)
                        if elements.count() > 0:
                            submit_btn = elements.first
                            break
                    
                    if submit_btn:
                        submit_btn.click()
                    else:
                        print(f"   ⚠️ Could not find submit button")
                        browser.close()
                        return None
                
                except Exception as e:
                    print(f"   ⚠️ Error clicking submit: {e}")
                    browser.close()
                    return None
                
                # Wait for status to appear
                print(f"   → Waiting for status response...")
                time.sleep(2)
                
                # Extract status from page content
                try:
                    # Get full page text
                    page_text = page.locator('body').text_content()
                    
                    # Extract status - look for "Status Pending", "Status Shipped" etc
                    status_match = re.search(r'Status\s+(Pending|Shipped|Processing|Delivered|In Production)', page_text, re.IGNORECASE)
                    if status_match:
                        status_text = status_match.group(1).strip()
                    else:
                        # Fallback: look for key indicators
                        if 'Not shipped yet' in page_text:
                            status_text = 'Pending'
                        elif 'Shipped' in page_text.replace('Not shipped', ''):
                            status_text = 'Shipped'
                        elif 'In Production' in page_text:
                            status_text = 'In Production'
                        else:
                            status_text = 'Unknown'
                    
                    browser.close()
                    
                    # Map to standard statuses
                    status_map = {
                        'pending': 'PENDING',
                        'shipped': 'SHIPPED',
                        'processing': 'PROCESSING',
                        'delivered': 'DELIVERED',
                        'in production': 'IN_PRODUCTION',
                        'unknown': 'UNKNOWN',
                    }
                    
                    mapped_status = status_map.get(status_text.lower(), status_text.upper())
                    return mapped_status
                
                except Exception as e:
                    print(f"   ⚠️ Error extracting status: {e}")
                    browser.close()
                    return None
        
        except ImportError:
            print(f"   ❌ Playwright not installed. Install with: pip install playwright")
            return None
        except Exception as e:
            print(f"   ❌ Browser error: {e}")
            return None
    
    def show_config(self):
        """Show current configuration"""
        orders = self.load_orders()
        if orders:
            print("📋 Configured orders:")
            for i, order in enumerate(orders, 1):
                print(f"   {i}. {order.get('email')} - Order #{order.get('order_id')}")
        else:
            print("No orders configured yet")
    
    def show_history(self):
        """Show status history"""
        history = self.load_history()
        if history:
            print("📜 Status history:")
            for key, data in history.items():
                print(f"\n   {key}")
                print(f"      Status: {data.get('status')}")
                print(f"      Last checked: {data.get('last_checked')}")
        else:
            print("No history yet")


def main():
    parser = argparse.ArgumentParser(description="Evenrealities Order Tracker")
    parser.add_argument("--check", action="store_true", help="Check all orders")
    parser.add_argument("--config", action="store_true", help="Show configuration")
    parser.add_argument("--history", action="store_true", help="Show status history")
    
    args = parser.parse_args()
    
    tracker = EventrealitiesTracker()
    
    if args.check:
        changes = tracker.track_orders()
        if changes:
            print(f"\n✨ {len(changes)} change(s) detected!")
            for change in changes:
                print(f"   📦 {change['order_id']}: {change['previous_status']} → {change['new_status']}")
        else:
            print("\n✓ No changes detected")
    elif args.history:
        tracker.show_history()
    elif args.config:
        tracker.show_config()
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
```

