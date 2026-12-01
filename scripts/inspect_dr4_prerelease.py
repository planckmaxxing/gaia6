#!/usr/bin/env python3
"""
Inspect the official Gaia DR4 Pre-release Epoch Astrometry VOTable XML
(12 illustrative sources released June 2026: QSOs, parallax/magnitude samples,
Gaia BH3, Gaia-4, and HD 114762).

Prints full VOTable schema & TIMESYS metadata using stdlib XML, and—if astropy
is installed—decodes the BINARY2 stream to summarize transit counts per source.
"""

from __future__ import annotations

import argparse
import xml.etree.ElementTree as ET
from collections import Counter


def inspect_schema(xml_path: str) -> None:
    tree = ET.parse(xml_path)
    root = tree.getroot()

    timesys = [el for el in root.iter() if el.tag.endswith("TIMESYS")]
    params = [el for el in root.iter() if el.tag.endswith("PARAM")]
    fields = [el for el in root.iter() if el.tag.endswith("FIELD")]

    print("=== TIMESYS ===")
    for ts in timesys:
        print(" ", ts.attrib)

    print("\n=== PARAMS ===")
    for p in params:
        print(f"  {p.attrib.get('name')}: {p.attrib.get('value')}")

    print(f"\n=== FIELDS ({len(fields)}) ===")
    for i, fl in enumerate(fields, 1):
        name = fl.attrib.get("name", "")
        dtype = fl.attrib.get("datatype", "")
        arr = fl.attrib.get("arraysize", "")
        unit = fl.attrib.get("unit", "")
        print(f"  {i:2d}. {name:30s} type={dtype:8s} arraysize={arr:4s} unit={unit}")


def inspect_rows_astropy(xml_path: str) -> None:
    try:
        from astropy.io.votable import parse_single_table  # type: ignore
    except ImportError:
        print("\n[Note] Install astropy (`pip install astropy`) to decode BINARY2 transit rows.")
        return

    table = parse_single_table(xml_path).to_table()
    print(f"\n=== DECODED TRANSITS (total rows: {len(table)}) ===")
    counts = Counter(int(s) for s in table["source_id"])
    for sid, n in sorted(counts.items()):
        print(f"  source_id={sid:<20d}  transits={n}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Inspect Gaia DR4 pre-release epoch_astrometry VOTable XML.")
    parser.add_argument("xml_path", help="Path to GAIA_DR4_PRERELEASE_EPOCH_ASTROMETRY_RAW.xml")
    args = parser.parse_args()

    inspect_schema(args.xml_path)
    inspect_rows_astropy(args.xml_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
