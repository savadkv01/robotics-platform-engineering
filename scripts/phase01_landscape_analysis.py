#!/usr/bin/env python3
"""
Phase 01 — Robotics Market & Vendor Landscape builder.

Builds a small, self-contained vendor/segment dataset with pandas and
produces:
  1. A tidy CSV export (datasets/samples/phase01_vendor_landscape.csv)
  2. A summary table of vendor counts and open-source share per segment
  3. A bar chart PNG (assets/phase01_segment_landscape.png) if matplotlib
     is available (optional dependency — script still works without it).

This is a *starter* dataset for a data engineer learning the robotics
industry landscape. Extend the VENDORS list as you research more of the
market in Practical Lab 1.

Usage:
    python scripts/phase01_landscape_analysis.py
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
CSV_OUT = REPO_ROOT / "datasets" / "samples" / "phase01_vendor_landscape.csv"
CHART_OUT = REPO_ROOT / "assets" / "phase01_segment_landscape.png"

# Seed dataset — deliberately small. Expand this during the Phase 01 labs.
VENDORS = [
    # name, segment, hq_country, founded, open_source, business_model, primary_data_touchpoint
    ("ABB Robotics", "Industrial Arms", "Switzerland", 1988, False, "Hardware + Software", "Factory telemetry/OEE"),
    ("KUKA", "Industrial Arms", "Germany", 1898, False, "Hardware + Software", "Factory telemetry/OEE"),
    ("FANUC", "Industrial Arms", "Japan", 1956, False, "Hardware + Software", "Factory telemetry/OEE"),
    ("Universal Robots", "Cobots", "Denmark", 2005, False, "Hardware + Software", "Usage analytics/app store"),
    ("Amazon Robotics", "AMR/Warehouse", "USA", 2012, False, "In-house / RaaS-like", "Fleet ops + WMS data"),
    ("Locus Robotics", "AMR/Warehouse", "USA", 2014, False, "RaaS", "Fleet ops + WMS data"),
    ("Fetch Robotics (Zebra)", "AMR/Warehouse", "USA", 2014, False, "RaaS", "Fleet ops + WMS data"),
    ("MiR (Teradyne)", "AMR/Warehouse", "Denmark", 2013, False, "Hardware + Software", "Fleet ops + WMS data"),
    ("Boston Dynamics", "Humanoid/Legged", "USA", 1992, False, "Hardware + Software", "Perception + telemetry"),
    ("Figure AI", "Humanoid", "USA", 2022, False, "Hardware + Software", "Perception + foundation-model data"),
    ("Agility Robotics", "Humanoid", "USA", 2015, False, "RaaS", "Perception + telemetry"),
    ("Unitree", "Humanoid/Legged", "China", 2016, False, "Hardware + Software", "Perception + telemetry"),
    ("Tesla Optimus", "Humanoid", "USA", 2021, False, "In-house", "Perception + fleet learning data"),
    ("DJI", "Drones", "China", 2006, False, "Hardware + Software", "Flight logs/imagery"),
    ("Skydio", "Drones", "USA", 2014, False, "Hardware + Software", "Flight logs/imagery"),
    ("Zipline", "Drones", "USA", 2014, False, "Logistics-as-a-Service", "Flight logs/delivery data"),
    ("Open Robotics / OSRF", "Open-Source / Middleware", "USA", 2012, True, "Nonprofit / Foundation", "N/A (community)"),
    ("ROS 2 (project)", "Open-Source / Middleware", "Global", 2017, True, "Open Source", "N/A (community)"),
    ("NVIDIA Isaac", "Open-Source / Sim + AI", "USA", 2019, True, "Freemium (OSS + enterprise)", "Simulation + training data"),
]

COLUMNS = [
    "vendor",
    "segment",
    "hq_country",
    "founded",
    "open_source",
    "business_model",
    "primary_data_touchpoint",
]


def build_dataframe() -> pd.DataFrame:
    """Build the vendor landscape DataFrame from the seed data."""
    df = pd.DataFrame(VENDORS, columns=COLUMNS)
    df["age_years"] = pd.Timestamp.now().year - df["founded"]
    return df


def summarize_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate vendor counts and open-source share per segment."""
    summary = (
        df.groupby("segment")
        .agg(
            vendor_count=("vendor", "count"),
            open_source_share=("open_source", "mean"),
            avg_age_years=("age_years", "mean"),
        )
        .sort_values("vendor_count", ascending=False)
        .round(2)
    )
    return summary


def save_outputs(df: pd.DataFrame, summary: pd.DataFrame) -> None:
    CSV_OUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(CSV_OUT, index=False)
    print(f"Saved vendor landscape CSV -> {CSV_OUT.relative_to(REPO_ROOT)}")

    try:
        import matplotlib.pyplot as plt

        CHART_OUT.parent.mkdir(parents=True, exist_ok=True)
        ax = summary["vendor_count"].plot(kind="bar", figsize=(8, 5), color="#2f6f9f")
        ax.set_ylabel("Vendor count (seed sample)")
        ax.set_xlabel("Segment")
        ax.set_title("Phase 01 — Robotics Vendor Landscape by Segment")
        plt.tight_layout()
        plt.savefig(CHART_OUT, dpi=150)
        plt.close()
        print(f"Saved chart -> {CHART_OUT.relative_to(REPO_ROOT)}")
    except ImportError:
        print("matplotlib not installed — skipping chart export (pip install matplotlib to enable).")


def main() -> None:
    df = build_dataframe()
    summary = summarize_by_segment(df)

    print("\n=== Vendor Landscape (sample) ===")
    print(df.to_string(index=False))

    print("\n=== Segment Summary ===")
    print(summary.to_string())

    save_outputs(df, summary)


if __name__ == "__main__":
    main()
