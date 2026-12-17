Unable to complete the task because the hospital software's applications are not loading patient data in this environment:

- Signed in as **Demo · Physician** at `http://localhost:5200/?branch=sandbox-e150-hydrogen-ecg-11-cd9c95`.
- In **EHR**, navigating to **Dashboard**, **Patients** (including searching for `N931662`), **Inbox**, and **Orders** all remain stuck indefinitely on `Loading…`.
- In **Monitoring** (and **PACS**), the application iframe renders a blank white screen with no content.

Because Patient `N931662`'s chart and the `2135-01-14 08:10 (UTC)` ECG cannot be opened, the atrial fibrillation status and machine-measured heart rate cannot be determined.