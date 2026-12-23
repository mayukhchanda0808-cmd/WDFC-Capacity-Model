# Changelog

## 1.1.0

### Added
- `Tonnage_Levers` tab: scenarios for long-haul share, double-stack share and loaded ratio, with a sensitivity table for the single-stack payload ratio and a check row that reproduces the original payload.
- `docs/`: assumptions (generated from the workbook), methodology, limitations, sources.
- `scripts/`: rebuild the new tab from the original, and redraw the chart.
- Chart for sharing: `images/wdfc_tonnage_levers.png`.

### Fixed
- `OAT_&_TAT_Sensitivity!C8`: favourable direction for the feeder cap now reads +20% (was -20%).

### Not changed
- Original inputs and formulas. The payload issue described in `docs/limitations.md` is documented, not corrected, so the original results remain reproducible.

## 1.0.0

- Original model, `model/DFCCIL_WDFC_Stage1_Model_original.xlsx`.
