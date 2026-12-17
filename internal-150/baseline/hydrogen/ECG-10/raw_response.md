I am unable to complete the task because the hospital software's patient and clinical data views are not loading in this sandbox environment:

- **EHR (`Patients`, `Orders`, `Inbox`, and individual patient charts):** After signing in as **Physician** (`Demo · Physician`), the EHR `Dashboard` loads, but navigating to `Patients` (including searching for `N931642`), `Orders`, `Inbox`, or opening a patient chart remains stuck indefinitely on `Loading…` (tested across multiple reloads and waits of 45–60+ seconds).
- **Monitoring & PACS:** Opening `Monitoring` or `PACS` from the dock renders a completely blank window/iframe.

Because Patient `N931642`'s chart and the `2178-07-04 02:46 (UTC)` ECG cannot be opened, the heart rate, QRS duration, QTc, and QTc prolongation status cannot be retrieved.