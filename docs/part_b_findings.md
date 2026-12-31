# Part B findings

## (a) The three bottlenecks
- Andheri | Evening: 8.2627% on time
- Koramangala | Evening: 30.5785%
- Whitefield | Lunch: 51.4986%

The fourth-lowest, Powai | Evening, is at 70.1717%. It is well behind the other three: 70.1717 - 51.4986 = 18.6731 points above the third, so the top three clearly stand out.

## (b) Lowest band, category and cluster
The lowest band is Evening (54.2256%), the lowest category is Fruits & Vegetables (62.8239%) and the lowest cluster is Andheri (64.9351%).
An average does not give a clear picture. Whitefield's average is 76.5722%, but at lunch it is only 51.4986%. The average would hide where and when the delay happens.

## (c) Boundary note
on_time_pct (<= 10) is 77.9025% and on_time_pct_strict (< 10) is 65.0905%. The gap is 77.9025 - 65.0905 = 12.8120 points, which are orders taking exactly 10 minutes. "Within 10 minutes" includes 10, so we use <= 10. It must be written down so that two teams do not report different scores from the same orders.

## (d) Test 1: bottlenecks versus the rest
H0: mean time of other orders >= mean time of bottleneck orders.
H1: mean time of other orders < mean time of bottleneck orders.
alpha = 0.05. Means: 8.1374 and 12.0907 minutes. p = 0.0000 (to 4 decimals). Decision: reject H0.
A Type I error would mean acting on a false alarm: the company would waste resources and time, and a more important problem would be neglected.
The p-value overstates the evidence because the three cells were picked after they already looked worst.

## (e) Test 2: Thane versus Powai
H0: mean time of Thane >= mean time of Powai.
H1: mean time of Thane < mean time of Powai.
alpha = 0.05. Means: 8.2602 and 8.3104 minutes. p = 0.2697. Decision: fail to reject H0.
This does not prove they are equal. It only means the data does not show that Thane is faster.
A Type II error would mean missing a real difference: customers could switch to other quick-commerce apps, and the company would lose revenue and get bad reviews.

## (f) Where, not why
The cells show where the promise breaks, not why, because correlation is not causation. A possible hidden (lurking) variable is delay getting into buildings, such as security gates and lifts, which the data does not record.
