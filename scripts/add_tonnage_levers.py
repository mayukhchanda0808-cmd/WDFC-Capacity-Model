"""Add the Tonnage_Levers tab to the original WDFC model.

Reads the original workbook, adds one new sheet of live formulas and fixes one
label in the OAT sheet, then writes a new file. The original is never modified.

Usage (from the repo root):
    python scripts/add_tonnage_levers.py

The output has formulas but no cached values. Open it in Excel or LibreOffice
and save once so the numbers are stored. The copy shipped in model/ has
already been recalculated.
"""
import argparse
from pathlib import Path

import openpyxl
from openpyxl.styles import Alignment, Font, PatternFill

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_SRC = ROOT / "model" / "DFCCIL_WDFC_Stage1_Model_original.xlsx"
DEFAULT_OUT = ROOT / "model" / "rebuilt_with_tonnage_levers.xlsx"

INPUTS = "'Inputs_&_Baseline'!"


def font(**kw):
    return Font(name="Calibri", size=10, **kw)


def fill(color):
    return PatternFill("solid", fgColor=color)


def build(src: Path, out: Path) -> None:
    wb = openpyxl.load_workbook(src)

    # Fix: the feeder-cap row in the OAT sheet labelled the favourable direction -20%.
    wb["OAT_&_TAT_Sensitivity"]["C8"] = "+20%"

    ws = wb.create_sheet("Tonnage_Levers")

    def put(addr, value, fmt=None, fnt=None, bg=None, wrap=False):
        c = ws[addr]
        c.value = value
        c.font = fnt or font(color="0F172A")
        if fmt:
            c.number_format = fmt
        if bg:
            c.fill = fill(bg)
        c.alignment = Alignment(wrap_text=wrap, vertical="top")

    def head(row, values):
        for i, v in enumerate(values):
            put(f"{'ABCDEFGHI'[i]}{row}", v, fnt=font(bold=True, color="FFFFFF"), bg="1B365D", wrap=True)

    def inp(addr, value):
        put(addr, value, "0%", font(bold=True, color="0B5394"), "EDF4FB")

    put("A1", "TONNAGE LEVERS: MORE TONNES PER TRAIN",
        fnt=Font(name="Calibri", size=14, bold=True, color="1B365D"))
    put("A2", "Scenario estimates, per direction. Blue cells are editable; everything else is a live formula.")

    head(4, ["Input", "Value", "Basis"])
    inputs = [
        ("Double-stack share of container trains, today", 0.30,
         "CONCOR Q2 FY27 call, 3 Nov 2026: about 30% at JNPT (one operator, used as a proxy)"),
        ("Single-stack payload as share of double-stack", 0.50,
         "ASSUMPTION: not sourced. Test 60-70% in the table below"),
        ("Double-stack share, scenario", 0.60, "SCENARIO: double today's share"),
        ("Long-haul share, scenario", 0.50, "SCENARIO (today = Inputs B20, itself unverified for JNPT)"),
        ("Loaded ratio, scenario", 0.80, "SCENARIO (today = Inputs B21, an assumption)"),
    ]
    for r, (label, value, basis) in enumerate(inputs, 5):
        put(f"A{r}", label)
        inp(f"B{r}", value)
        put(f"C{r}", basis)

    head(11, ["Scenario", "Double-stack share", "Long-haul share", "Loaded ratio",
              "Net tonnes per train", "Gain per train", "Headway (min)",
              "Gain if paths are full", "kt/day at current demand"])
    scenarios = [
        ("Today (rebased)", "=$B$5", f"={INPUTS}$B$20", f"={INPUTS}$B$21"),
        ("Double-stack only", "=$B$7", f"={INPUTS}$B$20", f"={INPUTS}$B$21"),
        ("Long-haul only", "=$B$5", "=$B$8", f"={INPUTS}$B$21"),
        ("Loaded running only", "=$B$5", f"={INPUTS}$B$20", "=$B$9"),
        ("All three", "=$B$7", "=$B$8", "=$B$9"),
        ("Check: model as written (all double-stack)", 1, f"={INPUTS}$B$20", f"={INPUTS}$B$21"),
    ]

    def tonnes_per_train(ds, lh, loaded, single_share="$B$6"):
        container = (f"{INPUTS}$B$24*((1-{lh})*{INPUTS}$B$26+{lh}*{INPUTS}$B$27)"
                     f"*({ds}+(1-{ds})*{single_share})")
        bulk = f"{INPUTS}$B$28*((1-{lh})*{INPUTS}$B$30+{lh}*{INPUTS}$B$31)"
        return f"{loaded}*({container}+{bulk})"

    for r, (name, ds, lh, loaded) in enumerate(scenarios, 12):
        put(f"A{r}", name)
        put(f"B{r}", ds, "0%")
        put(f"C{r}", lh, "0%")
        put(f"D{r}", loaded, "0%")
        put(f"E{r}", "=" + tonnes_per_train(f"B{r}", f"C{r}", f"D{r}"), "#,##0")
        put(f"F{r}", f"=E{r}/$E$12-1", "0.0%")
        put(f"G{r}", f"={INPUTS}$B$53+(C{r}-{INPUTS}$B$20)*({INPUTS}$B$19-{INPUTS}$B$18)/({INPUTS}$B$44/60)", "0.00")
        put(f"H{r}", f"=(E{r}/$E$12)*($G$12/G{r})-1", "0.0%")
        put(f"I{r}", f"={INPUTS}$B$32*E{r}/1000", "0.0")

    put("A19", "HOW MUCH THE DOUBLE-STACK GAIN DEPENDS ON THE SINGLE-STACK ASSUMPTION",
        fnt=font(bold=True, color="1B365D"))
    head(20, ["Single-stack payload share", "Double-stack gain per train"])
    for r, v in enumerate([0.5, 0.6, 0.7], 21):
        inp(f"A{r}", v)
        scenario = tonnes_per_train("$B$7", f"{INPUTS}$B$20", f"{INPUTS}$B$21", f"A{r}")
        today = tonnes_per_train("$B$5", f"{INPUTS}$B$20", f"{INPUTS}$B$21", f"A{r}")
        put(f"B{r}", f"=({scenario})/({today})-1", "0.0%")

    for col, width in zip("ABCDEFGHI", [46, 16, 20, 13, 16, 13, 13, 15, 17]):
        ws.column_dimensions[col].width = width
    for r in range(5, 10):
        ws.merge_cells(f"C{r}:I{r}")
    ws.row_dimensions[11].height = 42
    ws.freeze_panes = "A4"
    ws.page_setup.orientation = "landscape"
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_setup.fitToHeight = 0

    wb.save(out)
    print(f"Wrote {out}")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--src", type=Path, default=DEFAULT_SRC, help="original workbook")
    p.add_argument("--out", type=Path, default=DEFAULT_OUT, help="where to write the new workbook")
    args = p.parse_args()
    build(args.src, args.out)
