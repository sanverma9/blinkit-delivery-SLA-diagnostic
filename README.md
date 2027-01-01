# Blinkit Delivery SLA Diagnostic

The data is synthetic and does not reflect Blinkit's real performance.

## Run order (from the repository root)
```
pip install -r requirements.txt
python3 generate_data.py
mkdir -p outputs
python3 code/part_a.py
python3 code/part_b.py
python3 code/part_c.py
```

## Fingerprint
```
orders_raw.csv rows = 9060
sum of items = 37016
sum of store_id = 59229
```

## Cleaning rules and why
1. Duplicates are dropped so the same order is not counted twice.
2. Defects are counted before any change, so there is a record of what was wrong.
3. Cluster and category spellings are standardised so each group is counted as one.
4. Impossible values are replaced with the median of valid values (9.0000 minutes, 1.8000 km), which extreme values do not pull much. Both medians were computed before they were used to replace anything.
5. Orders with blank delivery times are dropped, because filling them would mean inventing the result we are measuring.
6. Extra columns are added for date, hour, time of day and on-time status. An order taking exactly 10 minutes is on time, because "within 10 minutes" includes 10.

## AI help
An AI assistant (Claude) wrote the analysis code in code/ and drafted the written files in docs/, agent/ and this README, using my results and my short answers. I ran the code in Google Colab.
