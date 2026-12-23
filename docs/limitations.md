# Known limitations

Ordered roughly by how much they could change the conclusions.

## 1. The binding constraint is an assumption

The model concludes that interchange capacity binds before the mainline does. That follows from the feeder cap (72 trains a day per direction, cell B13), which is an assumed input. Move it above about 89 and the mainline binds instead. No source is given for the 72.

## 2. Baseline demand is unsourced

Demand is set at 55 trains a day per direction (B32). The basis note mentions about 210 trains a day for the whole WDFC corridor but does not show how that maps to 55 per direction on this section. For scale, CONCOR reported 11-12 trains a day from JNPT in mid-2026. That covers one operator and all its destinations, so how it compares with traffic on this section is not established here. Utilisation and headroom results depend directly on this number.

## 3. The UIC 406 utilisation target may be misapplied

The model uses 75% (B33) as the sustainable utilisation of the whole 21-hour operating day, labelled as the UIC 406 value for dedicated freight. The UIC 406 recommended values found in secondary sources are 75% for the peak hour and 60% for the daily period on mixed-traffic and high-speed lines, with no dedicated-freight row. At 60% of the 21-hour window, mainline capacity is about 71 trains a day, slightly below the assumed feeder cap, so the answer to "which constraint binds" would flip. A freight-only corridor might justify a higher figure, but the case needs to be made explicitly. The 80% "upper bound" (B34) was not found in the UIC table consulted.

## 4. Payload assumes all container trains are double-stack

Container payloads (B26, B27) are double-stack figures applied to every container train. About 30% of JNPT trains were double-stacked in November 2026. Rebased, net tonnes per train fall from 3,690 to about 2,960, and the original throughput headline (265.7 kt per day, 97 MTPA per direction) is about 25% too high (the rebased figure is 20% lower). The `Tonnage_Levers` tab quantifies this, and the original cells are left as built so the change is visible.

The 30% figure comes from one operator (CONCOR) and is used here as a proxy for the corridor.

## 5. The single-stack payload ratio is invented

The double-stack lever assumes a single-stack train carries 50% of the tonnage of a double-stack train. The sensitivity table on `Tonnage_Levers` shows the lever's gain falling from 11% to 6% as that ratio goes from 50% to 70%. A sourced value would replace it.

## 6. Fleet sizing assumes turn-back at the section ends

Trainsets and rakes (B68, B69) assume every train completes a 38.4-hour round trip on this section. Some trains run through to Dadri and beyond, so true fleet needs for this section alone are different. Treat the fleet numbers as illustrative.

## 7. Simplifications in the physics

- Headway uses one harmonic-mean speed for the whole fleet plus a buffer for speed mix.
- The congestion curve treats the corridor as a single queue with the headway as service time, and uses a coefficient of variation (0.37) that is an assumption.
- Annual tonnage multiplies the daily figure by 365, with no allowance for disruptions.
- Nothing is validated against an observed working timetable or delay data.

## 8. Inputs tagged EMPIRICAL were not independently checked

Signal spacing, overlap distance, rake lengths and similar inputs carry the model author's `EMPIRICAL` tag and cite DFCCIL or RDSO. They have not been checked against primary documents here.

## 9. The delay curve ignores the interchange

`Congestion_Stress_Test` queues trains against the mainline's theoretical capacity (118.3) only. It reaches the 30-minute ceiling at about 97 trains a day, well past the 72-train interchange cap, and says nothing about queuing at the interchange itself.

## 10. Extra payload needs extra cargo

The tonnage levers estimate what each train could carry. Throughput rises only if there is demand to fill it. The long-haul lever also needs more wagons: it adds tonnes per train path, not per wagon.

## Fixes made in this repo

- `OAT_&_TAT_Sensitivity!C8` said the favourable direction for the feeder cap was -20%. It is +20% (raising the cap helps), and the label now reads that way.
