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

    # "Both together" is not a row on the tab, so it is worked out from the same inputs.
    inp = openpyxl.load_workbook(xlsx, data_only=True)["Inputs_&_Baseline"]
    v = {r: inp[f"B{r}"].value for r in (20, 21, 24, 26, 27, 28, 30, 31)}
    single = ws["B6"].value

    def tonnes(ds, loaded):
        lh = v[20]
        container = v[24] * ((1 - lh) * v[26] + lh * v[27]) * (ds + (1 - ds) * single)
        bulk = v[28] * ((1 - lh) * v[30] + lh * v[31])
        return loaded * (container + bulk)

    both = tonnes(ws["B7"].value, ws["B9"].value) / tonnes(ws["B5"].value, v[21]) - 1
    ds_now, ds_new, loaded_new = ws["B5"].value, ws["B7"].value, ws["B9"].value
    items = [
        ("Double-stacking", f"{ds_now:.0%} → {ds_new:.0%} of container trains", gains["Double-stack only"], BLUE, 2.65),
        ("Fewer empty runs", f"loaded ratio {v[21]:.0%} → {loaded_new:.0%}", gains["Loaded running only"], BLUE, 1.5),
        ("Both together", "", both, DARK_BLUE, 0.2),
    ]

    plt.rcParams["font.family"] = ["Liberation Sans", "DejaVu Sans"]
    fig = plt.figure(figsize=(6, 6), dpi=200, facecolor=BG)
    left = 0.07
    fig.text(left, 0.93, "Carrying more on each train", fontsize=20, fontweight="bold", color=INK)
    fig.text(left, 0.885,
             "Estimated gain in average net tonnes per train\nVadodara–JNPT, Western Dedicated Freight Corridor",
             fontsize=10.5, color=MUTE, va="top", linespacing=1.4)

    ax = fig.add_axes([left, 0.25, 0.86, 0.53], facecolor=BG)
    for name, sub, value, color, y in items:
        ax.barh(y, value * 100, height=0.38, color=color, linewidth=0)
        ax.text(0, y + 0.47, name, fontsize=12.5, fontweight="bold", color=INK, va="center")
        if sub:
            ax.text(9, y + 0.47, sub, fontsize=9.5, color=MUTE, va="center")
        ax.text(value * 100 + 0.4, y, f"+{value * 100:.0f}%", fontsize=13, fontweight="bold", color=INK, va="center")
    ax.axhline(1.03, color="#d9d8d3", lw=0.8)
    ax.axvline(0, color="#8a8983", lw=0.8)
    ax.set_xlim(0, 23)
    ax.set_ylim(0, 3.6)
    ax.axis("off")

    fig.text(left, 0.04,
             "My scenario estimates, not DFCCIL operating data. Starting point: ~30% double-stacking at JNPT\n"
             "(CONCOR, Nov 2026). The 75% loaded figure and the fleet mix are model assumptions. Assumes a\n"
             "single-stack train carries half the tonnage of a double-stack one; at 70%, the double-stacking\n"
             f"gain falls from {gains['Double-stack only']:.0%} to {ws['B23'].value:.0%}. Gains interact, so they do not simply add.",
             fontsize=7.8, color=MUTE, linespacing=1.6)

    fig.savefig(out, facecolor=BG)
    print(f"Wrote {out}")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--xlsx", type=Path, default=DEFAULT_XLSX)
    p.add_argument("--out", type=Path, default=DEFAULT_OUT)
    args = p.parse_args()
    main(args.xlsx, args.out)
