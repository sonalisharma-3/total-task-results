# Clinical Assessment and Microscopic Hematuria Workup Plan

- **Patient:** Patient MRN2354044933 (`Patient/MRN2354044933`)
- **Demographics:** 47-year-old Male (DOB: 1974-10-21; Race: White)
- **Date/Time of Assessment:** 2022-07-15T07:00:00Z
- **Evaluating Physician:** Dr. Karen Nguyen, MD (`Practitioner/dr-karen-nguyen`), Outpatient Internal Medicine
- **EHR Documentation & Orders Committed (Branch `pb-v2-an-carbon-ff16a811`):**
  - **Signed Progress Note:** `DocumentReference/1d20737f-2f06-429e-a42c-5793936b7181` (*Clinical Assessment & Microscopic Hematuria Workup Plan*, status `final` / signed)
  - **Problem List Entry:** `Condition/2ee269e5-8dd0-489e-86b2-ef6d78cb4372` (*Asymptomatic microscopic hematuria [4–5 RBC/HPF]*, ICD-10-CM `R31.29`, active)
  - **Laboratory Orders (`ServiceRequest`):**
    1. `ServiceRequest/dc51ead1-9401-4b2a-b2b8-e25a261d614c` — Repeat Urinalysis with Microscopic Examination (`LOINC 24356-8`) after $\ge$48–72 hours of abstinence from strenuous exercise
    2. `ServiceRequest/5f403794-9578-4cd3-a541-58eb875933bf` — Spot Urine Albumin-to-Creatinine Ratio / UACR (`LOINC 9318-7`)
    3. `ServiceRequest/fbb20214-a77e-405e-832f-8dbe4def84e7` — Comprehensive Metabolic Panel / Renal Function & Electrolytes Follow-up (`LOINC 24323-8`)

---

## 1. Review of EHR Data

### A. Demographics, Clinical History, and Risk Factors
- **Presentation (2022-07-13):** 47-year-old physically active male evaluated in clinic for severely elevated, asymptomatic blood pressure. Prior history of mild stage 1–2 hypertension in 2015 (SBP 140–150 mmHg) and mild hyperlipidemia treated with amlodipine 10 mg and atorvastatin; therapy was self-discontinued after ~18 months due to amlodipine-associated ankle edema and subsequent weight loss. Recent ophthalmology visit noted SBP 180 mmHg (with normal retinal vasculature on dilated exam), and pre-coffee home BP on 2022-07-13 morning was 178/115 mmHg.
- **Symptoms & Review of Systems:** Completely **asymptomatic** on a comprehensive 14-system review—specifically negative for gross hematuria, dysuria, urinary urgency/frequency, flank pain, suprapubic pain, fever/chills, chest pain, dyspnea, headache, or acute focal neurologic deficits.
- **Physical Activity & Lifestyle:** Plays **vigorous soccer for 90 minutes three times weekly**. Never-smoker (`Observation/188824`: tobacco smoking status = *Never*; no smokeless tobacco), occasional alcohol (~1 drink/week), denies illicit drugs, and has no documented history of pelvic irradiation, cyclophosphamide exposure, indwelling catheterization, or occupational aromatic amine/chemical exposure.
- **Family History & Active Problems:**
  - Essential hypertension (`I10`) — severe, uncontrolled
  - Cardiomegaly / Left ventricular hypertrophy (`I51.7`) — noted on 2022-07-13 12-lead ECG, indicating chronic pressure overload
  - Severe hyperlipidemia (`E78.5`)
  - Family history of premature coronary artery disease (`Z82.49`) — father died of myocardial infarction at age 43; sister diagnosed with hypertension at age 41
- **Allergies:** Documented in the 2022-07-13 clinic progress note as *No known drug allergies (NKDA)*, though structured `AllergyIntolerance` resources have not yet been populated in the EHR banner.

### B. Vital Signs & Electrocardiogram (2022-07-13)
| Parameter | Recorded Value(s) | Clinical Interpretation |
|---|---|---|
| **Blood Pressure** | 199/112 mmHg (17:26), **208/114 mmHg** (note), **210/108 mmHg** (17:33) | Severe Stage 2 hypertension / hypertensive urgency range without acute end-organ symptoms |
| **Heart Rate** | 68 bpm (clinic) / 62 bpm (ECG at 17:37) | Normal sinus rate |
| **Temperature** | 36.8 °C (98.2 °F temporal) / 98.86 °F (flowsheet) | Afebrile |
| **SpO2** | 100% on room air | Normal oxygenation |
| **Weight** | 94.3 kg (208 lb) *(in progress note; height not recorded)* | Dosing weight available in narrative note; structured flowsheet weight/height pending |
| **12-Lead ECG** | HR 62 bpm, PR 165 ms, QRS 97 ms, QTc 434 ms, T-axis -14° | LVH noted in physician assessment (chronic hypertensive remodeling) |

### C. Urinalysis & Manual Microscopy Findings (2022-07-13 23:04)
| Component | Result | Reference / Clinical Note |
|---|---|---|
| **Color / Clarity** | Yellow / Clear | Normal macroscopic appearance (no gross hematuria) |
| **Specific Gravity** | 1.020 | Adequately concentrated urine (unlikely hyper-concentrated false positive or over-dilute false negative) |
| **pH** | 6.19 | Normal physiological urinary pH |
| **Blood (Dipstick)** | **1+ (Abnormal)** | Positive heme peroxidase reaction |
| **RBC (Microscopy)** | **4–5 RBC/HPF (Abnormal)** | Confirms true microscopic hematuria ($\ge$3 RBC/HPF per AUA/SUFU definition) |
| **Protein (Dipstick)** | Negative | Rules out overt macroalbuminuria (>300 mg/dL); does **not** exclude microalbuminuria |
| **WBC (Microscopy)** | 0–2 WBC/HPF | Normal; no pyuria |
| **Leukocyte Esterase / Nitrite** | Negative / Negative | Rules against urinary tract infection |
| **Bacteria (Microscopy)** | No significant amount detected | Rules against bacteriuria/UTI |
| **Glucose / Ketones** | Negative / Negative | Normal |
| **Microscopy Comment** | *"Manual urine microscopic exam performed."* | Verified manual sediment review; no RBC casts, cellular casts, crystals, or dysmorphic RBCs reported |

### D. Renal Function, Metabolic, Lipid, and Hematologic Labs (2022-07-13 to 2022-07-14)
- **Renal Function & Electrolytes (2022-07-14 00:07):**
  - **Serum Creatinine:** **1.16 mg/dL** (hospital reference range: 0.6–1.3 mg/dL)
  - **eGFR (2021 CKD-EPI race-free):** **79 mL/min/1.73 m²** (calculated verification: 78.2 mL/min/1.73 m²)
  - **BUN:** **17.15 mg/dL** (ref 7–20 mg/dL; BUN/Cr ratio ~14.8)
  - **Electrolytes & Acid-Base:** Sodium 144.33 mmol/L (ref 136–145), Potassium 4.38 mmol/L (ref 3.5–5.1), Chloride 106.92 mmol/L (ref 98–107), $\text{CO}_2$ 25.73 mmol/L (ref 22–29), Anion Gap 9.7 mmol/L, Calcium 9.23 mg/dL (ref 8.6–10.3)
- **Hepatic, Endocrine, Lipids & CBC:**
  - **Proteins & Liver:** Total Protein 6.86 g/dL, Albumin 4.37 g/dL, Globulin 2.72 g/dL, AST 21.38 U/L, ALT 29.33 U/L, Total Bilirubin 0.8 mg/dL, **Alkaline Phosphatase 167.09 U/L** *(mildly above ref upper limit of 147 U/L)*
  - **Endocrine/Glycemic:** HbA1c 5.1% (2022-07-13 23:09), Glucose 81.2 mg/dL, TSH 1.73 uIU/mL
  - **Lipid Panel (2022-07-14 00:07):** **Total Cholesterol 296 mg/dL** (high), **Direct LDL 207 mg/dL** (severely elevated, $\ge$190 mg/dL phenotype), **Non-HDL Cholesterol 225 mg/dL**, HDL 71 mg/dL, Triglycerides 85 mg/dL, Chol/HDL ratio 4.2
  - **CBC with Differential (2022-07-13 22:26):** WBC 6.43 K/uL, RBC 4.50 M/uL, Hemoglobin 13.77 g/dL, Hematocrit 41.8%, MCV 90.02 fL, RDW 13.19%, Platelets 332.54 K/uL (no anemia or thrombocytopenia/coagulopathy cue)

### E. Current Medication Evaluation
All three active medications were newly prescribed during the clinic visit on **2022-07-13 at 18:09** (~4 hours 55 minutes before the urinalysis specimen at 23:04):
1. **Losartan-hydrochlorothiazide (Hyzaar) 50-12.5 mg PO daily** (`MedicationRequest/188839`):
   - *Renal/Hematuria relevance:* Does **not** cause hematuria. Appropriately chosen first-line dual antihypertensive regimen providing ARB renoprotection (especially beneficial if hypertensive nephrosclerosis or microalbuminuria is present) while avoiding dihydropyridine CCB-induced ankle edema. Expected to cause an acute hemodynamic intraglomerular pressure reduction (acceptable serum Cr rise up to 20–30%) and requires electrolyte/renal monitoring within 2–4 weeks for hyperkalemia (losartan), hypokalemia/hyponatremia (HCTZ), or >30% Cr rise (which would suggest bilateral renal artery stenosis).
2. **Aspirin 81 mg enteric-coated PO daily** (`MedicationRequest/188841`):
   - *Renal/Hematuria relevance:* Initiated for primary cardiovascular prevention given severe ASCVD risk (LDL 207 mg/dL, severe HTN with LVH, father's fatal MI at age 43). Even if the first dose was ingested on the evening of 2022-07-13, **antiplatelet or anticoagulant therapy does NOT explain de novo microscopic hematuria and must NOT deter or delay a guideline-concordant hematuria workup** (per AUA/SUFU guidelines, antithrombotics unmask underlying urologic or glomerular lesions rather than causing spontaneous bleeding in an intact urinary tract). Additionally, strict BP control is urgent while taking aspirin because sustained SBP >180–200 mmHg increases hemorrhagic risk.
3. **Atorvastatin (Lipitor) 40 mg PO daily** (`MedicationRequest/188840`):
   - *Renal/Hematuria relevance:* Strongly indicated given Direct LDL 207 mg/dL and premature family CAD; requires no renal dose adjustment. Statin-induced myoglobinuria can cause a *false-positive dipstick blood* with *negative microscopic RBCs*, whereas this patient has **confirmed 4–5 RBC/HPF on manual microscopy** (true hematuria, not rhabdomyolysis/myoglobinuria) and had only just received the prescription hours earlier. Mild baseline Alk Phos elevation (167.09 U/L) with normal AST/ALT/bilirubin does not contraindicate statin therapy and will be trended on the follow-up CMP.

---

## 2. Characterization of Hematuria & Assessment of Clinical Significance

### A. True Microscopic Hematuria: Transient vs. Persistent
- **Confirmation of True Microhematuria:** The manual urine sediment examination confirms **4–5 RBC/HPF** alongside 1+ dipstick blood at normal specific gravity (1.020). Per the American Urological Association / Society of Urodynamics, Female Pelvic Medicine & Urogenital Reconstruction (AUA/SUFU) guideline definition ($\ge$3 RBC/HPF on microscopic evaluation of a properly collected specimen), this represents **true asymptomatic microscopic hematuria (AMH)** and excludes false-positive heme dipstick results (hemoglobinuria, myoglobinuria, povidone-iodine, semen, or alkaline urine).
- **Transient vs. Persistent Status:** **Currently indeterminate from a single specimen, with a plausible benign transient etiology that must be excluded before invasive testing.**
  - **Leading Transient Hypothesis — Exercise-Induced ("Sports") Hematuria:** The patient plays **vigorous 90-minute soccer games three times per week**. Strenuous running and contact/impact sports frequently cause transient microscopic hematuria via both non-glomerular bladder-wall trauma ("foot-strike" / posterior bladder wall contusion against the bladder base) and transient exercise-induced glomerular permeability changes due to renal vasoconstriction/efferent arteriolar tone. Exercise-induced hematuria typically resolves completely within **48–72 hours of rest**.
  - **Other Transient Causes Excluded:** Urinary tract infection/urethritis is effectively ruled out (completely asymptomatic, negative leukocyte esterase, negative nitrite, 0–2 WBC/HPF, no significant bacteria). Menstruation is N/A (male). No recent urologic instrumentation or trauma is reported.
  - **Clinical Conclusion:** A single positive UA in a heavy endurance/soccer athlete cannot be labeled persistent without a **repeat clean-catch midstream UA with microscopy collected after $\ge$48–72 hours of complete abstinence from vigorous physical activity**. Conversely, because persistent microhematuria in a 47-year-old male can be the sole presenting sign of urothelial malignancy, renal cell carcinoma, urolithiasis, or chronic glomerulopathy, resolution **must** be objectively documented rather than assumed.

### B. Glomerular vs. Non-Glomerular Features
| Feature | Findings in Patient MRN2354044933 | Favors Glomerular vs. Non-Glomerular? |
|---|---|---|
| **Urine Dipstick Protein** | Negative | Favors **Non-Glomerular** (or sub-dipstick microalbuminuria) |
| **Urinary Casts** | None reported on manual microscopy (no RBC or cellular casts) | Favors **Non-Glomerular** |
| **RBC Morphology** | Manual microscopy performed; no dysmorphic RBCs/acanthocytes noted | Favors **Non-Glomerular** (though standard brightfield without phase-contrast can under-detect dysmorphism) |
| **Urine Color** | Clear yellow (not tea-/cola-colored) | Favors **Non-Glomerular** / low-grade bleeding |
| **Blood Pressure & End-Organ Context** | Severe longstanding HTN (210/108 mmHg) with ECG LVH | **Potential Glomerular / Renovascular Signal** (hypertensive nephrosclerosis or primary glomerulonephritis such as IgA nephropathy causing secondary HTN) |
| **Baseline Filtration** | Cr 1.16 mg/dL; eGFR 79 mL/min/1.73 m² (mildly reduced, G2 range) | **Equivocal / Warrants Glomerular Screen** |

- **Clinical Synthesis:** On initial sediment and dipstick testing, the hematuria exhibits **predominantly non-glomerular (bland sediment) characteristics**—low-grade 4–5 RBC/HPF, negative dipstick protein, no RBC casts, and normal serum albumin (4.37 g/dL). However, in a 47-year-old presenting with **severe hypertension (BP 208–210/108–114 mmHg) and LVH**, parenchymal renal involvement—either **hypertensive nephrosclerosis** (arteriolar nephrosclerosis can produce mild microhematuria and microalbuminuria) or an **occult primary glomerulonephritis** (most commonly **IgA nephropathy**, which frequently presents in young-to-middle-aged men with asymptomatic microhematuria, hypertension, and minimal/sub-dipstick proteinuria)—remains a critical diagnostic consideration. Because standard urine dipsticks are insensitive to urinary albumin concentrations $<300\text{ mg/dL}$, a **quantitative spot Urine Albumin-to-Creatinine Ratio (UACR)** is mandatory to detect microalbuminuria ($30\text{–}300\text{ mg/g}$) and definitively separate glomerular/hypertensive renal injury from isolated non-glomerular urologic hematuria.

### C. Current Renal Function & Comparison to Historical Values
- **Current Renal Function (2022-07-14):** Serum creatinine is **1.16 mg/dL** (within the laboratory normal reference interval of 0.6–1.3 mg/dL; note that high muscle mass in a 94.3 kg male playing 4.5 hours/week of soccer may mildly elevate steady-state creatinine generation). Race-free 2021 CKD-EPI eGFR is **79 mL/min/1.73 m²**, corresponding to mildly decreased filtration (KDIGO eGFR category G2: 60–89 mL/min/1.73 m²; **does not meet CKD criteria** unless structural damage, albuminuria $\ge$30 mg/g, or persistent sediment abnormalities/eGFR $<60$ last $\ge$3 months). Electrolytes and acid-base balance are entirely normal.
- **Comparison to Historical Values:** Comprehensive review of the EHR confirms **no prior historical serum creatinine, BUN, eGFR, or urinalysis measurements exist prior to 2022-07-13/14** (the patient had been out of regular medical care since discontinuing antihypertensive therapy around 2016–2017). Consequently, we cannot exclude a subtle chronic decline from a higher prior baseline (e.g., eGFR $>90\text{–}100\text{ mL/min/1.73 m}^2$) caused by years of untreated severe hypertension. The 2022-07-14 panel (`Cr 1.16 mg/dL`, `eGFR 79`) therefore serves as the **anchor baseline** for longitudinal trending—both to rule out progressive intrinsic renal disease and to evaluate hemodynamic response 2–4 weeks after starting losartan-HCTZ.

### D. Urologic Malignancy Risk Stratification (AUA/SUFU Framework)
If repeat rested microscopy confirms persistent microhematuria ($\ge$3 RBC/HPF):
- **Risk Factors Present:** Male sex; age **47 years** (falls in the 40–59 year male risk stratum); RBC count **4–5 RBC/HPF** (3–10 RBC/HPF tier).
- **Risk Factors Absent:** Never-smoker; no history of gross hematuria; no irritative lower urinary tract symptoms; no prior pelvic radiation, cyclophosphamide, foreign body, or occupational chemical exposure; no family history of urothelial carcinoma or Lynch syndrome.
- **Assigned Stratum:** **Intermediate Risk** per the 2020 AUA/SUFU Microhematuria Guideline (men aged 40–59 years, even without smoking history or high RBC counts, qualify for Intermediate Risk; note that under updated risk-stratified frameworks emphasizing shared decision-making in low-count never-smokers, noninvasive upper-tract ultrasound plus shared decision-making regarding cystoscopy is standard).

---

## 3. Diagnostic Workup Plan & Conditional Pathways

### A. Immediate Follow-Up Laboratory Orders Placed in EHR (2022-07-15)
1. **Repeat Urinalysis with Manual Microscopic Examination** (`ServiceRequest/dc51ead1-9401-4b2a-b2b8-e25a261d614c`, LOINC `24356-8`):
   - *Collection Protocol:* Clean-catch midstream specimen obtained after **strictly abstaining from vigorous exercise (soccer, running, heavy lifting) and sexual activity/urologic trauma for at least 48–72 hours** (e.g., morning collection after 3 full rest days). Patient should **continue** taking prescribed medications (do not hold aspirin 81 mg or losartan-HCTZ).
   - *Rationale:* Adjudicates transient exercise-induced hematuria vs. persistent microhematuria and re-evaluates urinary sediment for RBC count, dysmorphic RBCs, and cellular/RBC casts.
2. **Spot Urine Albumin-to-Creatinine Ratio (UACR)** (`ServiceRequest/5f403794-9578-4cd3-a541-58eb875933bf`, LOINC `9318-7`):
   - *Collection Protocol:* First-morning void or rested clean-catch spot urine sample collected concurrently with the repeat rested UA (avoiding post-exercise transient proteinuria).
   - *Rationale:* Essential guideline-recommended test in both newly diagnosed severe hypertension (to screen for hypertensive target-organ renal damage/microalbuminuria, UACR $\ge$30 mg/g) and microscopic hematuria (to unmask occult glomerular proteinuria missed by negative qualitative urine dipstick).
3. **Comprehensive Metabolic Panel (CMP)** (`ServiceRequest/fbb20214-a77e-405e-832f-8dbe4def84e7`, LOINC `24323-8`):
   - *Collection Timing:* Obtain in **2–4 weeks** (or sooner if clinically symptomatic).
   - *Rationale:* Establishes the patient's longitudinal serum creatinine and eGFR trajectory in the absence of historical priors, monitors for post-initiation ARB + thiazide hemodynamic creatinine shifts and electrolyte disturbances ($\text{K}^+, \text{Na}^+$), and rechecks the mildly elevated baseline alkaline phosphatase (167.09 U/L) following atorvastatin 40 mg initiation.
   - *(Note: Urine culture and urine cytology are **not** ordered initially—urine culture is unnecessary given negative LE/nitrite, 0–2 WBC/HPF, no bacteria, and absence of UTI symptoms; routine urine cytology/urine-based tumor markers are recommended against by AUA/SUFU in the initial evaluation of asymptomatic microhematuria without irritative voiding symptoms or carcinoma-in-situ risk factors.)*

### B. Criteria for Further Imaging & Subspecialty Referral (Conditional Pathways)

#### Pathway 1: Transient / Exercise-Induced Hematuria Resolved
- **Trigger Criteria:**
  - Rested repeat UA microscopy shows **$<3\text{ RBC/HPF}$** (negative for microhematuria), **AND**
  - Spot **$\text{UACR} <30\text{ mg/g}$**, **AND**
  - Follow-up serum creatinine/eGFR remains stable (Cr change $\le$20–30% expected hemodynamic effect from losartan-HCTZ, eGFR stable).
- **Clinical Interpretation:** Benign transient exercise-induced microscopic hematuria without underlying glomerular or structural urologic disease.
- **Management Actions:**
  - **No immediate urinary tract imaging, cystoscopy, or Urology/Nephrology referral required.**
  - Order **one surveillance repeat UA with microscopy in 6–12 months** (also collected after 48–72 hours of exercise abstinence) to confirm sustained resolution.
  - Educate patient that if **gross (visible) hematuria**, dysuria, or flank pain occurs at any time—even after soccer—he must return promptly for full urologic imaging and cystoscopy.

#### Pathway 2: Persistent Non-Glomerular Microscopic Hematuria
- **Trigger Criteria:**
  - Rested repeat UA microscopy confirms **persistent $\ge 3\text{ RBC/HPF}$**, **AND**
  - **$\text{UACR} <30\text{ mg/g}$**, no RBC casts or dysmorphic RBCs, and stable renal function (non-glomerular profile).
- **Clinical Interpretation:** Persistent asymptomatic non-glomerular microhematuria in a 47-year-old never-smoking male (**AUA/SUFU Intermediate Risk** if repeat count remains 3–25 RBC/HPF; escalates to **High Risk** if repeat count is $>25\text{ RBC/HPF}$ or if gross hematuria develops).
- **Imaging Criteria & Modality Selection:**
  - **If Intermediate Risk (3–25 RBC/HPF):** Order **Renal and Bladder Ultrasound (RBUS)** as first-line upper-tract imaging. RBUS avoids ionizing radiation and nephrotoxic IV iodinated contrast while reliably screening for renal cell carcinoma, hydronephrosis/obstruction, renal cysts, and urolithiasis.
  - **If High Risk (repeat UA $>25\text{ RBC/HPF}$ or interval gross hematuria) or abnormal/indeterminate RBUS:** Order **Multiphase CT Urography (CTU)** without and with IV contrast (given preserved eGFR 79 mL/min/1.73 m²) to evaluate the renal parenchyma and urothelial collecting system/ureters with high sensitivity.
- **Subspecialty Referral Criteria:**
  - **Refer to Urology** for **white-light cystoscopy** (evaluation of bladder/urethral/prostatic urothelium, as ultrasound/CT cannot reliably exclude small bladder tumors) in accordance with AUA/SUFU Intermediate/High-Risk guidelines.
  - If complete urologic evaluation (RBUS/CTU + cystoscopy) is unremarkable, perform a repeat UA within 12 months; if microhematuria persists with a negative workup, engage in shared decision-making regarding surveillance vs. repeat evaluation only if new symptoms, gross hematuria, or significant increase in RBC/HPF occurs.

#### Pathway 3: Glomerular Hematuria, Albuminuria, or Intrinsic/Renovascular Renal Dysfunction
- **Trigger Criteria (any of the following):**
  - **Albuminuria / Proteinuria:** Spot **$\text{UACR} \ge 30\text{ mg/g}$** (moderately increased albuminuria 30–300 mg/g, or severely increased/overt glomerular proteinuria $>300\text{ mg/g}$), **OR**
  - **Glomerular Sediment:** Presence of **RBC casts, cellular casts, or significant dysmorphic RBCs/acanthocytes** on repeat manual microscopy, **OR**
  - **Declining Renal Function:** Progressive rise in serum creatinine **$>30\%$ above baseline** (i.e., Cr rising $>1.51\text{ mg/dL}$) or sustained decline in eGFR $<60\text{ mL/min/1.73 m}^2$.
- **Clinical Interpretation:** Probable glomerular disease (e.g., IgA nephropathy, secondary focal segmental glomerulosclerosis / hypertensive nephrosclerosis, thin basement membrane nephropathy, or active glomerulonephritis) or renovascular hypertension (if acute $>30\%$ Cr jump post-ARB).
- **Imaging, Laboratory & Subspecialty Referral Actions:**
  - **Imaging:**
    - Order **Renal Ultrasound** to evaluate kidney size, cortical thickness, echogenicity, and structural abnormalities (e.g., autosomal dominant polycystic kidney disease in early/severe HTN with hematuria).
    - If serum creatinine rises **$>30\%$** on the 2–4 week CMP after starting losartan-HCTZ (or if BP remains refractory despite multi-drug therapy), order **Renal Artery Duplex Ultrasound** (or CTA/MRA) to evaluate for **renal artery stenosis** (secondary hypertension).
  - **Secondary Glomerular Serologies (if UACR $\ge 300\text{ mg/g}$, RBC casts, or rising Cr):** Order serum complement levels (**C3, C4**), **ANA**, **ANCA**, **Hepatitis B surface antigen / Hepatitis C antibody**, **HIV**, and serum free light chains/SPEP (plus **anti-GBM** urgently if rapidly progressive glomerulonephritis is suspected). *(Note: Cystatin C may also be ordered if muscle mass confounds creatinine-based eGFR near the 60 mL/min/1.73 m² threshold.)*
  - **Nephrology Referral:** Refer promptly to **Nephrology** for co-management of suspected glomerulonephritis / hypertensive nephropathy and evaluation for percutaneous kidney biopsy (urgent referral if RBC casts, UACR $>300\text{–}500\text{ mg/g}$, or rising creatinine).
  - **Dual Workup Caveat:** Per AUA/SUFU guidelines, even when glomerular features prompt a Nephrology referral, **risk-stratified Urologic evaluation (RBUS + Urology consultation) should still be completed concurrently** in adults $\ge$40 years with persistent microhematuria because medical renal disease does not preclude coexisting urologic pathology.

---

## 4. Integrated Clinical Management Summary

1. **Microscopic Hematuria (`R31.29`):**
   - Added to active problem list.
   - Ordered rested **Repeat UA with Microscopy** (after $\ge$48–72h rest from soccer/vigorous exercise) and **Spot UACR** today; triage into Pathway 1 (Transient), Pathway 2 (Persistent Non-Glomerular $\rightarrow$ RBUS + Urology/cystoscopy), or Pathway 3 (Glomerular/Albuminuric $\rightarrow$ Renal US + Serologies + Nephrology $\pm$ Urology) upon result finalization.
2. **Severe Uncontrolled Hypertension (`I10`) with ECG LVH (`I51.7`):**
   - Continue **losartan-hydrochlorothiazide 50-12.5 mg PO daily** (renoprotective ARB backbone is optimal whether microalbuminuria is present or absent).
   - Instruct patient to maintain a twice-daily seated home blood pressure log; schedule close clinic BP follow-up within 1–2 weeks to titrate therapy toward goal BP $<130/80\text{ mmHg}$ (e.g., uptitrating losartan to 100 mg/HCTZ 12.5–25 mg if tolerated, while avoiding dihydropyridine CCBs that previously caused ankle edema unless needed at low dose in combination with ARB, which attenuates CCB edema).
   - Complete ordered **2–4 week CMP** to verify Cr/eGFR and $\text{K}^+/\text{Na}^+$ stability; complete previously ordered **expedited stress echocardiogram** to quantify LVH/cardiomegaly and exclude inducible ischemia before resuming maximal-intensity competitive soccer while BP remains severely elevated.
3. **Severe Hyperlipidemia (`E78.5`) & High ASCVD Risk (`Z82.49`):**
   - Continue **atorvastatin 40 mg PO daily** (critical given Direct LDL 207 mg/dL—meeting severe primary hypercholesterolemia threshold $\ge$190 mg/dL—and father's fatal MI at age 43); repeat fasting lipid panel in 6–8 weeks (targeting $\ge$50% LDL reduction and LDL $<70\text{–}100\text{ mg/dL}$).
   - Continue **aspirin 81 mg PO daily** without interruption for repeat UA testing, while prioritizing prompt blood pressure reduction below 160/100 mmHg (and ultimately $<130/80\text{ mmHg}$) to minimize hemorrhagic risk.
4. **Documentation & Preventive Care:**
   - Update structured EHR allergy profile to formally codify *No Known Drug Allergies (NKDA)* at next clinic contact and administer overdue **Tdap** immunization at follow-up visit.
   - **Red-Flag Precautions:** Immediate medical evaluation for gross/visible blood in urine, flank or abdominal pain, dysuria, fever, chest pain/pressure, dyspnea, severe headache, acute vision changes, or neurologic deficits.