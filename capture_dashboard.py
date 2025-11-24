"""Capture an automated screenshot of the Netdata dashboard."""
from __future__ import annotations

import argparse
from pathlib import Path

from playwright.sync_api import sync_playwright


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Capture a Netdata dashboard screenshot using Playwright."
    )
    parser.add_argument(
        "--url",
        default="http://localhost:19999",
        help="Dashboard URL to capture (default: %(default)s).",
    )
    parser.add_argument(
        "--output",
        default="docs/screenshots/netdata-dashboard.png",
        help="Path for the screenshot file.",
    )
    parser.add_argument(
        "--wait",
        type=float,
        default=3.0,
        help="Seconds to wait after load for charts to update.",
    )
    parser.add_argument(
        "--viewport-width",
        type=int,
        default=1600,
        help="Browser viewport width.",
    )
    parser.add_argument(
        "--viewport-height",
        type=int,
        default=900,
        help="Browser viewport height.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(
            viewport={"width": args.viewport_width, "height": args.viewport_height}
        )
        page.goto(args.url, wait_until="networkidle")
        page.wait_for_timeout(int(args.wait * 1000))
        page.screenshot(path=str(output_path), full_page=True)
        browser.close()
        print(f"Screenshot saved to {output_path.resolve()}")


if __name__ == "__main__":
    main()

