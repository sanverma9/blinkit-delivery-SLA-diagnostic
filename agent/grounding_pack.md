# Grounding data
1. Clean orders analysed: 8734 (outputs/part_a_results.txt)
2. Orders delivered within 10 minutes: 77.9025% (outputs/part_a_results.txt)
3. Orders delivered in under 10 minutes: 65.0905% (outputs/part_a_results.txt)
4. Worst spot: Andheri | Evening, 8.2627% on time (outputs/part_b_results.txt)
5. Second worst: Koramangala | Evening, 30.5785% on time (outputs/part_b_results.txt)
6. Third worst: Whitefield | Lunch, 51.4986% on time (outputs/part_b_results.txt)
7. Thane vs Powai: the small difference could be chance, p = 0.2697 (outputs/part_b_results.txt)
8. Fix 1 by minutes saved: shorter radius by 0.5 km, 9028.5037 (outputs/part_c_results.txt)
9. Fix 2: more evening rider capacity, 7017.7456 minutes (outputs/part_c_results.txt)
10. Fix 3: better fruit and vegetable picking, 2960.5123 minutes (outputs/part_c_results.txt)
11. Andheri is 0.9345 minutes slower than the model predicts, cause unknown (outputs/part_c_results.txt)

# Decision guidelines
1. Rank fixes by the number of orders affected: shorter radius, then evening riders, then fruit and vegetable picking.
2. Rely on data. If a difference could be chance, do not call one better than the other.
3. Never recommend a fix on one number alone. Consider cost first, and say that cost data is not available.
4. Do not judge a place by its average. Check which time of day is causing the problem.
