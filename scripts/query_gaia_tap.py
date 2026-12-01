#!/usr/bin/env python3
"""
Lightweight IVOA TAP/ADQL query helper for ESA Gaia Archive and Partner Data Centres.

Supports ESA Gaia Archive (main) plus live Partner Data Centre mirrors (AIP, ARI, CDS)
for resilience during ESA release deployments (e.g., Gaia DR4 deployment window).
Uses only the Python standard library; no heavy dependencies required.
"""

from __future__ import annotations

import argparse
import sys
import urllib.parse
import urllib.request

TAP_ENDPOINTS = {
    "esa": "https://gea.esac.esa.int/tap-server/tap/sync",
    "aip": "https://gaia.aip.de/tap/sync",
    "ari": "https://gaia.ari.uni-heidelberg.de/tap/sync",
    "cds": "https://tapvizier.cds.unistra.fr/TAPVizieR/tap/sync",
}

PRESET_QUERIES = {
    "dr3_nearby_clean": """
        SELECT TOP 25
            source_id, ra, dec, parallax, parallax_error,
            pmra, pmdec, phot_g_mean_mag, bp_rp,
            ruwe, radial_velocity, non_single_star
        FROM gaiadr3.gaia_source
        WHERE parallax > 50
          AND parallax_over_error > 10
          AND ruwe < 1.4
        ORDER BY parallax DESC
    """,
    "dr3_nss_orbits": """
        SELECT TOP 25
            source_id, nss_solution_type, period, eccentricity,
            semi_amplitude_primary, center_of_mass_velocity, significance
        FROM gaiadr3.nss_two_body_orbit
        ORDER BY significance DESC
    """,
    "dr4_cone_template": """
        -- Ready for Gaia DR4 (scheduled 2 December 2026, ref epoch J2017.5)
        SELECT TOP 50
            source_id, ra, dec, parallax, parallax_error,
            pmra, pmdec, phot_g_mean_mag, bp_rp, ruwe
        FROM gaiadr4.gaia_source
        WHERE 1 = CONTAINS(
            POINT('ICRS', ra, dec),
            CIRCLE('ICRS', 294.8278, 14.9309, 0.1)
        )
        ORDER BY phot_g_mean_mag ASC
    """,
    "dr4_dr3_crossmatch_template": """
        -- Map a Gaia DR3 source_id to its DR4 counterpart(s) via dr3_neighbourhood
        SELECT
            dr4_source_id, dr3_source_id, angular_distance,
            magnitude_difference, proper_motion_propagation
        FROM gaiadr4.dr3_neighbourhood
        WHERE dr3_source_id = 4318465066420528000
    """,
}


def run_sync_tap(query: str, mirror: str = "esa", fmt: str = "csv", timeout: int = 30) -> str:
    endpoint = TAP_ENDPOINTS[mirror]
    params = urllib.parse.urlencode(
        {
            "REQUEST": "doQuery",
            "LANG": "ADQL",
            "FORMAT": fmt,
            "QUERY": " ".join(query.split()),
        }
    ).encode("utf-8")
    req = urllib.request.Request(
        endpoint,
        data=params,
        headers={"User-Agent": "gaia6-recon-tap-client/1.0"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", errors="replace")


def main() -> int:
    parser = argparse.ArgumentParser(description="Run synchronous ADQL queries against Gaia TAP services.")
    parser.add_argument("--mirror", choices=sorted(TAP_ENDPOINTS.keys()), default="aip",
                        help="TAP mirror to query (default: aip; use 'esa' once DR4 deployment completes).")
    parser.add_argument("--preset", choices=sorted(PRESET_QUERIES.keys()),
                        help="Run a built-in ADQL template.")
    parser.add_argument("--query", help="Custom ADQL query string.")
    parser.add_argument("--format", default="csv", choices=["csv", "tsv", "votable", "json"],
                        help="Output format requested from the TAP server.")
    parser.add_argument("--list-presets", action="store_true", help="Print all preset ADQL queries and exit.")
    args = parser.parse_args()

    if args.list_presets:
        for name, q in PRESET_QUERIES.items():
            print(f"=== {name} ===\n{q.strip()}\n")
        return 0

    sql = args.query or (PRESET_QUERIES[args.preset] if args.preset else None)
    if not sql:
        parser.error("Provide --preset, --query, or --list-presets.")

    try:
        out = run_sync_tap(sql, mirror=args.mirror, fmt=args.format)
        sys.stdout.write(out)
        return 0
    except Exception as exc:
        sys.stderr.write(f"TAP query failed on mirror '{args.mirror}': {exc}\n")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
