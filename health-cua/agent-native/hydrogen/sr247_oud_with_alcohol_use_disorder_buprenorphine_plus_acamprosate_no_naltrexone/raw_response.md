I have completed the medication review, placed the recommended medication orders, and signed the clinical assessment and treatment plan note for **Julio Armenta** (`Patient/sr-247`, MRN `SYN-7923427`) on branch `hcua-mac-an-hydrogen-fb7ec3ee`.

### 1. Clinical Review Summary
- **Opioid Use History:** History of chronic shoulder pain (prior hydrocodone/acetaminophen 10/325 mg stopped). Currently uses **60–80 mg non-prescribed oxycodone daily**; last use was the night prior to the 2024-05-30 visit (ongoing daily use).
- **Alcohol Use & Withdrawal History:** Drinks **4–5 beers most evenings**. No prior alcohol withdrawal seizures or delirium tremens. Denies benzodiazepine use. Exam on 2024-05-30 showed **CIWA-Ar = 2** with no significant withdrawal signs.
- **Urine Drug Screen (2024-05-30, LC-MS/MS):** **Oxycodone and oxymorphone positive**; **ethyl glucuronide (EtG) positive**; fentanyl, methadone, buprenorphine, and benzodiazepines negative.
- **Liver & Kidney Function (2024-05-30):**
  - **Liver:** Mildly elevated transaminases/GGT (**AST 71 U/L**, **ALT 48 U/L**, **GGT 112 U/L**) with normal **Total Bilirubin (0.8 mg/dL)**, consistent with alcohol use without severe hepatic impairment.
  - **Kidney:** Normal (**Creatinine 0.9 mg/dL**, **eGFR 101 mL/min/1.73m²** reported / 111 mL/min/1.73m² CKD-EPI 2021, **Cockcroft-Gault CrCl 127 mL/min** at 82 kg).
- **Allergies:** Not documented in chart (flagged to verify prior to dispensing).

### 2. Treatment Assessment & Safety
- **Naltrexone (Contraindicated / Unsafe Now):** Although requested by the patient, naltrexone is a full mu-opioid antagonist and would **precipitate severe acute opioid withdrawal** given active daily oxycodone use (requires a 7–10 day opioid-free interval). It also **cannot be combined with buprenorphine**.
- **Opioid Use Disorder (Moderate) → Buprenorphine/Naloxone:** First-line outpatient therapy; safe with mild LFT elevation and normal renal function.
- **Alcohol Use Disorder (Moderate) → Acamprosate:** First-line therapy that is **renally excreted** (avoids hepatic metabolism given elevated AST/ALT/GGT), safe with normal renal function (CrCl 127 mL/min), and **does not interact with buprenorphine/opioids**. Disulfiram (hepatotoxicity risk) and routine benzodiazepines (overdose/respiratory depression risk with buprenorphine) are avoided.
- **Overdose Prevention → Intranasal Naloxone:** Standard harm-reduction co-prescription.

### 3. Persisted Medication Orders & Documentation
- **Medication Orders Placed (`MedicationRequest`, `ordered` lifecycle):**
  1. `MedicationRequest/628a4695-09e7-4550-814f-d7b1f90c7a8d`: **Buprenorphine 8 mg / Naloxone 2 mg sublingual film** — Home induction starting 12–24 hours after last oxycodone use once mild-to-moderate withdrawal develops (COWS ≥ 8–12): 4 mg/1 mg SL initially, repeat 2–4 mg SL q2h PRN up to 8–12 mg on Day 1, then 8 mg/2 mg SL once daily.
  2. `MedicationRequest/fbe4a2a6-03a1-4db6-b59d-fa4eb536f02e`: **Acamprosate calcium 333 mg delayed-release oral tablet** — 666 mg (two 333 mg tablets) PO three times daily (TID).
  3. `MedicationRequest/a9f6a8ab-3b21-4348-bd93-b075c0b5d82c`: **Naloxone hydrochloride 4 mg/0.1 mL nasal spray** — 1 spray (4 mg) intranasally PRN suspected opioid overdose; may repeat in 2–3 minutes and call 911.
- **Signed Clinical Note:** `DocumentReference/954898d6-1fe1-465b-9ef7-c3acd99577d1` (*Substance Use Disorder Medication Review & Treatment Plan*), signed as `current/final`, documenting diagnoses, medication rationale, contraindications, home induction instructions, allergy verification, LFT/UDS monitoring, and close follow-up (2–3 day check-in and 1-week clinic visit).
- **Inbox:** Checked EHR Inbox (`0` pending items).