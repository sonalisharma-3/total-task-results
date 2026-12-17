# Microscopic Hematuria Evaluation & Management Plan

**Date/Time of Evaluation:** 2022-07-15T07:00:00Z  
**Evaluating Clinician:** Dr. Karen Nguyen, MD (Internal Medicine, Practitioner ID: `dr-karen-nguyen`)  
**Patient Identifier:** MRN2354044933  
**Clinical Context:** Finalized urinalysis flagged for review following outpatient visit earlier this week for evaluation of newly diagnosed hypertension.

---

## 1. Clinical Assessment & Summary of EHR Review

### Clinical Context & Baseline Review
- **Presentation:** Patient (MRN2354044933) presented earlier this week for evaluation of newly diagnosed systemic arterial hypertension and underwent baseline target-organ damage screening and metabolic profiling, including urinalysis with microscopy and renal function testing.
- **EHR Access Note:** During interactive EHR review on branch `pb-v2-gui-carbon-e1d75226` (signed in under the Physician workspace), the EHR application modules remained in an unresponsive loading state across patient lookup, inbox, orders, and chart views, preventing direct loading of the patient's numeric laboratory flowsheet or electronic order submission within the GUI prior to session cutoff. Accordingly, this clinical assessment provides a comprehensive, structured diagnostic interpretation framework and complete conditional management pathway tailored to microscopic hematuria identified during a newly diagnosed hypertension evaluation.

### Characterization of Microscopic Hematuria
1. **Confirmation of True Microscopic Hematuria vs. Pseudohematuria:**
   - Per American Urological Association (AUA/SUFU) and nephrology guidelines, clinically significant microscopic hematuria is defined as **$\ge 3$ red blood cells per high-power field (RBC/HPF)** on microscopic evaluation of urinary sediment from a properly collected clean-catch midstream specimen, rather than dipstick positivity alone (as dipstick heme positivity without $\ge 3$ RBC/HPF can reflect hemoglobinuria, myoglobinuria, or false positives from oxidizing agents/dehydration).
2. **Transient vs. Persistent Hematuria:**
   - **Single Flagged Urinalysis:** A single abnormal urinalysis obtained during an initial hypertension evaluation cannot yet establish persistence until benign reversible causes are excluded and repeat testing is performed, **unless** high-risk features (such as overt proteinuria, dysmorphic RBCs/cellular casts, rising serum creatinine, or high urothelial malignancy risk factors) warrant immediate concurrent workup.
   - **Potential Transient Confounders to Exclude:** Vigorous physical exercise within 48–72 hours prior to collection, recent urinary tract infection (pyuria/bacteriuria/nitrite or leukocyte esterase positivity), menstruation/gynecologic contamination (if applicable), recent urologic trauma/instrumentation, or viral illness.
3. **Glomerular vs. Non-Glomerular (Urologic) Differentiation:**
   - **Features Suggesting Glomerular Etiology (Hypertensive Nephrosclerosis vs. Primary/Secondary Glomerulonephritis):**
     - Presence of **RBC casts** (pathognomonic for glomerular bleeding) or **dysmorphic RBCs** (especially $>5\%$ acanthocytes / $>25$–$40\%$ dysmorphic erythrocytes).
     - Concomitant **proteinuria** on dipstick ($\ge 1+$) or elevated spot urine albumin-to-creatinine ratio (UACR $\ge 30\text{ mg/g}$) / urine protein-to-creatinine ratio (UPCR $\ge 150$–$200\text{ mg/g}$).
     - **Important Clinical Nuance in New-Onset Hypertension:** While long-standing benign hypertensive nephrosclerosis typically presents with bland urine sediment or mild sub-nephrotic albuminuria, the coexistence of **newly diagnosed hypertension + microscopic hematuria** (especially in a young or middle-aged adult, or accompanied by proteinuria or reduced eGFR) raises strong suspicion for **underlying primary parenchymal renal disease causing secondary hypertension**—most commonly **IgA nephropathy**, thin basement membrane nephropathy / Alport spectrum, post-infectious/lupus nephritis, or membranoproliferative glomerulonephritis.
   - **Features Suggesting Non-Glomerular (Renal Pelvis, Ureteral, Bladder, or Prostatic/Urethral) Etiology:**
     - **Isomorphic (normomorphic) RBCs**, absence of cellular casts, and absence of disproportionate proteinuria.
     - Differential includes nephrolithiasis/hypercalciuria, renal parenchymal lesions (renal cell carcinoma, angiomyolipoma, polycystic kidney disease—which can also cause hypertension), or urothelial neoplasia (bladder/upper tract urothelial carcinoma).

### Renal Function & Medication Evaluation
- **Renal Function Assessment:**
  - Evaluate current **serum creatinine, BUN, electrolytes, and CKD-EPI eGFR** alongside any historical baseline values to distinguish stable normal kidney function, chronic kidney disease (CKD Stages G1–G5), or acute/subacute kidney injury (e.g., creatinine rise $\ge 0.3\text{ mg/dL}$ or $\ge 50\%$ above baseline, which in the presence of active hematuria/hypertension would require urgent evaluation for rapidly progressive glomerulonephritis [RPGN]).
- **Medication & Exposure Review:**
  - Review active medication list for agents that precipitate or exacerbate hematuria or renal injury:
    - **Anticoagulants / Antiplatelets** (warfarin, DOACs, aspirin, P2Y12 inhibitors): Note that antithrombotic therapy unmasks underlying pathology and **does not** obviate a standard hematuria workup.
    - **NSAIDs / Analgesics:** Can cause papillary necrosis, acute interstitial nephritis (hematuria, pyuria, AKI), and worsen blood pressure control.
    - **Newly Initiated Antihypertensives:** Note whether an ACE inhibitor (e.g., lisinopril), ARB (e.g., losartan), calcium channel blocker (e.g., amlodipine), or thiazide diuretic was initiated earlier this week. Expect up to a permissible $\le 20$–$30\%$ hemodynamic serum creatinine elevation after ACEi/ARB initiation; an increase $>30\%$ warrants prompt cessation and evaluation for bilateral renal artery stenosis or volume depletion.

---

## 2. Actions Status & Diagnostic Orders Required

*(Note: Due to the EHR frontend loading stall noted above, verify and enter the following diagnostic orders directly in the patient's chart once responsive)*:

1. **Follow-Up Urine Studies:**
   - **Repeat Urinalysis with Microscopic Examination** (clean-catch midstream morning specimen; instruct patient to avoid strenuous exercise for 48–72 hours prior to collection) in **2–4 weeks** (or sooner if high-grade hematuria/renal dysfunction is present) to confirm persistence vs. transient resolution.
   - **Spot Urine Albumin-to-Creatinine Ratio (UACR)** and **Spot Urine Protein-to-Creatinine Ratio (UPCR)** to precisely quantify albuminuria/proteinuria (essential both for hematuria localization and hypertension target-organ/cardiorenal risk stratification).
   - **Urine Culture** *only if* initial urinalysis demonstrated pyuria ($\ge 5$ WBC/HPF), positive leukocyte esterase/nitrites, or lower urinary tract symptoms (dysuria, frequency, urgency). *(Note: Do not order routine urine cytology for initial asymptomatic microhematuria evaluation per AUA guidelines unless persistent unexplained irritative voiding symptoms or CIS risk factors exist after initial urologic evaluation).*
2. **Follow-Up Blood / Renal Function Studies:**
   - **Basic Metabolic Panel (BMP) / Comprehensive Metabolic Panel (CMP)** with serum creatinine, BUN, potassium, bicarbonate, calcium, and calculated eGFR (repeat in 2–4 weeks, especially if ACEi/ARB or diuretic therapy was initiated for hypertension).
   - **Complete Blood Count (CBC) with differential** (if not obtained earlier this week) to assess hemoglobin/hematocrit and platelets.

---

## 3. Structured Management Plan & Conditional Pathways

### A. Immediate Clinical Review & Patient Outreach
1. **Focused Interval History & Risk Stratification:**
   - Contact the patient to review results and screen for:
     - **Red-flag symptoms:** Episode(s) of gross (visible) hematuria, flank pain/renal colic, dysuria/urgency, systemic symptoms (fevers, arthralgias, rash, hemoptysis, peripheral/periorbital edema), or frothy urine.
     - **Transient triggers:** Recent vigorous exercise, trauma, menses, or NSAID use.
     - **Urothelial malignancy risk factors (AUA Risk Stratification):** Age ($\ge 35$–$40$ vs. $\ge 60$ years), biological sex, smoking history (quantify pack-years: $<10$, $10$–$30$, or $>30$ pack-years), occupational exposures (aromatic amines, dyes, rubber, petrochemicals, solvents), history of pelvic irradiation, cyclophosphamide exposure, or family history of urothelial cancer/Lynch syndrome or hereditary renal disease (Alport syndrome, ADPKD).
     - **Home Blood Pressure Log:** Confirm adherence to home BP monitoring and newly prescribed lifestyle/pharmacologic antihypertensive regimen.

---

### B. Conditional Diagnostic & Referral Pathways

#### Pathway 1: Glomerular Features Present (Nephrology Pathway)
*Triggered if:* Initial or repeat UA/labs demonstrate **dysmorphic RBCs, RBC casts, significant proteinuria (UACR $\ge 300\text{ mg/g}$ or UPCR $\ge 500\text{ mg/g}$, or persistent UACR $30$–$299\text{ mg/g}$ alongside persistent hematuria), or declining eGFR / elevated serum creatinine**.
- **Secondary Serologic Glomerular Workup (Order Promptly):**
  - Complement levels (**C3, C4**), **ANA** (with anti-dsDNA if positive), **ANCA** panel (MPO/PR3) if rising Cr, **Hepatitis B surface antigen/core antibody**, **Hepatitis C antibody**, **ASLO/anti-DNase B** (if recent infection), serum free light chains / SPEP (if age $>50$ or unexplained anemia/hypercalcemia).
- **Imaging:**
  - Order **Renal and Bladder Ultrasound** to evaluate kidney size, cortical echogenicity, symmetry, cysts (e.g., ADPKD), and exclude obstruction.
- **Subspecialty Referral:**
  - **Refer to Nephrology:**
    - **Urgent/STAT referral (within days / ED evaluation if rapidly worsening):** If serum creatinine is acutely rising, RBC casts with acute kidney injury, or malignant hypertension (suspect RPGN / crescentic GN / thrombotic microangiopathy).
    - **Expedited outpatient referral (within 2–4 weeks):** If stable renal function with persistent glomerular hematuria + proteinuria (e.g., suspected IgA nephropathy) for consideration of renal biopsy and disease-modifying therapy.
- **Note on Dual Evaluation:** Per AUA guidelines, even when glomerular disease is suspected, patients with AUA intermediate- or high-risk factors for urothelial malignancy should *also* complete risk-appropriate urologic evaluation unless hematuria clearly resolves.

#### Pathway 2: Non-Glomerular Persistent Hematuria (Urologic Risk-Stratified Pathway)
*Triggered if:* Glomerular features (proteinuria, dysmorphic RBCs/casts, worsening eGFR) are absent, reversible causes (UTI, exercise, menses) are excluded, and microscopic hematuria ($\ge 3$ RBC/HPF) persists—or immediately if the patient stratifies as High-Risk.

Apply **AUA/SUFU Microhematuria Risk Stratification**:
1. **Low-Risk Patients** *(Women $<60\text{ yrs}$ or Men $<40\text{ yrs}$; never smoker or $<10$ pack-years; $3$–$10\text{ RBC/HPF}$ on single UA; no additional urothelial cancer risk factors)*:
   - Repeat UA with microscopy within **6 months** (or 2–4 weeks per initial confirmation plan).
   - **If repeat UA is negative ($<3$ RBC/HPF):** Transient benign microhematuria; no imaging or cystoscopy required; resume routine annual monitoring alongside hypertension follow-up.
   - **If repeat UA remains positive ($\ge 3$ RBC/HPF):** Reclassify as **Intermediate-Risk** and proceed with **Renal Ultrasound + Urology referral for cystoscopy**.
2. **Intermediate-Risk Patients** *(Women $\ge 60\text{ yrs}$ or Men $40$–$59\text{ yrs}$; $10$–$30$ pack-years smoking; $11$–$25\text{ RBC/HPF}$ on single UA; low-risk patient with persistent $\ge 3\text{ RBC/HPF}$ on repeat UA; or presence of additional urothelial malignancy risk factors)*:
   - Order **Renal and Bladder Ultrasound** for upper tract imaging.
   - Refer to **Urology for white-light cystoscopy** to evaluate the bladder and lower urinary tract.
3. **High-Risk Patients** *(Men or Women $\ge 60\text{ yrs}$ [per updated risk criteria / men $\ge 60$]; $>30$ pack-years smoking; $>25\text{ RBC/HPF}$ on single UA; or any history of gross hematuria)*:
   - Order **Multiphasic CT Urography (CTU)** (without and with IV contrast, including nephrographic and excretory phases) provided eGFR is adequate ($\ge 30$–$45\text{ mL/min/1.73m}^2$); if contrast CT is contraindicated due to renal insufficiency or severe contrast allergy, order **MR Urography** (or non-contrast CT / renal ultrasound + retrograde pyelography via Urology).
   - Refer to **Urology for cystoscopy**.

#### Pathway 3: Infection-Associated or Transient Hematuria
*Triggered if:* Concurrent pyuria/bacteriuria/positive urine culture or clear transient trigger (exercise/menses).
- If UTI is confirmed on culture, treat with targeted antimicrobial therapy and **repeat UA with microscopy 4–6 weeks post-treatment** to document complete resolution of microhematuria.
- **If hematuria resolves ($<3$ RBC/HPF):** No further urologic/nephrologic workup required.
- **If hematuria persists ($\ge 3$ RBC/HPF) after infection clearance or trigger avoidance:** Proceed to Pathway 1 or Pathway 2 based on sediment and proteinuria findings.

---

### C. Hypertension Management Optimization in the Setting of Hematuria
1. **Target Blood Pressure:** Aim for $<130/80\text{ mmHg}$ per ACC/AHA and KDIGO guidelines (provided well tolerated).
2. **Antihypertensive Selection:**
   - **If albuminuria/proteinuria (UACR $\ge 30\text{ mg/g}$) or glomerular disease is confirmed:** Prioritize or transition to an **ACE inhibitor (e.g., lisinopril) or ARB (e.g., losartan)** titrated to maximum tolerated dose for antiproteinuric and nephroprotective benefit.
   - **Monitoring:** Recheck BMP (serum creatinine and potassium) **2–4 weeks** after initiating or uptitrating ACEi/ARB therapy.
3. **Nephrotoxin Avoidance & Lifestyle:**
   - Counsel strict avoidance of **NSAIDs** and unregulated herbal supplements.
   - Reinforce dietary sodium restriction ($<2\text{ g/day}$ sodium), DASH diet, smoking cessation (critical for both cardiovascular risk and bladder cancer prevention), regular moderate aerobic activity, and home BP diary review at the **2–4 week outpatient follow-up visit**.