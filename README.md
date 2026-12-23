# WDFC Stage 1 capacity and throughput model

An Excel model of the Vadodara (New Makarpura) to New JNPT section of the Western Dedicated Freight Corridor (432 km, double-line electrified). It estimates train capacity, turnaround time, fleet needs and tonnage, then asks what limits throughput and how to raise it.

![Estimated gains in average net tonnes per train from more double-stacking and fewer empty runs](images/wdfc_tonnage_levers.png)

> **Status: scenario model, not a forecast.** Several inputs that drive the headline results are assumptions, not measured data. They are listed in [docs/assumptions.md](docs/assumptions.md), and the main weaknesses are in [docs/limitations.md](docs/limitations.md). Read both before quoting a number from this repo.

## What the model says

**The model cannot yet tell which limit binds.** It puts the interchange cap (72, assumed) below mainline capacity (88.7 at 75% utilisation). At 60% utilisation, mainline capacity is about 71, so the mainline would bind instead.

Under its own assumptions (all figures are trains per day per direction unless stated):

| Result | Value | Where it comes from |
|---|---|---|
| Minimum headway | 10.65 min | Signalling blocking time plus a speed-mix buffer |
| Mainline capacity at 75% utilisation | 88.7 | Net 21-hour window / headway x 0.75 |
| Interchange (feeder) cap | 72 | **Assumed input**, not measured |
| Binding capacity | 72 | Lower of the two |
| Baseline demand | 55 | **Assumed input**, not sourced |
| Utilisation of binding capacity | 76% | 55 / 72 |
| Average delay at 55 trains / at +30% | 7.8 min / 11.7 min | M/G/1 queueing curve |
| Round-trip turnaround | 38.4 h | 2 x transit + 22 h terminal detention |

The 10.65-minute headway is close to the ten-minute design headway reported for the dedicated freight corridors (see [docs/sources.md](docs/sources.md)). The rest of the table is only as good as the assumed inputs, and the interchange cap in particular decides which constraint binds.

### Tonnage levers (new in this repo)

Instead of asking when train paths run out, the `Tonnage_Levers` tab asks how many tonnes each path can carry. Estimated gains in net tonnes per train:

| Lever | Change tested | Gain per train |
|---|---|---|
| Double-stacking | 30% to 60% of container trains | +11% |
| Fewer empty runs | 75% to 80% loaded | +7% |
| Both together | | +18% |

The gains interact, so they do not simply add.

**Long-haul (1.5 km) trains are a different kind of lever.** Raising their share from 33% to 50% adds 12.5% to tonnes per train path, but none per wagon: a long-haul train is two rakes coupled, so the gain comes from running more wagons on each path. It helps when paths are scarce.

More tonnes per train raises throughput only if there is cargo to fill it. Otherwise the same cargo moves in fewer trains.

The double-stack figure depends on an unsourced assumption (a single-stack train carries 50% of a double-stack train's tonnage). At 60% it falls to 8%, and at 70% to 6%. The tab shows this sensitivity.

**One correction to the original model:** its payload inputs treat every container train as double-stack, but only about 30% were at JNPT in late 2026. Rebased to that share, net tonnes per train fall from 3,690 to about 2,960, so the original throughput headline (265 kt/day, 97 MTPA per direction) is about 25% too high (the rebased figure is 20% lower). The original numbers are left unchanged in the workbook, and the tab includes a check row that reproduces them.

## Repository layout

```
model/
  DFCCIL_WDFC_Stage1_Model_original.xlsx             the model as first built
  DFCCIL_WDFC_Stage1_Model_with_tonnage_levers.xlsx  original + Tonnage_Levers tab
docs/
  assumptions.md   every input, its type, and review notes
  methodology.md   the formulas, step by step
  limitations.md   known weaknesses
  sources.md       what was checked, with links
images/
  wdfc_tonnage_levers.png   chart for sharing
scripts/
  add_tonnage_levers.py     rebuilds the new tab from the original
  make_chart.py             redraws the chart from the workbook
CHANGELOG.md
```

## Using the model

1. Open `model/DFCCIL_WDFC_Stage1_Model_with_tonnage_levers.xlsx` in Excel or LibreOffice.
2. Edit the **blue cells** on `Inputs_&_Baseline` and on `Tonnage_Levers`. Everything else is a live formula and recalculates.
3. Tabs:
   - `Inputs_&_Baseline`: parameters and the baseline results table.
   - `OAT_&_TAT_Sensitivity`: one-at-a-time sensitivity of throughput and fleet size.
   - `2Way_Sensitivity_Matrix`: throughput against feeder cap, headway and payload.
   - `Congestion_Stress_Test`: delay against demand.
   - `Tonnage_Levers`: the scenarios above.

### Rebuilding the new tab and the chart (optional)

```bash
pip install -r requirements.txt
python scripts/add_tonnage_levers.py   # writes model/rebuilt_with_tonnage_levers.xlsx
python scripts/make_chart.py           # redraws images/wdfc_tonnage_levers.png
```

`add_tonnage_levers.py` writes formulas without stored values. Open its output in Excel or LibreOffice and save once before pointing `make_chart.py` at it with `--xlsx`. The workbook shipped in `model/` is already recalculated.

## What would make this stronger

- Real train counts by section from DFCCIL, to replace the assumed 55 trains a day.
- Throughput figures for the New Makarpura and JNPT interchange yards, to replace the assumed 72-train cap.
- A sourced single-stack to double-stack payload ratio.
- A check against an actual working timetable instead of formula-based headways.

Issues and corrections are welcome. If you have operating data that contradicts an input, open an issue with the source.

## Disclaimer

This is an independent analysis built from public information. It is not affiliated with or endorsed by DFCCIL, Indian Railways or any port or terminal operator, and it is not operating data.

## Author

Mayukh

## License

MIT, see [LICENSE](LICENSE).
