I couldn't get the Metronidazole count, so I'm not returning the JSON. Guessing would give you a wrong number.

- **What worked:** I signed in as Pharmacist and found patient N931700 in the EHR. I opened the chart, including the MAR tab.
- **What the MAR showed:** only the current shift (2026-12-16 14:00 to 2026-12-17 02:00). It had "No active medication orders" and no dose history.
- **Where it stalled:** the Medications tab and the other history views kept loading or failed with "Failed to fetch". The server also refused connections once during the session, and the Pharmacy window stayed blank.

I never saw any Metronidazole dose entries for this patient, so I have no count and no first or last date.

If you can restart the backend or tell me when it's stable, I'll retry. I would open the Medications tab and the MAR Day and Night views, then count only the "Metronidazole" entries marked given.