# Assumptions

Every input in `Inputs_&_Baseline` (section A), pulled directly from the workbook. The type tags (`EMPIRICAL`, `ASSUMPTION`) are the model author's. The `EMPIRICAL` ones have not been independently verified, except where the review note says so.

A parameter marked `ASSUMPTION` is a guess that should be replaced by data before anyone relies on the result.

| Cell | Parameter | Value | Unit | Type | Basis given in the model | Review note |
|---|---|---|---|---|---|---|
| B6 | Corridor Length | 432 | km | Empirical | DFCCIL/RDSO: Vadodara–Vaitarna (322 km) + Vaitarna–JNPT (110 km) |  |
| B7 | Nominal ABS Signal Spacing | 2 | km | Empirical | DFCCIL/RDSO: Standard 2 km inter-signal spacing on WDFC |  |
| B8 | Critical Block Section Length | 2.5 | km | Assumption | Longest ABS block across major river viaducts (Narmada/Tapi/Vaitarna) |  |
| B9 | Approach Blocks Count (4-Aspect ABS) | 2 | blocks | Empirical | DFCCIL/RDSO: 4-aspect ABS requires 2 clear blocks ahead for Green |  |
| B10 | Signal Clearing Overlap | 0.18 | km | Empirical | DFCCIL/RDSO: 180 m standard IR/DFCCIL ABS overlap distance |  |
| B11 | Overtaking Loop Spacing | 35 | km | Empirical | DFCCIL/RDSO: Avg WDFC crossing/loop station spacing (~34-35 km) |  |
| B12 | Daily Maintenance Block | 3 | hrs/day | Assumption | Integrated daily track/OHE mechanized maintenance window |  |
| B13 | Feeder Junction Cap (Binding Interchange) | 72 | tr/d/dir | Assumption | Aggregate interchange/port cap (New Makarpura + JNPT port sidings) | **Decides the headline.** The conclusion that interchange limits capacity before the mainline does follows from this number. It needs a source, such as throughput figures for the New Makarpura and JNPT interchange yards. |
| B14 | Sight & Reaction Time | 0.25 | min | Assumption | 15 s loco pilot signal sighting & aspect verification |  |
| B15 | Route Release & EI Setup Time | 0.5 | min | Assumption | 30 s axle-counter clear + EI/ABS aspect upgrade |  |
| B16 | Scott's Block Operation Time (t) | 2.5 | min | Assumption | Equivalent ABS operational/clearing buffer for Scott's cross-check |  |
| B17 | Platooning Mitigation Factor | 0.5 | ratio | Assumption | 50% reduction in Slow->Fast conflicts via timetable flighting |  |
| B18 | Standard Rake Length | 0.7 | km | Empirical | DFCCIL/RDSO: 700 m standard IR/DFC freight rake |  |
| B19 | Long-Haul Rake Length (2x Coupled) | 1.5 | km | Empirical | DFCCIL/RDSO: 1,500 m long-haul rake |  |
| B20 | Long-Haul Share of Traffic | 0.3333 | ratio | Empirical | DFCCIL mandate: 2:1 standard-to-long-haul ratio (~33.3%) | The 'DFCCIL mandate' for a 2:1 mix is not verified here. Treat as an assumption until sourced. |
| B21 | Loaded-to-Empty Directional Ratio | 0.75 | ratio | Assumption | 75% loaded / 25% empty avg (EXIM imbalance + bulk empty returns) |  |
| B22 | Terminal Detention (Round-Trip) | 22 | hrs | Assumption | Round-trip yard/BPC/interchange dwell (12h JNPT + 10h Vadodara) |  |
| B23 | Fleet Maintenance Reserve | 0.1 | ratio | Assumption | 10% spare rake reserve for POH/ROH/sick-line maintenance |  |
| B24 | Fast Container Share | 0.65 | ratio | Assumption | Vadodara–JNPT WDFC is EXIM container-dominated |  |
| B25 | Fast Container Avg Speed | 58 | km/h | Assumption | Calibrated to empirical 2025–26 WDFC fleet avg (~52–54 km/h) |  |
| B26 | Fast Container Std Payload | 3200 | tonnes | Assumption | ~180 TEU Double-Stack standard rake @ ~17.8 t net/TEU | Assumes every container train is double-stack. About 30% of trains were double-stacked at JNPT in Nov 2026 (CONCOR). See `Tonnage_Levers`. |
| B27 | Fast Container Long-Haul Payload | 6400 | tonnes | Assumption | ~360 TEU Double-Stack long-haul rake (DFCCIL empirical cap) | Same issue as B26. |
| B28 | Heavy Bulk Share | 0.35 | ratio | Assumption | Fertilizers, cement, steel, POL, foodgrains, coal (=1 - Fast Share) |  |
| B29 | Heavy Bulk Avg Speed | 45 | km/h | Assumption | Heavier trailing mass & slower acceleration (25t axle load) |  |
| B30 | Heavy Bulk Std Payload | 4600 | tonnes | Empirical | RDSO spec: ~58 BOXNS wagons @ ~80 t carrying capacity |  |
| B31 | Heavy Bulk Long-Haul Payload | 9200 | tonnes | Empirical | RDSO spec: 2x coupled heavy-haul rake (up to 13,000 t gross) |  |
| B32 | Current Baseline Demand | 55 | tr/d/dir | Assumption | Post-Sept 2026 Vadodara-JNPT ramp-up (~210 tr/d WDFC corridor) | Not sourced. CONCOR alone reported 11-12 trains a day from JNPT in mid-2026. The basis note quotes about 210 trains a day for the whole corridor, and its link to 55 per direction on this section is not shown. |
| B33 | UIC 406 Utilization Target | 0.75 | ratio | Empirical | UIC Code 406 recommended sustainable utilization (dedicated freight) | UIC 406 recommends 75% for the peak hour and 60% for the whole day on mixed-traffic and high-speed lines. The UIC table consulted has no dedicated-freight row. The model applies 75% to a 21-hour day. |
| B34 | UIC 406 Utilization Upper Bound | 0.8 | ratio | Empirical | UIC Code 406 upper limit before delay instability | No 80% figure appears in the UIC 406 table consulted. Check against the leaflet itself. |
| B35 | Scott's Efficiency Factor (E) | 0.7 | ratio | Empirical | Indian Railways Operating Manual standard efficiency factor |  |
| B36 | Base Primary Delay | 2.5 | min | Assumption | Non-queueing operational friction (TSRs, crew, OHE dips) |  |
| B37 | Effective Service-Time CV | 0.37 | ratio | Assumption | Combined structural fleet-mix CV + stochastic service CV (quadrature) |  |
| B38 | Congestion Delay Threshold | 30 | min | Assumption | Stress-test service-level ceiling (30 min average delay) |  |
| B39 | Demand Surge Stress Scenario | 0.3 | ratio | Assumption | +30% freight demand surge target |  |
