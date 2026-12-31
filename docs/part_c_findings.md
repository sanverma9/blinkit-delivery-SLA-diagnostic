# Part C findings

## (a) Fixes in priority order
1. Evening rider capacity: 7017.7456 minutes saved. It targets Andheri | Evening and Koramangala | Evening.
2. Shorter radius by 0.5 km: 9028.5037 minutes saved. It helps all orders, not one bottleneck.
3. Fruit and vegetable picking: 2960.5123 minutes saved. It targets the lowest category (62.8239% on time).

This differs from the pure minutes ranking, where shorter radius is first. Evening riders come first because they target the two worst spots. People returning from work are likely to order late and want quick delivery. Cost data is not available and could change the order.

None of the three fixes directly targets Whitefield | Lunch. The director could add a few riders at lunch there for two weeks, check for changes and then decide.

## (b) Full model versus final model
In the full model the riders coefficient is +0.2662, which suggests more riders means slower delivery. This does not make sense. Riders and evening peak are closely tied (correlation -0.9607), so the model cannot separate their effects. Removing riders is reasonable: R2 barely changes, from 0.6792 to 0.6790.

## (c) Flagged cluster
Andheri is flagged: it is 0.9345 minutes slower than the model predicts. Something is missing from the model, and the cause is unknown. The model explains about 68% of the differences in delivery time (R2 0.6790), not all of them.

## (d) A/B test for fix 1
- Randomised: each store's evening is assigned by lucky draw, over two weeks.
- Test group: store evenings with extra riders. Control group: store evenings with usual riders.
- Metric: evening on-time delivery rate.
- H0: extra riders do not raise the on-time rate. H1: extra riders raise it.
- alpha = 0.05.

Caveat: our current data shows a link between evenings and slow delivery, not proof that adding riders will fix it. Correlation is not causation.
