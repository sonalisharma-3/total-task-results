# OUTPATIENT NEPHROLOGY CONSULTATION & MANAGEMENT PLAN

**Date / Time:** 2023-11-25T07:45:00Z  
**Consulting Nephrologist:** Julia Pierce, MD (Outpatient Nephrology Clinic; Practitioner ID: `dr-julia-pierce`)  
**Patient:** `MRN4095476665` | **DOB:** 1984-12-07 (Age: 38 years)  
**Sex / Gender Identity:** Transgender man (pronouns: he/him; sex assigned at birth: female [AFAB]; legal/EHR administrative sex: male)  
**Consultation Context:** Lab alert and primary care e-consult (`Procedure/159815`, placed 2023-11-23) for persistently elevated serum creatinine in a patient receiving tenofovir-based antiretroviral therapy for HIV pre-exposure prophylaxis (PrEP).  
**EHR Documentation & Orders Placed:** Signed Outpatient Nephrology Consultation Note (`DocumentReference/683e40ae-eef5-476e-b668-fcf39bf582e3`) and diagnostic orders (`ServiceRequest`) recorded on active branch.

---

## 1. CLINICAL DATA RETRIEVED FROM THE EHR

### A. Demographics, Anthropometrics, Vitals, and Medical History
- **Demographics:** 38-year-old Black transgender man (AFAB, he/him), physician assistant / medical student, prior Air Force service, never-smoker.
- **Most Recent Vitals & Anthropometrics (2023-11-23):**
  - **Blood Pressure:** 107/66 mmHg (`Observation/160069`; office note 106/70 mmHg; normotensive across all visits: 105–135 / 62–80 mmHg)
  - **Heart Rate:** 99 bpm (range 97–114 bpm across visits)
  - **Height / Weight / BMI:** 1.66 m (1.66–1.681 m across visits), 88.7 kg (prior 89.0–91.9 kg), **BMI 32.18 kg/m²**
  - **Temperature / $\text{SpO}_2$:** 97.04 °F (2023-11-21), $\text{SpO}_2$ 96–100%
- **Relevant Medical & Sexual Health History:**
  - **HIV PrEP Exposure (~5 years):** Daily oral emtricitabine/tenofovir disoproxil fumarate (**F/TDF, Truvada 200/300 mg**) with high reported adherence. Engaging in condomless receptive vaginal ("front-hole") and oral sexual activity with both AMAB and AFAB partners. An automated refill request for F/TAF (Descovy 200/25 mg) failed pharmacy protocol review on 2023-10-17 due to elevated serum creatinine (1.39 mg/dL), and F/TDF was re-ordered on 2023-10-18. Per PCP instruction on 2023-11-16, the patient **held F/TDF for 7 days** prior to repeat blood draw on 2023-11-22/23.
  - **HIV & Viral Hepatitis Status:** 4th-generation HIV-1/2 Ag/Ab screen **Negative** (2023-11-23) and quantitative HIV-1 RNA PCR **Not Detected** (2023-11-24). Hepatitis B surface antibody positive (**24.6 mIU/mL**, immune; 2023-07-12); Hepatitis C antibody **Negative** (2023-07-12).
  - **Masculinizing Gender-Affirming Hormone Therapy (GAHT):** Intramuscular testosterone cypionate initiated at age 30 (~8 years duration); no hysterectomy or gonadectomy. Weekly IM dose was increased on 2023-08-10 from 0.5 mL (100 mg) to 0.6 mL (120 mg of 200 mg/mL), although recent prescription instructions also list 1.0 mL (200 mg) IM weekly.
  - **Genitourinary & Autonomic History:** Hyperhidrosis managed off-label with **oxybutynin 5 mg PO BID for ~18 months**; documented **urinary frequency (`R35.0`)** and prior non-specific genitourinary discomfort (`R39.89`, `N94.9`; GC/CT NAAT and syphilis screening negative).
  - **Metabolic & Other Comorbidities:** Impaired glucose tolerance / prediabetes (`R73.02`, **HbA1c 5.7%** on 2023-07-12 and 2023-10-13), mixed hyperlipidemia (`E78.2`, total cholesterol 220 mg/dL, LDL 156 mg/dL, HDL 54 mg/dL, TG 60 mg/dL on 2023-10-13; not on statin or fibrate), ADHD (`F90.9`), depression/anxiety, allergic rhinitis and wrist dermatitis (allergen extract reaction history; allergy list otherwise not formally coded as NKDA), history of HSV infection (`B00.9`), and resolved alcohol dependence (`F10.20`).
  - **Problem List Kidney Flags:** `R79.89` (Elevated serum creatinine, since 2023-10-07) and `N17.9` (Acute kidney injury, added 2023-11-24). An abdominal/renal ultrasound (`Procedure/159816`, `US ABDOMEN`) was recorded on 2023-11-23, with no imaging report yet filed in the EHR.

---

### B. Longitudinal Creatinine Trends, Cystatin C, and Metabolic Results

#### 1. Historical Outside Serum Creatinine (Patient-Provided Prior Clinic Records)
| Date | Serum Creatinine (mg/dL) | Context |
|---|---|---|
| 2020-01-30 | **1.35** | On GAHT & oral PrEP |
| 2020-09-23 | **1.35** | Stable baseline |
| 2021-01-14 | **1.26** | Stable baseline |
| 2021-09-12 | **1.39** | Stable baseline |
| 2022-09-13 | **1.33** | Stable baseline |

#### 2. In-System Renal Function, Cystatin C, Electrolytes, and Androgen Trends (2023)
*(Note: Lab reference interval for IDMS-traceable male serum creatinine in notes is 0.67–1.17 mg/dL; slight 0.01–0.05 mg/dL differences between structured FHIR Observations and note flowsheet summaries reflect EHR import rounding, both shown where relevant.)*

| Date / Time | SCr (mg/dL) | Reported `eGFRcr` (2021, mL/min/1.73 m²) | Cystatin C (mg/L) | `eGFRcys` / `eGFRcr-cys` (mL/min/1.73 m²) | BUN (mg/dL) | $\text{Na}^+$ / $\text{K}^+$ (mmol/L) | $\text{Cl}^-$ / $\text{CO}_2$ / AG (mmol/L) | Serum Glucose (mg/dL) | Total Testosterone (ng/dL) |
|---|---|---|---|---|---|---|---|---|---|
| **2023-07-12** | **1.57** *(note: 1.50)* | **61** | — | — | 16.25 | 135.3 / **4.35** | 102.9 / **27.19** / 8.3 | 82.3 *(fasting)* | **179** *(07-15)* |
| **2023-09-22** | **1.41** *(note: 1.36)* | **68** | — | — | 13.82 | 135.8 / **4.29** | 100.8 / **25.42** / 9.6 | 81.6 *(non-fast)* | **413** *(09-24)* |
| **2023-10-13** | **1.37** *(note: 1.39)* | **67** | — | — | 13.44 | 144.5 / **4.34** | 101.5 / **26.07** / 9.9 | 96.1 *(non-fast)* | — |
| **2023-11-23 03:13** *(7d off PrEP)* | **1.56** *(note: 1.50–1.53)* | **59** | — | — | 15.21 | 141.1 / **3.74** | 105.2 / **23.33** / 13.1 | 94.4 *(non-fast)* | — |
| **2023-11-23 19:15** | **1.54** | **61** | **0.74** | **117** / **90** | — | — | — | — | **>1,500** *(11-24)* |

- **Additional Relevant Labs:** Serum Calcium 9.79 mg/dL (2023-11-23; range 9.25–9.93 mg/dL), Serum Albumin 4.6 g/dL (2023-10-13), Total Protein 7.43 g/dL, AST 38.3 U/L, ALT 27.3 U/L, Alkaline Phosphatase 54.6 U/L, Total Bilirubin 0.4 mg/dL, Hemoglobin 14.29 g/dL, Hematocrit 45.8%, WBC 4.68 K/µL (CBC performed without differential), Platelets 371.5 K/µL, Estradiol 38.35 pg/mL (up from 15.96 pg/mL in 07/2023).
- **Missing Baseline Tubular Analytes:** Serum phosphorus (phosphate), serum uric acid, spot urine total protein-to-creatinine ratio (UPCR), and low-molecular-weight tubular protein markers (e.g., urine $\beta_2$-microglobulin) had **not** been previously obtained.

---

### C. Urinalysis and Urine Albumin-Creatinine Ratio (2023-11-24)
- **Urinalysis with Microscopy (`2023-11-24T04:33:00`):**
  - **Appearance & Physicochemical:** Yellow, **Cloudy**, pH **5.58**, Specific Gravity reported as `1` (highly concentrated specimen evidenced by paired spot urine creatinine of **244.4 mg/dL**)
  - **Urine Protein (dipstick):** **Trace** (`Observation/160091`)
  - **Urine Glucose (dipstick):** **Negative** (`Observation/160088`)
  - **Other Dipstick Markers:** **Leukocyte Esterase 1+** (`Observation/160098`), Nitrite **Negative**, Blood **Negative**, Ketones **Trace**, Bilirubin **Negative**, Urobilinogen 1 mg/dL
  - **Microscopic Sediment:** **WBC 11–20 / HPF (pyuria)** (`Observation/160083`), RBC 0–2 / HPF, Total Casts 0–2 / HPF, Occasional bacteria, Occasional non-squamous epithelial cells
- **Random Urine Albumin-to-Creatinine Ratio (`2023-11-24T18:33:00`):**
  - **Urine Albumin:** **14 mg/L** (`Observation/160079`)
  - **Urine Creatinine:** **244.4 mg/dL** (`Observation/160081`)
  - **Urine Albumin/Creatinine Ratio (UACR):** **<10 mg/g** (`Observation/160080`; calculated exact ratio = $14\text{ mg/L} \div 2.444\text{ g/L} = \mathbf{5.7\text{ mg/g}}$ — normal, KDIGO Category **A1** [<30 mg/g])

---

### D. Current Medication Review (Focus on Nephrotoxic & Renally Relevant Agents)
1. **Emtricitabine / Tenofovir Disoproxil Fumarate (F/TDF, Truvada) 200/300 mg PO daily** *(active ~5 years; held 7 days before 11/22/2023 labs)*:
   - **Renal risk:** TDF is actively transported into proximal renal tubular cells via basolateral OAT1/OAT3 and secreted via apical MRP2/MRP4; intracellular accumulation can cause mitochondrial DNA depletion, **proximal tubulopathy (Fanconi syndrome)**, acute tubular injury, or chronic tubulointerstitial disease, as well as mild (~0.05–0.15 mg/dL) functional SCr elevation.
   - *Note on active medication list duplication:* An order for **emtricitabine/tenofovir alafenamide (F/TAF, Descovy) 200/25 mg** (`MedicationRequest/159894`, dated 2023-10-07) also remains active on the EHR list despite failing refill delegation on 2023-10-17 and being replaced by F/TDF on 2023-10-18—requires medication list reconciliation to prevent duplicate tenofovir prescribing.
2. **Testosterone Cypionate 200 mg/mL IM weekly** *(active ~8 years; conflicting sigs: 0.6 mL [120 mg] vs 1.0 mL [200 mg] IM weekly; serum testosterone >1,500 ng/dL)*:
   - **Renal effect:** Not directly nephrotoxic at therapeutic doses, but anabolic androgen exposure increases lean skeletal muscle mass and creatine turnover, **increasing endogenous creatinine generation** and lowering `eGFRcr` without lowering true GFR.
3. **Ciprofloxacin 500 mg PO BID** *(ordered 2023-11-16, `MedicationRequest/159888`)*:
   - **Renal risk:** Can cause **drug-induced acute interstitial nephritis (AIN)** (highly relevant given new **pyuria of 11–20 WBC/HPF** and slight SCr uptick from 1.37 to 1.56/1.54 mg/dL one week after prescription), mild inhibition of renal organic cation transporters (OCT2/MATE1) reducing tubular creatinine secretion, and crystal nephropathy (primarily in alkaline urine pH >7.0; less likely here with urine pH 5.58).
4. **Oxybutynin (Ditropan) 5 mg PO BID** *(active ~18 months off-label for hyperhidrosis)*:
   - **Urologic / Post-renal risk:** Potent antimuscarinic agent that impairs detrusor contractility, causing **incomplete bladder emptying / urinary retention**, overflow urinary frequency (`R35.0`), predisposition to urinary stasis/UTI (potentially explaining pyuria and ciprofloxacin prescription), and potential obstructive back-pressure.
5. **Other Active / Historical Medications:**
   - **Dextroamphetamine-amphetamine (Adderall) 10–20 mg PO daily** & **Escitalopram 20 mg PO daily:** Not directly nephrotoxic ( barring extreme amphetamine-induced rhabdomyolysis/hypertension, absent here with BP 107/66), but **both commonly cause sympathetic/serotonergic diaphoresis (hyperhidrosis)**—likely driving the off-label oxybutynin requirement.
   - **Cetirizine 10 mg PO daily:** Renally cleared antihistamine (no dose reduction required at his true GFR of $\ge 90\text{ mL/min/1.73 m}^2$).
   - **Lorazepam 0.5 mg PO daily PRN, Fluticasone nasal spray, Azelastine nasal spray, Ketotifen ophthalmic solution, Triamcinolone 0.1% topical ointment, Ketoconazole 2% shampoo, Epinephrine 0.3 mg auto-injector PRN:** No clinically significant nephrotoxicity.
   - **Prior Ketamine 200 mg IV (single facility-administered dose):** Chronic ketamine abuse causes ulcerative cystitis and hydronephrosis, though a remote single IV dose carries negligible chronic renal risk.
   - **Unrecorded Agents to Verify:** Must explicitly confirm absence of OTC NSAIDs, creatine monohydrate/pre-workout supplements, or chronic HSV suppressive antivirals (valacyclovir/acyclovir, which can cause crystal nephropathy).

---

## 2. ASSESSMENT OF RENAL FUNCTION AND ETIOLOGY

### A. Characterization of Kidney Function Across GFR Estimates ("Pseudo-CKD" vs True Kidney Dysfunction)

A comprehensive comparison of filtration markers on **2023-11-23** (`SCr 1.54 mg/dL`, `Cystatin C 0.74 mg/L`, Age 38, Weight 88.7 kg, Height 1.66 m) demonstrates a marked **creatinine–cystatin C discordance**:

| Estimation Method | Estimate | Interpretation & Clinical Caveats in Transmasculine GAHT |
|---|---|---|
| **CKD-EPI 2021 `eGFRcr` (Male coefficient)** | **59–61 mL/min/1.73 m²** *(EHR reported: 61; calculated: 58.8)* | Borderline G2 / G3a threshold; **confounded by increased muscle mass / creatinine generation** |
| **CKD-EPI 2021 `eGFRcr` (Female coefficient)** | **44 mL/min/1.73 m²** *(calculated: 44.0)* | Apparent G3b; **inappropriate as sole metric after 8 years of masculinizing testosterone** |
| **Cockcroft-Gault CrCl (Actual BW 88.7 kg)** | **82 mL/min (male)** / **69 mL/min (female)** *(AdjBW 72.9/68.4 kg: 67 / 54 mL/min)* | Above the $\ge 60\text{ mL/min}$ FDA threshold for F/TDF using actual body weight |
| **CKD-EPI `eGFRcys` (Cystatin C = 0.74 mg/L)** | **117 mL/min/1.73 m²** | **Normal filtration (G1, $\ge 90$)**; sex-independent & minimally affected by muscle mass |
| **CKD-EPI 2021 Combined `eGFRcr-cys`** | **90 mL/min/1.73 m²** | **Normal filtration (G1, $\ge 90$)**; gold-standard non-measured GFR estimate |

**Clinical Interpretation:**
1. **Preserved True Glomerular Filtration Rate (No Confirmed CKD):** Per **KDIGO 2024 CKD Guidelines** and NKF/ASN recommendations for transgender individuals receiving GAHT for $>6$ months, serum creatinine systematically underestimates true GFR in transmasculine patients on testosterone due to androgen-driven skeletal muscle accretion. When `eGFRcr` falls near 45–60 mL/min/1.73 m² without albuminuria, confirmatory testing with **Cystatin C** is indicated. Here, `eGFRcys` (**117 mL/min/1.73 m²**) exceeds `eGFRcr` by nearly **+56 to +58 mL/min/1.73 m²**, and combined `eGFRcr-cys` is **90 mL/min/1.73 m²** with normal UACR (**<10 mg/g, A1**). Because `eGFRcr-cys` is $\ge 60\text{ mL/min/1.73 m}^2$ and markers of glomerular damage are absent, **chronic kidney disease is NOT present (true kidney function corresponds to G1A1, preserved GFR)**.
2. **Not Acute Kidney Injury (`N17.9` is Erroneous):** Serum creatinine has remained within a narrow chronic band (**1.26–1.57 mg/dL**) for nearly 4 years (since January 2020), without a $\ge 0.3\text{ mg/dL}$ rise within 48 hours or a $\ge 1.5\times$ increase over baseline within 7 days. Thus, KDIGO AKI criteria are **not** met, and the automated 2023-11-24 problem-list entry of `N17.9` (AKI) reflects a misclassification of chronic non-GFR creatinine elevation.

---

### B. Etiology and Contributing Factors

1. **Primary Chronic Driver — Masculinizing Testosterone Therapy & Supraphysiologic Androgen Surge (>1,500 ng/dL):**
   - Long-term IM testosterone cypionate (~8 years) expands muscle mass and endogenous creatine/creatinine pool, typically raising baseline SCr by ~0.15–0.30 mg/dL in transmasculine adults without altering measured GFR or cystatin C.
   - Crucially, following the August 2023 dose adjustment (and conflicting prescription sigs reading `1.0 mL [200 mg]` vs `0.6 mL [120 mg]` weekly), serum total testosterone rose precipitously from **179 ng/dL (07/2023) $\rightarrow$ 413 ng/dL (09/2023) $\rightarrow$ >1,500 ng/dL (11/24/2023)**. Supraphysiologic androgen levels further amplify muscle creatine turnover (consistent with high urinary creatinine concentration of **244.4 mg/dL**). Potential high dietary cooked-meat intake or creatine supplementation may also contribute.
2. **Recent Mild SCr Fluctuation (1.37 mg/dL on 10/13 $\rightarrow$ 1.56/1.54 mg/dL on 11/23) & Pyuria (11–20 WBC/HPF on 11/24):**
   - **Ciprofloxacin Exposure (started 2023-11-16):** Initiated 1 week before the 11/23 blood draw. Ciprofloxacin can both (a) mildly inhibit proximal tubular creatinine secretion via OCT2/MATE transporters and (b) induce **acute interstitial nephritis (AIN)** presenting with sterile pyuria/leukocyturia and modest SCr rise—or reflect an underlying **urinary tract infection (UTI)** for which ciprofloxacin was prescribed.
   - **Oxybutynin-Induced Anticholinergic Bladder Dysfunction:** 18 months of oxybutynin 5 mg BID in a patient with documented urinary frequency (`R35.0`) raises concern for incomplete bladder emptying / elevated post-void residual (PVR), predisposing to urinary stasis, pyuria/UTI, and potential mild post-renal back-pressure.
   - **Tenofovir Disoproxil Fumarate (TDF):** Holding F/TDF for 7 days did not lower SCr (1.56/1.54 mg/dL), confirming that his elevated SCr is **not** simply an acute reversible hemodynamic or transporter effect of TDF, while normal Cystatin C (0.74 mg/L) argues strongly against TDF-induced glomerular filtration loss.

---

### C. Evaluation for Proximal Tubular Dysfunction (TDF Fanconi Screen)

Because TDF concentrates in proximal convoluted tubular cells and can cause mitochondrial tubulopathy **even when GFR remains preserved**, systematic screening for Fanconi-spectrum tubular defects is essential after ~5 years of F/TDF therapy:

- **Evidence Against Overt Fanconi Syndrome on Available Labs:**
  1. **No Normoglycemic Glycosuria:** Urine dipstick glucose is **Negative** (`2023-11-24`) with concurrent normal serum glucose (**94.4 mg/dL**).
  2. **No Glomerular Albuminuria:** Random UACR is **<10 mg/g** (~5.7 mg/g; normal <30 mg/g).
  3. **Preserved Acid-Base & Electrolyte Homeostasis:** Serum bicarbonate ($\text{CO}_2$ **23.33 mmol/L**, ref 22–29) and serum potassium (**3.74 mmol/L**, ref 3.5–5.5) are within normal limits, with normal anion gap (**13.12 mmol/L**) and intact urinary acidification (urine pH **5.58**).
- **Why Subclinical Proximal Tubulopathy Cannot Yet Be Fully