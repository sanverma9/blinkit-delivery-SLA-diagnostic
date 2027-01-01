# KPI tree
North Star: on-time delivery rate (orders delivered within 10 minutes) = 77.9025%. Owner: Operations team.

| Type | Metric | Formula | Value | How it moves the North Star, or how it could be harmed | Owner |
|---|---|---|---|---|---|
| Influencing | Evening order share | evening_peak_orders / rows_clean | 2757 / 8734 = 31.57% | More evening orders strain riders and lower the on-time rate | Marketing team |
| Influencing | Fruit and vegetable share | fruits_veg_orders / rows_clean | 1891 / 8734 = 21.65% | These orders are on time less often, so a higher share lowers the rate | Marketing team |
| Influencing | Average delivery time | mean_delivery_min | 8.7362 min | A lower average generally means more orders on time | Operations team |
| Influencing | Orders per day | rows_clean / distinct_order_dates | 8734 / 28 = 311.93 | More orders without more riders or staff can slow delivery | Operations team |
| Guardrail | Under 10 minutes | on_time_pct_strict | 65.0905% | Rushing to hit the limit may push orders to exactly 10 minutes, with reckless riding and poor packing | Rider team |
| Guardrail | Typical delivery time | median_delivery_min | 9.0000 min | Fixing only the worst spots could slow ordinary orders elsewhere | Operations team |
| Guardrail | Orders with no time recorded | blank_delivery_min / rows_after_dedupe | 266 / 9000 = 2.96% | Riders may skip recording late deliveries, making the score look better | Data team |

This tree is descriptive: it shows what happened. Part C adds a model that estimates what drives delivery time and what each fix might save.
