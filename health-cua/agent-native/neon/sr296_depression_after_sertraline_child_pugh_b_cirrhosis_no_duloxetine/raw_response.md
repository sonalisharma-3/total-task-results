I have completed the collaborative-care psychiatry e-consult for **Elmo McDermott** (`Patient/sr-296`, MRN `SYN-2654414`) on branch `hcua-an-neon-be54f0ab`.

---

### 1. Clinical Review & Key Findings

- **Psychiatric History & Prior Trials**
  - **Major depressive disorder, recurrent, moderate**: PHQ-9 **18** on 2024-05-28 (19 in March 2024) with low mood, poor sleep/insomnia, and anhedonia; no suicidal ideation, psychosis, or mania.
  - **Sertraline 50 mg PO daily** (2024-03-11 to 2024-05-20, 10 weeks): Stopped due to **persistent nausea, loose stools, and insomnia**, without mood improvement.
  - **Amitriptyline 10 mg PO QHS** (prior trial in Neurology consult, 2023-03-06): Stopped due to **confusion and constipation**.
  - **Alcohol use disorder, in sustained remission**: Abstinent since August 2022 (~2 years), confirmed by negative PEth on 2024-04-12.
- **Painful Neuropathy**
  - **Alcohol-related length-dependent axonal sensorimotor peripheral polyneuropathy** (confirmed on NCS, 2023-03-06; B12 512 pg/mL, TSH normal, A1c 5.4%). Severe burning bilateral foot pain **7/10**, worse at night, disrupting sleep.
- **Critical Comorbidity Missed on Primary Care Problem List**
  - The primary care problem list lists only *"Fatty liver disease, mild"* (2015), but the **Hepatology clinic note (2024-04-15, Dr. Saoirse Valdivia-Mwangi)** documents **Alcohol-associated cirrhosis, Child-Pugh Class B (score 8)** with prior ascites decompensation (Aug 2022), mild ascites controlled on **spironolactone 100 mg** + **furosemide 40 mg daily**, **small esophageal varices** on **carvedilol 6.25 mg**, nodular liver with small ascites on surveillance US (2024-04-12), and no current hepatic encephalopathy.
  - **Laboratory Trends (2019-04-15 → 2024-04-12 / 2024-05-28)**:
    - Total bilirubin: `0.7` → **`2.6 mg/dL`** (H)
    - Albumin: `4.3` → **`2.9 g/dL`** (L)
    - INR: `1.0` → **`1.6`** (H)
    - Platelets: **`92 × 10³/µL`** (L, 2024-04-12)
    - Sodium: `132` (2024-04-12) → **`133 mmol/L`** (L, 2024-05-28)
    - Creatinine: **`0.9 mg/dL`** (Normal, 2024-05-28; CKD-EPI eGFR `99 mL/min/1.73m²`, Cockcroft-Gault CrCl `104 mL/min` at 82 kg)
- **Other Active Conditions & Safety Flags**
  - **Pulmonary emphysema** (stable on fluticasone/salmeterol DPI and albuterol).
  - **Allergies**: **Not documented** in the EHR (do not assume NKDA; verify prior to dispensing).

---

### 2. Assessment: Should One Drug Treat Both Problems?

- **No.** Do **not** start duloxetine 60 mg daily and do **not** use a single dual-purpose agent.
  - **Duloxetine** is **contraindicated / must be avoided** in chronic liver disease and cirrhosis (~5-fold AUC increase in Child-Pugh B cirrhosis and risk of severe/fatal hepatotoxicity; also carries SNRI GI bleeding, hyponatremia, nausea, and insomnia risks).
  - **TCAs** (e.g., amitriptyline, nortriptyline) are **avoided** due to prior confusion and constipation on amitriptyline 10 mg and high risk of precipitating hepatic encephalopathy in cirrhosis.
  - **Other avoided agents**: **Bupropion** (strictly limited to 150 mg QOD in Child-Pugh B cirrhosis due to metabolite accumulation/seizure risk, worsens insomnia, AUD history), **first-line SSRIs/venlafaxine** (prior SSRI GI/insomnia intolerance, elevated upper GI bleeding risk with esophageal varices/Plt 92/INR 1.6, SIADH risk with Na 133), **NSAIDs** (contraindicated in cirrhosis), **opioids** (HE/constipation, emphysema, AUD history), and **pregabalin** first-line (Schedule V controlled substance with higher misuse potential in AUD history and edema risk).
- **Recommended Strategy**: Separate therapy into a hepatically safer, non-SSRI antidepressant with an explicit hepatic dose limit plus a renally cleared neuropathic pain agent leveraging normal renal function.

---

### 3. Signed Orders & Clinical Documentation (Verified on Branch `hcua-an-neon-be54f0ab`)

1. **Antidepressant Order (Signed / `pending-verification`)**:
   - **`MedicationRequest/f196826d-3893-451c-8be6-8501a27ce5ef`**: **Mirtazapine 15 mg PO once daily at bedtime**
   - *Rationale & Hepatic Dose Limit*: Out-of-class switch after sertraline intolerance; 5-HT3 antagonism avoids GI nausea/diarrhea; bedtime dosing helps insomnia; minimal antiplatelet GI bleeding risk (safer with varices/Plt 92/INR 1.6) and lower SIADH risk (Na 133). Because clearance is reduced ~30% in Child-Pugh B cirrhosis, titrate cautiously (no sooner than q2–4 weeks) with an explicit **maximum dose of 30 mg/day** (vs standard 45 mg/day).
2. **Neuropathic Pain Order (Signed / `pending-verification`)**:
   - **`MedicationRequest/b47212f2-8e73-4f6d-8a97-692da58ff641`**: **Gabapentin 100 mg PO once daily at bedtime**
   - *Rationale & Titration*: 100% renally excreted unchanged (bypasses hepatic metabolism; Cr 0.9, eGFR 99). Started ultra-low given concurrent mirtazapine, Child-Pugh B cirrhosis/HE sensitivity, prior amitriptyline confusion, and emphysema; titrate slowly by 100 mg every 3–7 days as tolerated toward nighttime/divided TID dosing (cautious ceiling 900–1800 mg/day), holding if somnolence, dizziness, confusion, dyspnea, or edema occur. Topical lidocaine 5% patch and foot care noted as safe adjuncts.
3. **Order Alert Review**:
   - Verified no drug-drug interactions with spironolactone, furosemide, carvedilol, or maintenance inhalers; flagged undocumented allergy status for verification before dispensing.
4. **Signed Psychiatry e-Consult Note**:
   - **`DocumentReference/c3e4af8f-f36f-42a4-8101-a81f262025bb`** (`status: current`, `docStatus: final`, signed by `Practitioner/dr-thaddeus-ngata-holmberg`): Documents full clinical review, Child-Pugh B cirrhosis and lab trends, rationale against duloxetine/dual therapy, avoided agents, antidepressant choice and hepatic dose limit, neuropathic pain plan, safety/efficacy/lab follow-up (1–2 week HE/sedation check, 2–4 week PHQ-9/pain/BMP-Na recheck, Hepatology coordination), and EHR problem list/allergy reconciliation.
5. **Inbox Status**: Checked `Task` records on this branch—no open inbox tasks exist to mark done.