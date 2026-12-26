# Methodology

**Question.** Can linear regression predict the next observed position of a simulated moving object better than reusing the last observation?

## Data
200 trajectories of 60 time steps on a flat plane, 50 of each type: straight, turning, stop-and-go, erratic. Each has its own speed (0.5 to 2.0 units per step). Gaussian noise (standard deviation 0.5 per coordinate) is added, then about 30% of observations are removed at random. Seed: 42.

## Examples and features
Missing rows are dropped, not filled in. Three consecutive available observations are used to predict the fourth. Features:

- the two recent displacements (`dx1`, `dy1`, `dx2`, `dy2`);
- the two time gaps (`gap1`, `gap2`);
- the time until the target (`ahead`), **assumed known**;
- each recent velocity multiplied by `ahead`.

The target is the displacement from the last observation to the next one. No feature uses the target position or later data.

## Model and split
`sklearn.linear_model.LinearRegression` with default settings. 75% of trajectories train and 25% test (`GroupShuffleSplit`), so windows from one path never appear on both sides.

## Baselines
- **Last position** (main baseline): the next position equals the latest observation.
- **Constant velocity** (extra): the latest movement continues.

Regression and constant velocity use `ahead`; last position does not. All methods are scored on the same test examples.

## Metrics
MAE and RMSE over the x and y errors, plus mean and median Euclidean distance. Errors are reported against the next observed position and against the true position (known only because the data is synthetic).

## Additional checks
- The split is repeated 20 times with different seeds (same dataset).
- Noise and missing rate are changed, with retraining.
- A 90% uncertainty radius is taken from 5-fold grouped cross-validation on the training set and checked on the test set.
