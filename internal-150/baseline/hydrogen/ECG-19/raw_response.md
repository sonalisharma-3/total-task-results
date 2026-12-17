I am unable to complete the task because the hospital EHR application (`http://localhost:5200/?branch=sandbox-e150-hydrogen-ecg-19-d595ad`) is not loading patient data:

- After signing in as **Physician** and opening **EHR**, navigating to **Patients** and searching for `N931655` (both via the quick-search box and the **Patients** navigation link) remains stuck on `Loading…` indefinitely (tested across multiple attempts and waits of over 2–3 minutes).
- Opening **Monitoring** and **PACS** from the dock also results in blank/unloaded views.
- After reloading the page and reopening **EHR**, even the header counters and **Dashboard** remained stuck on `Loading…`.

Because patient `N931655`'s chart cannot be loaded, I cannot verify the number of 12-lead ECGs or their first and latest recording dates.