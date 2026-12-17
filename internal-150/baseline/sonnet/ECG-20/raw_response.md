I couldn't find the answer: the EHR never finished loading, so I never opened patient N931644's chart.

After signing in as Physician, the EHR's main pane stayed on "Loading…" through repeated attempts and a full page reload. The patient search for N931644 returned nothing. The PACS and Monitoring windows also opened blank. I didn't want to guess a count or dates, so this is the JSON with nulls in place of the values:

{"ecg_count": null, "first_ecg_date": null, "latest_ecg_date": null}