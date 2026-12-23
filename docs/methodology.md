# Methodology

All formulas are live in the workbook. Cell references below refer to `Inputs_&_Baseline` unless noted. Rows 43 to 72 hold the baseline results table.

## 1. Fleet speed (B43, B44)

Traffic is split into fast container trains (65% of trains at 58 km/h) and heavy bulk trains (35% at 45 km/h).

- Arithmetic mean speed: 53.45 km/h.
- Harmonic mean speed: 52.67 km/h, used for blocking-time and transit-time calculations, because time spent in a section depends on the reciprocal of speed.

## 2. Minimum headway (B48 to B53)

Headway is the shortest time between two trains following each other.

| Component | Formula | Value |
|---|---|---|
| Sight and approach | 15 s sighting + two 2 km blocks at harmonic speed (4-aspect signalling) | 4.81 min |
| Block and rake occupancy | (2.5 km critical block + average rake length) / speed | 3.95 min |
| Clearing overlap and release | 180 m overlap / speed + 30 s route release | 0.71 min |
| **Blocking headway** | sum | **9.46 min** |
| Speed-mix buffer | expected catch-up of fast trains behind slow ones over 35 km loop spacing, reduced 50% by timetable platooning | 1.19 min |
| **Effective minimum headway** | blocking + buffer | **10.65 min** |

## 3. Capacity (B54 to B61)

- Net operating window: (24 h minus 3 h daily maintenance) x 60 = 1,260 min.
- Theoretical net capacity: 1,260 / 10.65 = 118.3 trains per day per direction.
- Practical capacity: theoretical x a utilisation target. At 75% it is 88.7, and at 80% it is 94.6. See [limitations.md](limitations.md) on the choice of 75%.
- Scott's formula cross-check (efficiency factor 0.70, slowest 1,500 m rake at 45 km/h): 76.6.
- Feeder (interchange) cap: an input, 72.
- **Binding capacity** is the minimum of mainline practical capacity and the feeder cap.

## 4. Demand and utilisation (B62 to B65)

Baseline demand (55) divided by mainline practical capacity gives 62%, and divided by binding capacity gives 76%. The +30% surge scenario is 71.5 trains a day, which is just under the 72-train feeder cap.

## 5. Turnaround and fleet (B66 to B69)

- One-way transit: 432 km / 52.67 km/h = 8.20 h.
- Round-trip turnaround: 2 x 8.20 + 22 h terminal detention = 38.4 h.
- Trainsets in service (Little's law): binding capacity x turnaround / 24 h = 115.
- Standard rakes: trainsets x (1 + long-haul share) x (1 + 10% maintenance reserve) = 169.

This assumes every train turns round at the ends of this section. See limitations.

## 6. Throughput (B46 to B47, B70 to B72)

- Loaded payload per train is the traffic-weighted average of container and bulk payloads across standard and long-haul rakes (4,920 t).
- Effective net payload multiplies by the loaded ratio (75%): 3,690 t.
- Throughput = trains per day x effective net payload. At the binding cap this is 265.7 kt per day per direction, or 97.0 MTPA per direction.

## 7. Sensitivity tabs

- `OAT_&_TAT_Sensitivity`: changes one input by 20% and reports the change in throughput, once for the mainline alone and once for the binding system. This is where the model shows that cutting headway raises mainline capacity but not binding throughput while the feeder cap binds. A second table varies terminal detention and reports trainsets and rakes.
- `2Way_Sensitivity_Matrix`: throughput over feeder cap and payload (matrix 3A), and over headway and payload (matrix 3B), against the +30% surge target.

## 8. Congestion curve (`Congestion_Stress_Test`)

Average delay follows the M/G/1 queue (Pollaczek-Khinchine) form:

delay = base delay + (rho x headway / (2 x (1 - rho))) x (1 + CV^2)

with base delay 2.5 min, service-time coefficient of variation 0.37, and rho equal to demand divided by net theoretical capacity (118.3). It gives 7.8 min at 55 trains a day, 11.7 min at 71.5, and reaches the 30-minute ceiling at about 97 trains a day.

## 9. Tonnage levers (`Tonnage_Levers`, added in this repo)

Net tonnes per train =

loaded ratio x [ container share x payload mix x (DS + (1 - DS) x S) + bulk share x payload mix ]

- DS is the double-stack share of container trains and S is the single-stack payload as a share of double-stack payload (50% assumed).
- Payload mix blends standard and long-haul rake payloads at the chosen long-haul share.
- Bulk trains are unaffected by double-stacking.
- Long-haul trains lengthen the average rake, which adds (extra length / speed) to the headway. The "gain if paths are full" column applies that penalty. The "gain per train" column does not.

Scenarios change one lever at a time and then all three together. The check row sets DS to 100%, which reproduces the original model's 3,690 t per train.
