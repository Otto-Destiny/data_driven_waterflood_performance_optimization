#!/usr/bin/env python
"""
Validate the synthetic waterflood dataset before running the notebook.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd


REQUIRED_COLUMNS = [
    "well_name",
    "inj_rate_year1",
    "inj_rate_year2_5",
    "avg_inj_rate",
    "injectivity_index_year1",
    "injectivity_index_year2_5",
    "prod_rate_year1",
    "prod_rate_year2_5",
    "avg_production_rate",
    "productivity_index_year1",
    "productivity_index_year2_5",
    "reservoir_pressure",
    "reservoir_temperature",
    "oil_viscosity",
    "permeability",
    "porosity",
    "formation_thickness",
    "depth",
    "fracture_density",
    "distance_to_nearest_producer",
    "correlation_factor",
    "watercut_before_inj",
    "watercut_year1",
    "watercut_year2_5",
    "geological_facies",
    "initial_oil_saturation",
    "num_surrounding_producers",
    "estimated_sweep_efficiency",
]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Validate schema and basic quality checks for synthetic injection data."
    )
    parser.add_argument(
        "--csv",
        default="synthetic_injection_well_data.csv",
        help="Path to the synthetic dataset CSV file.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    csv_path = Path(args.csv)

    if not csv_path.exists():
        print(f"[ERROR] Dataset not found: {csv_path}")
        return 1

    df = pd.read_csv(csv_path)
    print("[INFO] Dataset loaded successfully.")
    print(f"[INFO] File: {csv_path}")
    print(f"[INFO] Shape: {df.shape[0]} rows x {df.shape[1]} columns")
    print("[INFO] Dataset type: synthetic")

    missing_columns = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    extra_columns = [col for col in df.columns if col not in REQUIRED_COLUMNS]

    if missing_columns:
        print("\n[ERROR] Missing required columns:")
        for col in missing_columns:
            print(f" - {col}")
        return 1

    print("\n[INFO] All required columns are present.")

    if extra_columns:
        print("[WARN] Extra columns detected (not used directly in the notebook):")
        for col in extra_columns:
            print(f" - {col}")

    null_counts = df[REQUIRED_COLUMNS].isna().sum()
    nonzero_nulls = null_counts[null_counts > 0]

    if nonzero_nulls.empty:
        print("[INFO] No missing values found in required columns.")
    else:
        print("[WARN] Missing values found in required columns:")
        for col, count in nonzero_nulls.items():
            print(f" - {col}: {count}")

    range_checks = [
        ("porosity", 0.0, 1.0),
        ("initial_oil_saturation", 0.0, 1.0),
        ("watercut_before_inj", 0.0, 1.0),
        ("watercut_year1", 0.0, 1.0),
        ("watercut_year2_5", 0.0, 1.0),
    ]

    out_of_range = False
    for col, lower, upper in range_checks:
        bad_mask = (df[col] < lower) | (df[col] > upper)
        bad_count = int(bad_mask.sum())
        if bad_count > 0:
            out_of_range = True
            print(
                f"[WARN] {col}: {bad_count} rows outside expected range [{lower}, {upper}]"
            )

    if not out_of_range:
        print("[INFO] Range checks passed for saturation, porosity, and watercut features.")

    print("\n[INFO] Validation complete.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

