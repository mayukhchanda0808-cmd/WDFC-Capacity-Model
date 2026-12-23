"""Draw the LinkedIn chart from the Tonnage_Levers tab.

Usage (from the repo root):
    python scripts/make_chart.py

Reads the stored values in the workbook, so the workbook must have been
recalculated (open and save it in Excel or LibreOffice). The copy in model/
already is.
"""
import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import openpyxl  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_XLSX = ROOT / "model" / "DFCCIL_WDFC_Stage1_Model_with_tonnage_levers.xlsx"
DEFAULT_OUT = ROOT / "images" / "wdfc_tonnage_levers.png"

INK, MUTE, BG = "#0b0b0b", "#52514e", "#fcfcfb"
BLUE, DARK_BLUE = "#2a78d6", "#104281"


def main(xlsx: Path, out: Path) -> None:
    ws = openpyxl.load_workbook(xlsx, data_only=True)["Tonnage_Levers"]
    gains = {ws[f"A{r}"].value: ws[f"F{r}"].value for r in range(12, 17)}
    if any(v is None for v in gains.values()):
        raise SystemExit(
            "The workbook has no stored values. Open it in Excel or LibreOffice, "
            "save it once, then run this script again."
        )

    items = [
        ("Long-haul trains", "share of trains: 33% → 50%", gains["Long-haul only"], BLUE, 3.55),
        ("Double-stacking", "share of container trains: 30% → 60%", gains["Double-stack only"], BLUE, 2.55),
        ("Fewer empty runs", "loaded ratio: 75% → 80%", gains["Loaded running only"], BLUE, 1.55),
        ("All three together", "", gains["All three"], DARK_BLUE, 0.25),
    ]

    plt.rcParams["font.family"] = ["Liberation Sans", "DejaVu Sans"]
    fig = plt.figure(figsize=(6, 6), dpi=200, facecolor=BG)
    left = 0.07
    fig.text(left, 0.935, "More tonnes without more trains", fontsize=19, fontweight="bold", color=INK)
    fig.text(left, 0.890,
             "Estimated gain in net tonnes per train\nVadodara–JNPT, Western Dedicated Freight Corridor",
             fontsize=10.5, color=MUTE, va="top", linespacing=1.4)

    ax = fig.add_axes([left, 0.19, 0.86, 0.60], facecolor=BG)
    for name, sub, value, color, y in items:
        ax.barh(y, value * 100, height=0.34, color=color, linewidth=0)
        ax.text(0, y + 0.43, name, fontsize=11.5, fontweight="bold", color=INK, va="center")
        if sub:
            ax.text(12.5, y + 0.43, sub, fontsize=9, color=MUTE, va="center")
        ax.text(value * 100 + 0.6, y, f"+{value * 100:.0f}%", fontsize=12, fontweight="bold", color=INK, va="center")
    ax.axhline(1.02, color="#d9d8d3", lw=0.8)
    ax.axvline(0, color="#8a8983", lw=0.8)
    ax.set_xlim(0, 38)
    ax.set_ylim(0, 4.15)
    ax.axis("off")

    fig.text(left, 0.045,
             "My scenario estimates, not DFCCIL operating data. Starting point: ~30% double-stacking at JNPT\n"
             "(CONCOR, Nov 2026). The 33% long-haul and 75% loaded figures are model assumptions. Assumes a\n"
             "single-stack train carries half the tonnage of a double-stack one. Gains interact, so they do not simply add.",
             fontsize=7.6, color=MUTE, linespacing=1.6)

    fig.savefig(out, facecolor=BG)
    print(f"Wrote {out}")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--xlsx", type=Path, default=DEFAULT_XLSX)
    p.add_argument("--out", type=Path, default=DEFAULT_OUT)
    args = p.parse_args()
    main(args.xlsx, args.out)
