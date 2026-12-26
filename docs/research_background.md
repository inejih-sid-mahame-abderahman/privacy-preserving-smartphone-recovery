# Research background

This is a short, targeted search (December 2026), **not** a systematic literature review.

## Existing device-finding systems
- **Google Find Hub** uses a network of Android devices and end-to-end encrypted location reports to help locate offline devices. [How Find Hub protects your data](https://support.google.com/android/answer/14796936) (Google Help, living page).
- Google describes protections against unwanted tracking, such as combining several reports and rate limiting: [Google Security Blog](https://security.googleblog.com/2024/04/find-my-device-network-security-privacy-protections.html), April 2024.
- **Apple Find My** offline finding is a crowdsourced Bluetooth system. A. Heinrich, M. Stute, T. Kornhuber, M. Hollick, [*Who Can Find My Devices?*](https://doi.org/10.2478/popets-2021-0045), PoPETs 2021(3), 227–245. The authors found that the design met its privacy goals, and also found two flaws, which Apple had partially addressed.

## Predicting movement
Next-location and trajectory prediction are established research areas. A starting point: [*Moving Objects Analytics: Survey on Future Location & Trajectory Prediction Methods*](https://arxiv.org/abs/1807.04639) (arXiv, 2018).

## Location privacy
Y.-A. de Montjoye, C. A. Hidalgo, M. Verleysen, V. D. Blondel, [*Unique in the Crowd*](https://doi.org/10.1038/srep01376), Scientific Reports 3, 1376 (2013). In their mobile-phone dataset, four points in space and time were enough to single out 95% of people.

## A public dataset (not used)
[GeoLife GPS Trajectories](https://www.microsoft.com/en-us/research/?p=168066), Microsoft Research: real traces from 182 users, 2007–2012. Read its license and consider ethics before any use.

## How this project relates
Commercial systems focus on **collecting and protecting** location reports. This prototype asks a narrower question about **predicting the next report** in a simulation. It does not implement or improve any finding network, and **no novelty is claimed**. Before writing a paper, read these sources in full and search the literature properly.
