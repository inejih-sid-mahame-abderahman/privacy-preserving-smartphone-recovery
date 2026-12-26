# Limitations

- **Synthetic data.** Movement, noise and missing reports were invented. There are no roads, buildings, vehicles or daily routines.
- **Prediction is not recovery.** The model predicts where the next report will appear. It does not find a phone, confirm theft or identify anyone.
- **Known report time.** The model is told how far ahead to predict. In reality the time of the next report is unknown.
- **Measurement noise.** It is Gaussian and independent here. Real errors can be biased, correlated and much larger. With noise 1.5, regression was only about 2% better than last position in RMSE.
- **Missing and delayed reports.** Reports are removed independently at random. Delayed, wrong or spoofed reports are not simulated.
- **Unpredictable movement.** Sudden turns and stops cannot be foreseen from three past points.
- **Linear model.** It cannot represent curved or mode-switching motion well.
- **Uncertainty.** One 90% radius ignores movement type and time gap.
- **Same simulator for training and testing.** Generalization is untested. The 20 repeated splits share one dataset.
- **No real-world validation** and **no privacy mechanism** implemented or evaluated, despite the working title.
