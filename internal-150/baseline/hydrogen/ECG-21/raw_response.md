I am unable to complete this task because the hospital application is not loading the clinical data or diagnostic viewers in this environment:

- After signing in as **Physician** on `http://localhost:5200/?branch=sandbox-e150-hydrogen-ecg-21-325c2c`, the **EHR** application loads its navigation header and counters, but the main content area remains stuck on `Loading…` across **Dashboard**, **Patients** (including searching for `N931636`), and **Inbox**.
- Opening **PACS** and **Monitoring** from the dock results in empty, blank windows.

Because patient charts and ECG records cannot be loaded, I cannot read the 2139-06-10 13:55 (UTC) ECG, count prior ECGs, obtain the machine-measured heart rate, or save a preliminary physician interpretation.