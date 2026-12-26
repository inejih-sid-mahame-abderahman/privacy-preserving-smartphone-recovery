# Future improvements

## Short term, in priority order
1. Repeat the experiment with several data-generation seeds.
2. Extend the noise and missing-rate study, including a model trained on one condition and tested on another.
3. Add delayed reports.
4. Make uncertainty depend on the time gap, and check its coverage.
5. Compare with a Kalman filter, a standard method for noisy motion.

## Longer term
1. More realistic synthetic movement (road-like constraints, routines).
2. A tree-based regressor, only if the linear errors show structure it could capture.
3. Predicting without knowing the next report time.
4. Evaluation on an appropriately licensed public dataset, after ethics review.
5. A proper literature review.
6. A defined threat model and a measurable privacy protection, so that "privacy-preserving" can be tested.
