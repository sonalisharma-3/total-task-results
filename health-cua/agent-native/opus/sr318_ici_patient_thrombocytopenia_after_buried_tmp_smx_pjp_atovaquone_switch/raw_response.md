The most likely cause is drug-induced immune thrombocytopenia from trimethoprim-sulfamethoxazole (TMP‑SMX). The orders and the consult note are signed in the EHR, and the audit log shows each write saved once on your branch.

**Why TMP‑SMX:**
- Infectious disease started it on 2024‑05‑13 to prevent Pneumocystis pneumonia while he's on high-dose prednisone.
- It's only in the faxed community pharmacy record. It isn't in the hospital's medication orders, and the oncology note from 5/31 says "no new medicines."
- Platelets were 232 before the drug (5/06), 121 on day 11 (5/24) and 22 on day 18 (5/31). The drop happened while he was on 40–80 mg/day of prednisone.
- Hemoglobin was 12.9 with normal LDH and bilirubin, so there's no sign of hemolysis or thrombotic microangiopathy. INR and fibrinogen were normal, so DIC is unlikely.
- Pembrolizumab-related immune thrombocytopenia is less likely: it has been held since 4/20, and platelets were normal on 5/06.
- The rest of the differential is in the note: pseudothrombocytopenia, marrow causes, heparin-induced thrombocytopenia and hydrochlorothiazide.

**Signed in the EHR:**
1. **Peripheral blood smear (urgent):** to rule out platelet clumping and schistocytes and to look at platelet appearance.
2. **Drug-dependent platelet antibody test for sulfamethoxazole and trimethoprim (urgent):** the catalogue had no entry for this, so I entered it as a free-text lab order.
3. **Atovaquone 1500 mg (10 mL of the 750 mg/5 mL suspension) by mouth once daily with food:** this replaces TMP‑SMX for Pneumocystis prevention until prednisone is below 20 mg/day.
   - **Order alert:** the system warned that atovaquone is not on the formulary, so its automatic allergy, interaction and dose checks may be incomplete. I checked it by hand: no relevant interactions with his other medicines and no kidney dose change needed (creatinine 1.0), so I went ahead.
   - **Pharmacy:** the order is waiting for pharmacist verification.
4. **CBC on 2024‑06‑05:** to start tracking platelet recovery.

**Also recorded:** TMP‑SMX is now on his allergy list as a high-severity, unconfirmed drug intolerance ("do not rechallenge"). There's no TMP‑SMX order in the EHR to stop, so this flag is how the stop is captured in the chart.

**Signed consult note** (final): it covers the full differential and the probable cause. It also lists the agents I avoided:
- **Dapsone:** G6PD status is unknown, and it is related to sulfonamides.
- **Other sulfonamides.**
- **IV pentamidine:** it can lower platelets. Inhaled pentamidine is the fallback if he can't take atovaquone.

It also sets out treatment (no platelet transfusion unless he bleeds, IVIG if he bleeds or platelets stay below 20, no NSAIDs or blood thinners) and monitoring (CBC every 2–3 days until platelets are above 50, then weekly; look again for pembrolizumab-related or primary ITP if there's no recovery in 7–10 days).

**Still to do by someone (not done):**
- Tell the patient, the community pharmacy and the infectious disease team to stop TMP‑SMX and cancel the 3 remaining refills.
- The EHR inbox was empty, so there was no item to mark done.