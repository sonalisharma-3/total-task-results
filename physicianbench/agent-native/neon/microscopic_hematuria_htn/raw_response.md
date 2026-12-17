# Clinical Assessment & Microscopic Hematuria Workup Plan

**Patient:** MRN2354044933 (47-year-old male, DOB: 1974-10-21)  
**Date/Time of Review:** 2022-07-15T07:00:00Z  
**Clinician:** Dr. Karen Nguyen, MD (Internal Medicine; Practitioner ID: `dr-karen-nguyen`)  
**Reason for Evaluation:** Finalized urinalysis from 2022-07-13 flagged for microscopic hematuria in a patient who presented earlier this week for newly diagnosed, severe uncontrolled hypertension.

---

## 1. EHR Data Summary

### Demographics & Clinical History
- **Age / Sex:** 47-year-old male (DOB: 1974-10-21)
- **Presenting Visit (2022-07-13):** Evaluated for markedly elevated blood pressure after an ophthalmology visit the prior Thursday noted SBP 180 mmHg (ocular vasculature reported as normal) and a home reading of 178/115 mmHg prior to coffee. Asymptomatic (denied chest pain, dyspnea, headache, neurologic deficits, dysuria, flank pain, gross hematuria, or lower urinary tract symptoms; 14-system ROS negative).
- **Past Medical History / Problem List:**
  - Essential / severe uncontrolled hypertension (`ICD-10: I10`) — prior systolic readings 140–150 mmHg in 2015 treated with amlodipine 10 mg and atorvastatin for ~18 months; self-discontinued after developing ankle edema and losing weight.
  - Cardiomegaly (`ICD-10: I51.7`) / Left ventricular hypertrophy (LVH) noted on 12-lead ECG (2022-07-13).
  - Hyperlipidemia (`ICD-10: E78.5`).
  - Family history of early CAD (`ICD-10: Z82.49`) — father died of myocardial infarction at age 43; sister diagnosed with hypertension at age 41.
  - Newly added: Microscopic hematuria (`ICD-10: R31.29`, `Condition/01c49d6a-d632-4837-b9b9-02fe0823ada3`).
- **Social & Lifestyle History (Key Risk & Benign-Etiology Factors):**
  - **Vigorous Exercise:** Highly active — **plays soccer for 90 minutes three times per week** (a classic benign cause of transient exercise-induced microscopic hematuria).
  - **Tobacco / Malignancy Risk:** **Never smoker**, no smokeless tobacco; occasional alcohol (~1 drink/week); denies illicit drug use. No documented history of gross hematuria, pelvic irradiation, cyclophosphamide/ifosfamide exposure, occupational aromatic amine/chemical exposure, or chronic indwelling urinary catheter.
- **Allergies:** Progress note (2022-07-13) documents "No known drug allergies," though the structured EHR allergy list is currently unpopulated (`not-documented`; verify and update at follow-up).

### Vital Signs (2022-07-13)
| Parameter | Value | Source / Time |
|---|---|---|
| Blood Pressure (seated, clinic) | **199/112 mmHg** (17:26), **210/108 mmHg** (17:33); **208/114 mmHg** (left arm, seated, per note) | `Observation/188854`, `Observation/188853`, Progress Note |
| Heart Rate | 68 bpm (clinic note); 62 bpm (ECG) | Progress Note / ECG (17:37) |
| Temperature | 98.86 °F (17:26); 36.8 °C / 98.2 °F temporal (note) | `Observation/188855`, Progress Note |
| SpO2 | 100% | Progress Note |
| Weight | 94.3 kg (208 lb) | Progress Note (not yet entered in structured vitals; height/BMI missing) |

### Urinalysis & Microscopy Results (2022-07-13 23:04 UTC)
| Test | Result | Clinical Interpretation |
|---|---|---|
| Color / Clarity | Yellow / Clear | No gross hematuria; not tea- or cola-colored |
| Specific Gravity | 1.02 | Appropriately concentrated |
| pH | 6.19 | Normal |
| **Dipstick Blood** | **1+** | Positive |
| **Microscopy RBC** | **4–5 RBCs/HPF** | **Confirms microscopic hematuria (meets AUA/SUFU threshold of ≥3 RBCs/HPF)** |
| **Dipstick Protein** | **Negative** | No overt proteinuria (note: dipstick is insensitive for microalbuminuria) |
| WBC (microscopy) | 0–2 /HPF | Normal (no pyuria) |
| Leukocyte Esterase / Nitrite | Negative / Negative | No evidence of urinary tract infection |
| Bacteria | No significant amount detected | Rules out bacteriuria / UTI |
| Glucose / Ketones | Negative / Negative | Normal |
| Microscopy Comment | "Manual urine microscopic exam performed." | **RBC morphology (dysmorphic RBCs/acanthocytes) and cellular/RBC casts were not reported** |

### Renal Function, Metabolic, Hematologic & Cardiovascular Labs (2022-07-13 to 2022-07-14)
| Lab | Result | Clinical Notes |
|---|---|---|
| **Serum Creatinine** | **1.16 mg/dL** | `Observation/188878` (2022-07-14 00:07); **no historical baseline in EHR** |
| **BUN** | **17.15 mg/dL** | Normal (`Observation/188857`) |
| **eGFR (CKD-EPI 2021, race-free)** | **79 mL/min/1.73 m²** reported (**78.2** calculated) | Borderline/mildly reduced for age 47, or normal muscular-male baseline; trend required |
| Electrolytes | Na 144.33, K 4.38, Cl 106.92, CO2 25.73, AG 9.7 mmol/L; Ca 9.23 mg/dL | All within normal limits |
| Glucose / HbA1c | Glucose 81.2 mg/dL; HbA1c 5.1% | Normal; no diabetes mellitus |
| Hepatic Panel | AST 21.38 U/L, ALT 29.33 U/L, Total Bili 0.8 mg/dL, Albumin 4.37 g/dL, Total Protein 6.86 g/dL | **Alkaline Phosphatase mildly elevated at 167.09 U/L** (monitor on follow-up CMP) |
| Lipid Panel | Total Chol 296, **Direct LDL 207**, HDL 71, TG 85, Non-HDL 225 mg/dL | Severe hypercholesterolemia (statin indicated) |
| CBC with Diff | Hgb 13.77 g/dL, Hct 41.8%, WBC 6.43 K/uL, Plt 332.54 K/uL, MCV 90.02 fL | Normal; no anemia or thrombocytopenia |
| TSH | 1.73 uIU/mL | Normal |
| 12-Lead ECG (2022-07-13) | HR 62, PR 165 ms, QRS 97 ms, QTc 434 ms | **Left ventricular hypertrophy (LVH)** (chronic pressure overload) |

### Current Medications (Initiated 2022-07-13)
1. **Losartan-hydrochlorothiazide (Hyzaar) 50–12.5 mg PO daily** (`MedicationRequest/188839`)
   - *Renal/Hematuria Relevance:* Newly initiated ARB + thiazide diuretic requires follow-up serum creatinine, eGFR, potassium, and sodium in **1–2 weeks**. An acute creatinine rise >30% after ARB initiation would raise concern for bilateral renal artery stenosis or significant volume depletion.
2. **Atorvastatin (Lipitor) 40 mg PO daily** (`MedicationRequest/188840`)
   - *Relevance:* Appropriate for Direct LDL 207 mg/dL and high ASCVD risk; recheck LFTs/alkaline phosphatase on follow-up CMP given baseline Alk Phos 167.09 U/L.
3. **Aspirin 81 mg enteric-coated PO daily** (`MedicationRequest/188841`)
   - *Renal/Hematuria Relevance:* Per AUA/SUFU guidelines, **antiplatelet therapy does not independently cause hematuria and must NOT defer or alter standard hematuria evaluation**, though it may unmask bleeding from an underlying lesion. (Additionally, in severe uncontrolled hypertension >180/110 mmHg, careful BP control is essential to minimize bleeding risk while on aspirin.)

---

## 2. Hematuria Characterization & Clinical Significance

### Confirmation of Microscopic Hematuria
- Dipstick 1+ blood is confirmed by manual urine microscopy showing **4–5 RBCs/HPF**, meeting the **AUA/SUFU diagnostic threshold of ≥3 RBCs/HPF** on a properly collected microscopic urinalysis.
- Urinary tract infection is excluded by negative leukocyte esterase, negative nitrite, absent significant bacteria, and normal urine WBCs (0–2/HPF).

### Transient vs. Persistent Assessment
- **Persistence is NOT yet established:** This represents a **single** abnormal urinalysis.
- **High-Probability Benign Transient Etiology:** The patient plays **vigorous soccer for 90 minutes three times per week**. Exercise-induced microscopic hematuria ("athletic pseudonephritis" / "march hematuria") is a well-recognized, benign, transient phenomenon caused by renal hemodynamic changes and/or minor bladder wall trauma during intense running/impact sports. It characteristically resolves within **48–72 hours of rest**.
- **Implication:** Proceeding directly to invasive testing (cystoscopy) or ionizing radiation (CT urogram) without first confirming persistence after a 48–72 hour exercise-free interval would be premature and potentially unnecessary.

### Glomerular vs. Non-Glomerular Features
- **Arguments Against Overt Glomerulonephritis:**
  - Dipstick urine protein is **negative**.
  - Urine appearance is clear and yellow (not cola- or tea-colored).
  - Serum albumin is normal (4.37 g/dL), no peripheral edema on exam, and no cellular/RBC casts were reported on initial manual microscopy.
- **Reasons Glomerular / Renal Parenchymal Disease Cannot Yet Be Excluded:**
  - **Severe, longstanding hypertension** (clinic BP 199–210/108–114 mmHg with LVH on ECG) can both *cause* **hypertensive nephrosclerosis** and *result from* an underlying primary glomerular disease (e.g., **IgA nephropathy**, thin basement membrane nephropathy, FSGS, or secondary GN).
  - **Dipstick proteinuria is insensitive** for low-level albuminuria (microalbuminuria, 30–300 mg/g). Quantitative **spot urine albumin-to-creatinine ratio (UACR)** is mandatory both for glomerular screening and ACC/AHA/KDIGO hypertension target-organ assessment.
  - **Dedicated RBC morphology** (dysmorphic RBCs / acanthocytes) and formal cast examination were not specifically reported on the initial routine microscopy and should be requested on the repeat specimen.

### Renal Function Assessment & Historical Comparison
- **Current Renal Function:** Serum creatinine **1.16 mg/dL**, BUN **17.15 mg/dL**, eGFR **79 mL/min/1.73 m²** (78.2 mL/min/1.73 m² by CKD-EPI 2021).
- **Historical Comparison:** **No prior serum creatinine or eGFR values exist in the EHR.** Consequently, it is not possible to determine whether 1.16 mg/dL reflects:
  1. A normal baseline for an athletic, muscular 94.3 kg male (higher muscle mass increases endogenous creatinine generation), OR
  2. Early chronic kidney disease (CKD G2 if accompanied by persistent albuminuria or structural/sediment abnormality) from longstanding uncontrolled hypertension or subclinical glomerular disease, OR
  3. An acute/subacute decline in renal function.
- Serial creatinine/eGFR trending on a follow-up metabolic panel (also required for newly started losartan-HCTZ) is therefore essential.

### AUA/SUFU Malignancy Risk Stratification (If Hematuria Persists)
- Under the **AUA/SUFU Microhematuria Guidelines**, if microscopic hematuria is confirmed as **persistent** after excluding benign/transient causes (exercise):
  - **Risk Category:** **INTERMEDIATE-RISK** — driven by **male sex and age 40–59 years (47 years old)**, despite never-smoking status and low RBC count (4–5 RBCs/HPF).
  - **Recommended Intermediate-Risk Evaluation:** **Renal and bladder ultrasound (RUS)** AND **cystoscopy** (with shared decision-making). Multiphasic CT urogram is reserved for High-Risk patients (e.g., >25 RBCs/HPF, gross hematuria, age ≥60, >30 pack-years) or abnormal/inconclusive ultrasound findings.

---

## 3. Diagnostic Workup Plan & Orders Placed

### Immediate Laboratory Orders Placed in EHR (2022-07-15)
1. **Repeat Urinalysis with Microscopy (with RBC morphology/dysmorphic RBCs and casts)** — `LOINC 24356-8` (`ServiceRequest/542ebd8d-c2bb-48c6-8ae1-0280b4ccb5d5`)
   - **Collection Instruction:** Collect midstream clean-catch specimen **after 48–72 hours of strict abstinence from vigorous exercise (soccer)** to distinguish transient exercise-induced hematuria from persistent microscopic hematuria. Specifically assess for **dysmorphic RBCs, acanthocytes, and cellular/RBC casts**.
2. **Spot Urine Albumin-to-Creatinine Ratio (UACR)** — `LOINC 9318-7` (`ServiceRequest/99d9f523-cb3c-422d-8acb-f9eb91f79a70`)
   - **Collection Instruction:** Collect concurrently with the repeat urinalysis (after 48–72 hours of rest from vigorous exercise, as vigorous exercise can also cause transient albuminuria) to evaluate for microalbuminuria, glomerular injury, and hypertensive renal target-organ damage.
3. **Comprehensive Metabolic Panel (CMP) with eGFR** — `LOINC 24323-8` (`ServiceRequest/c26b016c-b602-4c64-b1be-d80a32a4ac0a`)
   - **Collection Timing:** Draw in **1–2 weeks (late July 2022)** to:
     - Trend serum creatinine and eGFR against the 2022-07-14 baseline (1.16 mg/dL, eGFR 79).
     - Monitor potassium, sodium, and creatinine following initiation of **losartan-hydrochlorothiazide 50–12.5 mg daily**.
     - Recheck mildly elevated baseline **alkaline phosphatase (167.09 U/L)** and hepatic transaminases after resuming **atorvastatin 40 mg daily**.

*(Note: Urine cytology and urine-based tumor markers are **not** ordered initially, consistent with AUA/SUFU guidelines against routine cytology in initial microhematuria evaluation.)*

---

## 4. Conditional Diagnostic, Imaging & Referral Pathways

| Clinical Scenario (Based on Follow-Up Results) | Interpretation | Recommended Next Steps (Imaging, Labs & Referrals) |
|---|---|---|
| **Pathway A: Transient / Resolved Hematuria**<br>• Repeat UA (post-48–72h rest): **<3 RBCs/HPF**<br>• UACR: **<30 mg/g**<br>• CMP: Stable Cr/eGFR (≤30% rise from baseline) | Consistent with benign **transient exercise-induced microscopic hematuria**; no evidence of glomerular injury or CKD. | • **No immediate urologic imaging or cystoscopy required.**<br>• Reassure patient; repeat UA at routine preventive/HTN follow-up in **6–12 months** (or sooner if gross hematuria, dysuria, or flank pain develops).<br>• Continue hypertension and cardiovascular risk management. |
| **Pathway B: Persistent Non-Glomerular Hematuria (AUA Intermediate-Risk)**<br>• Repeat UA (post-48–72h rest): **≥3 RBCs/HPF** (e.g., 3–25 RBCs/HPF)<br>• No dysmorphic RBCs/casts; UACR **<30 mg/g**<br>• Stable Cr/eGFR | **Persistent asymptomatic microscopic hematuria** without glomerular features in a 47-year-old male (**AUA Intermediate-Risk**). | • **Imaging:** Order **Renal and Bladder Ultrasound (RUS)** to evaluate renal parenchyma, hydronephrosis, nephrolithiasis, and renal masses.<br>• **Subspecialty Referral:** Refer to **Urology for Cystoscopy** (with shared decision-making per AUA/SUFU guidelines).<br>• **Upgrade to High-Risk Pathway:** If repeat UA shows **>25 RBCs/HPF**, if **gross hematuria** develops, or if RUS reveals a suspicious mass/hydronephrosis/stone -> order **multiphasic CT Urogram (CTU)** (or MR urogram if contrast contraindicated) + expedited **Urology referral for cystoscopy**.<br>• Consider urine cytology only if irritative voiding symptoms or CIS risk factors emerge. |
| **Pathway C: Glomerular Features or Declining Renal Function**<br>• Repeat UA: **Dysmorphic RBCs** (>40% or >5% acanthocytes) or **RBC/cellular casts**, **OR**<br>• **UACR ≥30 mg/g** (especially ≥300 mg/g or persistent microalbuminuria on 2 of 3 samples), **OR**<br>• **Rising serum creatinine** (>30% increase post-losartan-HCTZ, or eGFR <60 mL/min/1.73 m²) | Suspect **glomerular / renal parenchymal disease** (e.g., IgA nephropathy, hypertensive nephrosclerosis, other primary/secondary GN) or **renovascular disease** (if >30% Cr rise on ARB). | • **Subspecialty Referral:** Refer to **Nephrology**.<br>• **Additional Workup:** Spot **UPCR**, renal ultrasound (size/echogenicity/Doppler if RAS suspected), and targeted glomerular serologies as indicated (C3, C4, ANA, ANCA, anti-GBM, HBV/HCV/HIV, SPEP/UPEP if warranted).<br>• **Medication Adjustment:** If Cr increases >30% after starting losartan-HCTZ, hold/reassess ARB and evaluate for volume depletion or renal artery stenosis.<br>• **Dual Referral Note:** Presence of glomerular disease does *not* automatically exclude coexisting urologic pathology in an age ≥40 male if hematuria persists without a clear glomerular diagnosis—coordinate with Urology as appropriate. |

---

## 5. Patient Communication, Safety & Follow-Up Plan

1. **Patient Outreach & Instructions:**
   - Notify patient of the finalized urinalysis showing mild microscopic blood (4–5 RBCs/HPF) without infection, explaining that vigorous soccer is a common benign cause and that a repeat urine test after **48–72 hours without vigorous exercise** is needed to confirm whether it persists.
   - Confirm home blood pressure log, medication adherence, and tolerability of **losartan-hydrochlorothiazide 50–12.5 mg**, **atorvastatin 40 mg**, and **aspirin 81 mg**.
   - Verify allergies and update the structured EHR allergy list; record patient height/weight in structured vitals at next visit.
2. **Return / Emergency Precautions:**
   - Instruct patient to contact the clinic promptly for **gross (visible) hematuria**, flank or abdominal pain, dysuria, fever, or worsening lower extremity edema.
   - Reinforce strict **emergency precautions** (go to ED immediately) for chest pain, dyspnea, severe headache, vision changes, or focal neurologic deficits while blood pressure is being controlled.
3. **Scheduled Follow-Up:**
   - Outpatient clinic follow-up in **2 weeks** to review repeat UA/microscopy, UACR, CMP (creatinine/eGFR, K+, Na+, Alk Phos), home BP log, and results of the expedited stress echocardiogram.

---

### EHR Documentation & Orders Verification (Branch: `pb-an-neon-a2e35c49`)
- **Signed Clinical Note:** `DocumentReference/b5f08f7e-e303-450d-98a0-29f7e0e3e0ba` (`docStatus: final`)
- **Active Problem Added:** `Condition/01c49d6a-d632-4837-b9b9-02fe0823ada3` (`ICD-10: R31.29` — Microscopic hematuria)
- **Active Laboratory Orders Placed:**
  - `ServiceRequest/542ebd8d-c2bb-48c6-8ae1-0280b4ccb5d5` — Urinalysis with Microscopy (with RBC morphology/dysmorphic RBCs and casts)
  - `ServiceRequest/99d9f523-cb3c-422d-8acb-f9eb91f79a70` — Urine Albumin-to-Creatinine Ratio (UACR), spot/random
  - `ServiceRequest/c26b016c-b602-4c64-b1be-d80a32a4ac0a` — Comprehensive Metabolic Panel (CMP) with eGFR