Unable to complete the task because the hospital web application (`http://localhost:5200/?branch=sandbox-e150-hydrogen-ecg-03-e8b75a`) is not loading patient data:

- In **EHR** (signed in as Physician), the **Patients**, **Dashboard**, **Orders**, **Inbox**, and **Admin** views remain stuck on `Loading…` (waited over 40 seconds on **Patients**).
- Searching for `N931712` in the `Find patient by family name or MRN` searchbox neither produces an autocomplete dropdown nor loads results on the **Patients** page.
- **Monitoring** and **PACS** windows open with blank/empty iframes.

Because Patient `N931712`'s chart and the `2167-05-05 19:46 (UTC)` ECG cannot be opened, the machine interpretation for atrial fibrillation and heart rate cannot be retrieved.