#!/usr/bin/env python3
"""
Inspect ESA Gaia CDN77 bulk download directories and file sizes on demand
without downloading multi-gigabyte/terabyte ECSV archives.
"""

from __future__ import annotations

import argparse
import re
import urllib.request

S3_BASE = "https://gaia.eu-1.cdn77-storage.com/"
CDN_BASE = "https://cdn.gea.esac.esa.int/"


def list_prefix(prefix: str, max_items: int = 50) -> tuple[list[str], list[tuple[str, int]]]:
    url = f"{S3_BASE}?prefix={prefix}&delimiter=/"
    req = urllib.request.Request(url, headers={"User-Agent": "gaia6-recon-cdn/1.0"})
    xml = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", errors="ignore")
    dirs = [d for d in re.findall(r"<Prefix>([^<]+)</Prefix>", xml) if d != prefix]
    files = [
        (k, int(s))
        for k, s in re.findall(r"<Contents>.*?<Key>([^<]+)</Key>.*?<Size>(\d+)</Size>.*?</Contents>", xml, re.S)
        if k != prefix
    ]
    return dirs, files[:max_items]


def human_size(num: int) -> str:
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if num < 1024:
            return f"{num:.1f} {unit}"
        num /= 1024
    return f"{num:.1f} PB"


def main() -> int:
    parser = argparse.ArgumentParser(description="Browse ESA Gaia CDN77 bulk download tree.")
    parser.add_argument("--prefix", default="Gaia/", help="S3 prefix to inspect (e.g. Gaia/gdr3/gaia_source/).")
    parser.add_argument("--limit", type=int, default=25, help="Max files to print from first S3 page.")
    args = parser.parse_args()

    prefix = args.prefix if args.prefix.endswith("/") or args.prefix == "" else args.prefix + "/"
    dirs, files = list_prefix(prefix, max_items=args.limit)

    print(f"Browser URL: {CDN_BASE}?prefix={prefix}")
    if dirs:
        print(f"\nSubdirectories ({len(dirs)}):")
        for d in dirs:
            print(f"  [DIR]  {d:55s}  {CDN_BASE}?prefix={d}")
    if files:
        print(f"\nFiles (showing up to {args.limit}):")
        for key, sz in files:
            print(f"  [FILE] {human_size(sz):>10s}  {CDN_BASE}{key}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
