#!/usr/bin/env python3
import argparse, json
from dataclasses import asdict
from smart_log_parser import parse_smart_log, to_human

def main():
    ap = argparse.ArgumentParser(description="Decode NVMe SMART/Health log (512B)")
    ap.add_argument("file", help="Path to 512-byte SMART log binary")
    ap.add_argument("--json", action="store_true", help="Print JSON instead of text")
    args = ap.parse_args()

    with open(args.file, "rb") as f:
        buf = f.read()

    s = parse_smart_log(buf)

    if args.json:
        print(json.dumps(asdict(s), indent=2))
    else:
        print(to_human(s))

if __name__ == "__main__":
    main()
