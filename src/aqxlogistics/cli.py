"""Command-line interface (`aqx` / `aqxlogistics` / `aqx-cli`) for AQX Logistics."""

from __future__ import annotations

import argparse
import json
import sys
from typing import List, Optional

from . import __version__
from .client import AQXAPIError, AQXClient


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="aqx",
        description="Official AQX Logistics CLI: US-to-23-country air freight quotes, batch pricing & 17TRACK #10154 tracking.",
    )
    parser.add_argument("--version", action="version", version=f"aqxlogistics {__version__}")
    parser.add_argument("--json", action="store_true", help="Emit raw JSON for AI agents & scripts")
    sub = parser.add_subparsers(dest="command")

    p_q = sub.add_parser("quote", help="Calculate a door-to-door US air-freight quote from LAX")
    p_q.add_argument("-c", "--country", required=True, help="ISO-2 code or country name (e.g. SA, AE, DE, NL, GB, AU, CA)")
    p_q.add_argument("-w", "--weight", type=float, required=True, help="Chargeable weight in kg (e.g. 10)")
    p_q.add_argument("--json", action="store_true", dest="sub_json", help="Emit raw JSON")

    p_b = sub.add_parser("batch", help="Calculate batch quotes (format: CC:KG, e.g. DE:10 AU:15 CA:23)")
    p_b.add_argument("items", nargs="+", help="One or more COUNTRY:WEIGHT_KG pairs (e.g. DE:10 NL:12 AU:20)")
    p_b.add_argument("--json", action="store_true", dest="sub_json", help="Emit raw JSON")

    p_c = sub.add_parser("corridors", help="List all 23 active corridors and 8.0+ kg express tiers")
    p_c.add_argument("--json", action="store_true", dest="sub_json", help="Emit raw JSON")

    p_t = sub.add_parser("track", help="Get AQX & 17TRACK (#10154) live tracking links for an AWB")
    p_t.add_argument("waybill", help="AQX Waybill number (e.g. HF-12345678)")
    p_t.add_argument("--json", action="store_true", dest="sub_json", help="Emit raw JSON")

    p_s = sub.add_parser("store", help="Search AQX Store (/shop) & OEM Auto Garage (/shop/garage) catalog")
    p_s.add_argument("-q", "--query", default="", help="Search keyword, brand, or OEM part number")
    p_s.add_argument("-s", "--segment", default="ALL", choices=["ALL", "US_RETAIL", "OEM_PARTS"], help="Catalog segment")
    p_s.add_argument("-l", "--limit", type=int, default=12, help="Maximum items (1-52)")
    p_s.add_argument("--json", action="store_true", dest="sub_json", help="Emit raw JSON")

    return parser


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if not args.command:
        parser.print_help()
        return 0

    as_json = bool(getattr(args, "json", False) or getattr(args, "sub_json", False))
    client = AQXClient()

    try:
        if args.command == "quote":
            res = client.quote(country=args.country, weight=args.weight)
            if as_json:
                print(json.dumps(res, indent=2))
            else:
                q = res.get("quote", res)
                print(f"AQX Express Quote ({args.country.upper()} · {args.weight} kg):")
                print(json.dumps(q, indent=2))
            return 0

        if args.command == "batch":
            batch_list = []
            for item in args.items:
                if ":" not in item:
                    raise SystemExit(f"Invalid item '{item}'. Expected COUNTRY:WEIGHT_KG (e.g. DE:10).")
                cc, kg = item.split(":", 1)
                batch_list.append({"country": cc, "weight": float(kg)})
            res = client.quote_batch(batch_list)
            print(json.dumps(res, indent=2))
            return 0

        if args.command == "corridors":
            res = client.corridors()
            print(json.dumps(res, indent=2))
            return 0

        if args.command == "track":
            res = client.tracking_info(args.waybill)
            print(json.dumps(res, indent=2))
            return 0

        if args.command == "store":
            res = client.search_store(query=args.query, segment=args.segment, limit=args.limit)
            print(json.dumps(res, indent=2))
            return 0
    except AQXAPIError as exc:
        err_payload = {"error": {"status": exc.status_code, "code": exc.code, "message": exc.message, "hint": exc.hint}}
        print(json.dumps(err_payload, indent=2), file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
