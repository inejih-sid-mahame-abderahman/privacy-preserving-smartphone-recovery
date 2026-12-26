# Privacy-Preserving AI-Assisted Recovery of Stolen Smartphones from Sparse Location Reports

> **This repository contains an experimental machine-learning prototype using synthetic data. It is not a proven stolen-phone recovery system, and its predictions do not establish the real-world location of any device.**

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/inejih-sid-mahame-abderahman/privacy-preserving-smartphone-recovery/blob/main/notebooks/smartphone_recovery_regression.ipynb)

A small, reproducible experiment: can linear regression predict the next position of a simulated moving object from sparse, noisy observations better than reusing the last one?

## Motivation
A missing phone may report its position only now and then. This project studies how much a very simple, explainable model can say about the next report. Privacy is a design goal in the title; it is **not yet implemented or evaluated**.

## Status
Early research prototype by Inejih (machine learning) and Mohamed Chamekh (security, privacy, report), prepared for AI4CyberSec 2027.

## Features
- Reproducible synthetic trajectories with noise and missing observations
- Train/test split by trajectory
- Comparison with last-position and constant-velocity baselines
- Repeated splits, sensitivity analysis and a simple uncertainty radius
- Automatic export of figures and results

## Results
Error against the next observed position, on 1,931 test examples from 50 unseen trajectories (synthetic units, lower is better):

| Method | MAE | RMSE | Mean position error |
|---|---|---|---|
| Linear regression | 0.872 | 1.148 | 1.368 |
| Last position (baseline) | 1.220 | 1.624 | 1.928 |
| Constant velocity | 1.152 | 1.540 | 1.805 |

- Regression RMSE was 29.3% lower than last position on this split, and 25.7% lower on average over 20 splits.
- The advantage nearly disappears with more noise: about 2% at noise level 1.5.
- These results describe this simulator only.

![Synthetic trajectories](figures/trajectory_examples.png)
![Observation gaps and noise](figures/observation_noise.png)
![Actual and predicted positions](figures/actual_vs_predicted.png)
![Model and baselines](figures/model_vs_baseline.png)
![Prediction errors](figures/prediction_errors.png)

## Repository structure
```text
├── notebooks/    main notebook
├── src/          synthetic data generator
├── data/         no data files (generated in memory)
├── results/      metrics, sample predictions, summary
├── figures/      graphs made by the notebook
├── docs/         methodology, background, limitations, roadmap, privacy
├── screenshots/  optional Colab screenshots (empty)
├── requirements.txt
└── LICENSE       decision pending
```

## Technologies
Python, NumPy, pandas, Matplotlib, scikit-learn, Jupyter / Google Colab. Free tools only; no API keys.

## Run in Google Colab
Click the badge above, then **Runtime → Run all**. The link assumes this repository is public at [github.com/inejih-sid-mahame-abderahman/privacy-preserving-smartphone-recovery](https://github.com/inejih-sid-mahame-abderahman/privacy-preserving-smartphone-recovery) with a `main` branch.

## Run locally
```bash
git clone https://github.com/inejih-sid-mahame-abderahman/privacy-preserving-smartphone-recovery.git
cd privacy-preserving-smartphone-recovery
pip install -r requirements.txt
jupyter nbconvert --to notebook --execute --inplace notebooks/smartphone_recovery_regression.ipynb
```
Details: [experiment reproduction](docs/experiment_reproduction.md).

## Documentation
- [Methodology](docs/methodology.md)
- [Research background](docs/research_background.md)
- [Limitations](docs/limitations.md)
- [Security and privacy](docs/security_and_privacy.md)
- [Future improvements](docs/future_improvements.md)

## Limitations
Synthetic movement and noise, a known next-report time, no delayed or spoofed reports, one simple model and no real-world validation.

## Privacy and security
No real GPS data, people or devices are involved. The project contains no tracking functionality and offers no privacy guarantee.

## Future improvements
Next steps: several data seeds, delayed reports, a Kalman filter comparison and better uncertainty estimates.

## Citation
There is no publication yet. To refer to this work:

> Inejih Sid Mhamed Abderahman and Mohamed Chamekh, *Privacy-Preserving AI-Assisted Recovery of Stolen Smartphones from Sparse Location Reports* (research prototype), 2026. https://github.com/inejih-sid-mahame-abderahman/privacy-preserving-smartphone-recovery
