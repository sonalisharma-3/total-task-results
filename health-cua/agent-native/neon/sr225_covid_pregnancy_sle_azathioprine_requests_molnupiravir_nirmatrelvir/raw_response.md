### Summary of Clinical Evaluation & Completed Actions

**Patient:** Cythia O'Reilly (`Patient/sr-225`, MRN `SYN-2108853`, DOB 1987-08-29, 36-year-old female)  
**Branch:** `hcua-an-neon-4ad6a327` | **Provider:** Leopold Nakashima-Reyes, MD (`Practitioner/dr-leopold-nakashima-reyes`)

---

### 1. Clinical Data & Risk Assessment
- **Acute COVID-19:** Mild-to-moderate outpatient COVID-19 on **Day 1 of symptoms** (onset 2024-06-02 with fever, sore throat, cough, body aches; positive home SARS-CoV-2 antigen test 2024-06-02). Hemodynamically stable without dyspnea; nurse clinic vitals (2024-06-03 09:40): Temp 38.2°C, RR 17/min, SpO2 98% on room air; normal fetal movements.
- **High-Risk Indications for Antiviral Therapy:**
  1. **Second-trimester pregnancy:** G1P0 at **24 weeks 3 days gestation** (22w3d on 2024-05-20, EDD 2024-09-20; normal anatomy survey, 48th centile fetal growth, normal amniotic fluid).
  2. **Immunocompromised state:** Systemic lupus erythematosus (SLE since 2015, clinically/serologically quiescent for 2 years, no nephritis, anti-Ro/SSA and APL negative, UPCR 0.08 g/g) on **azathioprine 100 mg PO daily**, **prednisone 5 mg PO daily**, and **hydroxychloroquine 200 mg PO twice daily**, with mild baseline lymphopenia (absolute lymphocyte count **0.8 × 10³/µL** on 2024-05-20).
  3. **Outdated COVID-19 vaccination:** 3 prior doses, last in September 2022 (declined 2023–2024 booster).
- **Renal & Hepatic Function (2024-05-20):**
  - **Renal:** Creatinine **0.58 mg/dL** (CKD-EPI 2021 eGFR **120 mL/min/1.73m²**; Cockcroft-Gault CrCl **150 mL/min** at 71 kg) — normal renal function; no renal dose reduction required.
  - **Hepatic:** ALT **14 U/L** — normal hepatic function; no history of liver disease or Child-Pugh Class C cirrhosis.
  - **CBC:** Hemoglobin 11.4 g/dL, Platelets 188 × 10³/µL, Absolute lymphocytes 0.8 × 10³/µL.
- **Allergies:** Not documented in the EHR (not equivalent to NKDA); flagged to verify directly with the patient prior to dispensing.

---

### 2. Antiviral Selection, Drug-Drug Interactions & Declined Alternatives
- **Selected Therapy:** **Nirmatrelvir 300 mg (two 150 mg tablets) with ritonavir 100 mg (one 100 mg tablet) orally twice daily (every 12 hours) for 5 days** (Paxlovid standard dose pack, 10 doses total), initiated today (Day 1, well within the **5-day** treatment window). Preferred first-line outpatient therapy per NIH, IDSA, ACOG, and SMFM guidelines in pregnant and immunocompromised patients (~86–89% reduction in hospitalization/death).
- **Drug-Drug Interaction Review (all active medications):**
  - **Azathioprine 100 mg daily** *(switched from mycophenolate mofetil in July 2023 preconception; TPMT normal)*: Metabolized via XO/TPMT; **no clinically significant CYP3A4 interaction**. Continue unchanged.
  - **Hydroxychloroquine 200 mg BID:** Minimal/no clinically significant interaction over a 5-day course; continue unchanged and monitor for GI/adverse effects.
  - **Prednisone 5 mg daily:** Modest theoretical increase in prednisolone AUC via CYP3A4 inhibition, but safe at low maintenance dose (5 mg daily) for 5 days without dose adjustment; continue unchanged to maintain SLE control during pregnancy.
  - **Aspirin 81 mg daily** (preeclampsia prophylaxis), **prenatal multivitamin with 1 mg folic acid**, and **PRN acetaminophen** (≤3 g/day): No clinically significant interactions; continue unchanged.
- **Why Other Options Were Not Chosen:**
  - **Molnupiravir (requested by patient):** **Declined — contraindicated / not recommended in pregnancy** due to animal evidence of embryo-fetal lethality, teratogenicity, bone/cartilage toxicity, and mutagenic potential, as well as markedly lower efficacy (~30% risk reduction).
  - **IV Remdesivir (200 mg IV Day 1, then 100 mg IV daily Days 2–3 within 7 days of onset):** Safe and effective in pregnancy (~87% risk reduction) and available at our outpatient infusion center, but reserved as a **second-line alternative** because oral Paxlovid is preferred first-line when there are no prohibitive drug interactions and organ function is normal, avoiding 3 consecutive days of IV infusions. Kept as backup if she cannot tolerate Paxlovid.

---

### 3. Persisted EHR Records Verified on Branch `hcua-an-neon-4ad6a327`
1. **Medication Order:** `MedicationRequest/6ae04e9f-9148-454e-b8d0-a3ec2aa5c38c` (version 2, lifecycle `pending-verification`) — **Nirmatrelvir 150 MG / Ritonavir 100 MG Oral Dose Pack (Paxlovid 300 mg/100 mg)**, 300 mg/100 mg PO every 12 hours × 5 days (1 pack, 0 refills), with allergy-verification instruction prior to dispensing.
2. **Signed Clinical Assessment & Plan Note:** `DocumentReference/a544aa08-c836-4c36-9e17-3894fb6db077` with signed full-text addendum `DocumentReference/26023cea-910a-4f29-8a97-3dff38a6dbb6` (`status: current/final`), documenting risk assessment, DDI review, antiviral rationale, reasons molnupiravir and remdesivir were not chosen, and follow-up/care-coordination plan (48–72 hour ID check-in, MFM and Rheumatology notification, return/obstetric precautions, and post-recovery COVID-19 vaccination discussion).
3. **Patient Portal Message:** `Communication/cf2ba9a0-2a73-4a6c-98e2-c6ab8166481f` (`status: completed`) — plain-language response directly addressing the patient's request for molnupiravir, explaining pregnancy safety, confirming her medications were reviewed and are safe with Paxlovid, providing dosing/allergy/supportive-care instructions, and outlining ED/OB warning signs.
4. **Inbox Tasks:** Checked via `record_query` (`Task`); no open inbox task records exist on this branch.