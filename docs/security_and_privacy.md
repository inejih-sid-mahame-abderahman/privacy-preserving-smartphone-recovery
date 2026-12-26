# Security and privacy

This is a research prototype, not a tracking product. It uses synthetic data only.

**This project provides no privacy guarantee.** No encryption, anonymization or differential privacy is implemented.

A real system would need at least:

- **Consent and authorization:** proof that the requester owns the device or is legally allowed to locate it.
- **Data minimization:** keep as few reports, for as short a time, as possible.
- **Secure handling:** encryption in transit and at rest, access control, logging, deletion.
- **Report authentication:** protection against spoofed and replayed reports.
- **Abuse prevention:** the same method could support stalking. Consider rate limits and unwanted-tracking alerts.
- **Safe presentation:** show an uncertain area, never a certain point. Owners should contact the authorities and not confront anyone.
- **Privacy-preserving evaluation:** use synthetic or consented data. Removing names does not reliably anonymize location traces.

## Open questions
1. Who may request an estimate, and how is that verified?
2. Where is data processed, on the device or on a server?
3. What do protections cost in accuracy and usability?
