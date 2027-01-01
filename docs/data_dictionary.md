# Data dictionary

| table | column | meaning | unit or allowed values | owning team | data-quality risk |
|---|---|---|---|---|---|
| orders_raw.csv | order_id | Order number | whole number | Data team | 60 exact duplicate rows |
| orders_raw.csv | store_id | Dark store that served the order | 1 to 12 | Operations team | A store could be filed under the wrong area |
| orders_raw.csv | cluster | Dark-store area | 6 clusters | Operations team | 17 different spellings for 6 clusters |
| orders_raw.csv | city | City | Mumbai or Bengaluru | Operations team | A city average could hide a bad area inside it |
| orders_raw.csv | category | Product category | 5 categories | Marketing team | 10 different spellings for 5 categories |
| orders_raw.csv | order_ts | Date and time of order | YYYY-MM-DD HH:MM:SS | Data team | Four weeks is short, so festival or weather changes may be missed |
| orders_raw.csv | items | Number of items | count | Store team | Small and bulky items count the same, though packing effort differs |
| orders_raw.csv | distance_km | Distance from store to customer | km | Operations team | 42 impossible values above 10 km |
| orders_raw.csv | riders_per_open_order | Riders online per open order | ratio | Rider team | Changes minute to minute and is seen only when the order was placed |
| orders_raw.csv | delivery_min | Time from order to delivery | minutes | Operations team | 266 blank values and 23 impossible values above 90 |
