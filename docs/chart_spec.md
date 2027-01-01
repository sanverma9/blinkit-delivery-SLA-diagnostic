# Chart specification

## Chart 1: Where does the promise break?
- Question: which area and time of day has the lowest on-time rate?
- Type: heatmap (comparison), to compare 6 areas across 4 times of day.
- Axes: time of day (across), area (down). Each square shows on-time rate (%).
- Baseline: a heatmap has no bar baseline. The colour scale runs from 0 to 100, so differences are not exaggerated.
- Colour: one blue shade, darker for a lower on-time rate. Colour-blind friendly, no rainbow.
- Values (from outputs/part_b_cell_table.csv):

```
cell,orders,on_time_pct,mean_delivery_min

Andheri | Evening,472,8.2627,13.6377
Koramangala | Evening,484,30.5785,11.8079
Whitefield | Lunch,367,51.4986,10.4741
Powai | Evening,466,70.1717,9.4871
HSR Layout | Evening,458,72.0524,9.3166
Thane | Evening,452,73.0088,9.2854
Whitefield | Evening,425,75.5294,9.1506
HSR Layout | Morning,306,89.5425,7.7614
Thane | Morning,338,89.9408,7.7751
Thane | Lunch,379,90.2375,7.8971
Powai | Afternoon,278,90.2878,7.7266
Powai | Lunch,378,90.4762,7.7169
Koramangala | Lunch,397,90.9320,7.8942
Whitefield | Afternoon,314,91.0828,7.7006
HSR Layout | Lunch,374,91.4439,7.8824
Whitefield | Morning,341,91.4956,7.7801
Thane | Afternoon,280,91.7857,7.6821
Andheri | Afternoon,317,91.7981,7.6877
HSR Layout | Afternoon,318,91.8239,7.7327
Andheri | Morning,297,91.9192,7.7576
Andheri | Lunch,377,92.0424,7.7772
Powai | Morning,315,92.0635,7.7968
Koramangala | Morning,317,92.4290,7.6120
Koramangala | Afternoon,284,92.6056,7.6268
```

## Chart 2: When is it worst?
- Question: which time of day performs worst?
- Type: bar chart (comparison).
- Axes: time of day (across), on-time rate in % (up).
- Baseline: zero, so bar heights are honest (lie factor of 1).
- Colour: Evening highlighted in dark blue, others grey.

| Time of day | On time (%) |
|---|---|
| Evening | 54.2256 |
| Lunch | 84.6391 |
| Morning | 91.2226 |
| Afternoon | 91.5690 |

## Chart 3: What could each fix save?
- Question: which fix saves the most minutes?
- Type: sorted bar chart (comparison).
- Axes: fix (down), estimated minutes saved over four weeks (across).
- Baseline: zero, so bar lengths are honest (lie factor of 1).
- Colour: a different colour-blind friendly colour for each fix.

| Fix | Minutes saved |
|---|---|
| Shorter radius by 0.5 km | 9028.5037 |
| Evening rider capacity | 7017.7456 |
| Fruit and vegetable picking | 2960.5123 |

## Dashboard
A tiled layout, so charts do not cover each other. Chart 1 is the largest, at the top, with Charts 2 and 3 below. The reader gets a time-of-day drop-down. Clicking a bar in Chart 2 also filters Chart 1. Chart 3 stays unchanged because its totals cover all four weeks.
