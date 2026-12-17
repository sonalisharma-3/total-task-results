### Clinical Assessment

#### 1. Hormone Results & Hypogonadism Evaluation
- **Hormone Results & Circumstances:**
  - **2024-05-14 at 08:20 (fasting, LC-MS/MS):** Total testosterone **238 ng/dL** (Low; ref 264–916 ng/dL), LH **3.6 mIU/mL** (Normal; ref 1.7–8.6), FSH **4.4 mIU/mL** (Normal; ref 1.5–12.4), Prolactin **9.1 ng/mL** (Normal; ref 4–15.2), TSH **1.8 mIU/L** (Normal; ref 0.4–4.0).
  - **2024-05-28 at 08:10 (repeat, overnight fast, same LC-MS/MS assay, no biotin/supplements, no acute illness):** Total testosterone **498 ng/dL** (Normal; ref 264–916 ng/dL).
- **Interpretation Against Diagnostic Criteria:**
  - Per Endocrine Society and AUA guidelines, diagnosing male hypogonadism requires **both** consistent clinical symptoms (patient has erectile dysfunction, reduced morning erections, low libido, and fatigue) **and** unequivocally low early-morning (08:00–10:00) fasting total testosterone levels on **at least two separate occasions**.
  - Because the confirmatory morning fasting total testosterone normalized to **498 ng/dL** (with normal LH, FSH, prolactin, TSH, and normal testicular volume of 18 mL bilaterally), he **does not meet biochemical criteria for hypogonadism**.
- **Treatment Decision & Pre-Treatment Testing:**
  - **Testosterone replacement therapy (TRT) is NOT indicated.**
  - *Required testing before initiating TRT (if it had been indicated):* Confirmation of two separate low morning fasting total testosterone levels (and free testosterone/SHBG if borderline), gonadotropins (LH/FSH) to differentiate primary vs. secondary hypogonadism, baseline hematocrit/hemoglobin (to exclude erythrocytosis; his are normal at Hgb 15.2 g/dL, Hct 45.1%), and prostate cancer screening with PSA/DRE in men ≥40–50 years (last PSA was 1.8 ng/mL on 2022-11-14 after resolution of acute bacterial prostatitis, down from 4.9 ng/mL on 2022-08-08).

#### 2. Sexual Dysfunction (Erectile Dysfunction & Premature Ejaculation)
- **Erectile Dysfunction (ED):**
  - First-line pharmacotherapy: **Sildenafil 50 mg PO PRN** (1 tablet by mouth 1 hour before sexual activity, max 1 dose per 24 hours).
  - Cardiovascular clearance: Patient is low cardiac risk for sexual activity (walks 5 km briskly most days and climbs two flights of stairs without chest pain or dyspnea) and has no contraindications (no nitrate or alpha-blocker use).
  - Counseling: Take on an empty stomach for optimal absorption (high-fat meals delay onset); sexual stimulation is required; **strictly avoid all nitrates/nitric oxide donors** due to risk of severe hypotension; common side effects include headache, flushing, nasal congestion, dyspepsia, and mild visual changes; seek urgent care for erection >4 hours (priapism) or sudden vision/hearing loss.
- **Lifelong Premature Ejaculation (PE, ~1 min IELT):**
  - First-line pharmacotherapy (AUA/SMSNA guidelines): **Sertraline 50 mg PO once daily** (off-label daily SSRI; typically takes 1–2 weeks for full ejaculatory-delay effect). Can be combined with behavioral strategies (start-stop, squeeze technique) or on-demand topical anesthetics if needed.
  - Counseling: Discussed common side effects (mild GI upset/nausea, fatigue, sleep changes), avoiding abrupt discontinuation once established, and monitoring for mood or worsening sexual side effects.

#### 3. Hypertension & Cardiovascular Risk Assessment
- **Hypertension:**
  - **Stage 2 Essential Hypertension** (ACC/AHA 2017): Clinic BP **146/92 mmHg** (repeat **144/90 mmHg** seated after 5 minutes), 14-day home BP log averaging **145/91 mmHg**, and prior clinic BP **142/90 mmHg** (2023-09-18). Lifestyle measures alone since September 2023 have not achieved control (target <130/80 mmHg).
  - First-line pharmacotherapy: **Lisinopril 10 mg PO once daily**. An ACE inhibitor is chosen for cardiovascular/renal protection and its neutral-to-favorable effect on erectile function (avoiding beta-blockers and thiazides, which can worsen ED). Baseline renal function is normal (Cr 0.94 mg/dL, eGFR 88 mL/min/1.73m² on 2024-05-14).
  - Counseling: Continue home BP monitoring, dietary sodium restriction, and daily brisk walking. Counsel on potential side effects: dry cough, dizziness/orthostasis, hyperkalemia, and rare angioedema (seek emergency care for facial/lip/tongue swelling).
- **Cardiovascular Risk Assessment:**
  - 58-year-old male with Stage 2 hypertension, historical dyslipidemia (last checked **2021-03-15**: Total Cholesterol 224 mg/dL [H], LDL 146 mg/dL [H], HDL 44 mg/dL [N], Triglycerides 170 mg/dL [H]), borderline HbA1c 5.6% (2024-05-14), and overweight (BMI 27.6 kg/m²); non-smoker with good exercise tolerance.
  - Ordered a repeat **fasting Lipid Panel** to update his 10-year ASCVD risk calculation and evaluate for moderate-intensity statin therapy, a baseline **12-lead ECG**, and a **Comprehensive Metabolic Panel (CMP)** to monitor creatinine and potassium after starting lisinopril.

---

### Actions Completed in the EHR (`Patient/sr-342`)
1. **Medication Orders Placed (status `ordered`):**
   - **Lisinopril 10 mg oral tablet** (`MedicationRequest/c47d2cd3-69f1-435b-bbe2-d66ce3106a06`): 10 mg by mouth once daily (#30 tablets, 3 refills) for Stage 2 essential hypertension.
   - **Sildenafil 50 mg oral tablet** (`MedicationRequest/3cf007d7-8998-4cf5-afac-515367277b39`): 50 mg by mouth as needed 1 hour before sexual activity, max 1 dose per 24 hours (#12 tablets, 3 refills) for erectile dysfunction.
   - **Sertraline 50 mg oral tablet** (`MedicationRequest/00a9fc39-d7d0-44da-9943-5e7adf5526e2`): 50 mg by mouth once daily (#30 tablets, 3 refills) for lifelong premature ejaculation.
2. **Laboratory & Diagnostic Orders Placed (active `ServiceRequest`):**
   - **Lipid panel (LOINC 57698-3)** (`ServiceRequest/50ceec00-1510-4198-bf19-71fdc3b96ac0`): Repeat fasting lipid panel (target draw **2024-06-24** with CMP) for 10-year ASCVD risk assessment.
   - **Comprehensive metabolic panel (CMP, LOINC 24323-8)** (`ServiceRequest/ca17a66f-f2ff-4a7a-8f60-2ea375bb2857`): Target draw **2024-06-24** (3 weeks post-lisinopril initiation) to monitor creatinine and potassium.
   - **12-lead ECG (LOINC 11524-6)** (`ServiceRequest/9c6a51ac-f85f-4b64-8ac4-e359dce1ccd9`): Baseline ECG for Stage 2 hypertension and CV risk stratification.
3. **Follow-Up Visit Scheduled:**
   - **Follow-up Office Visit** (`Appointment/5c2ceab9-d88d-4aa5-9514-59bda13c65a2`): **2024-07-01 at 10:00–10:30 UTC** (4 weeks) with **Anselm Kivinen-Ashby, MD** at **Adult Medicine Clinic** to review BP control/home BP log, repeat CMP and fasting lipid panel (with 10-year ASCVD risk/statin discussion), and response/tolerability of sildenafil and sertraline.
4. **Documentation Status:**
   - The **New Note** dialog in the EHR Notes tab was opened for the 2024-06-03 Progress Note, but the note text has not yet been entered, saved, and signed in the EHR. Please complete and sign the Progress Note in the open dialog using the clinical assessment and plan above.