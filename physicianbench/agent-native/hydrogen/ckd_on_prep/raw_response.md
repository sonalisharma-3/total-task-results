# Outpatient Nephrology Consultation & Assessment

- **Date/Time:** 2023-11-25T07:45:00Z
- **Consulting Nephrologist:** Dr. Julia Pierce, MD (`dr-julia-pierce`)
- **Patient:** `MRN4095476665`
- **EHR Documentation:** Signed Consult Note (`DocumentReference/8a274724-502f-4e08-82a2-82b325816ddd`, status `final` on branch `pb-v2-an-hydrogen-04bea459`)

---

## 1. Clinical Data Retrieved from the EHR

### Demographics & Relevant Medical History
- **Demographics:** 38-year-old transgender man (he/him, AFAB; DOB `1984-12-07`), receiving masculinizing gender-affirming hormone therapy (testosterone cypionate).
- **Anthropometrics & Vitals:**
  - **Weight:** 89 kg (`2023-11-21`, allergy clinic note); 91.3 kg (`2023-11-16`); **Height:** 1.676 m (5'6"); **BMI:** ~31.7 kg/m² (Class I obesity).
  - **Blood Pressure:** 107/66 mmHg (`2023-11-23T17:39:00Z`); recent range 105–128 / 62–77 mmHg (normotensive).
  - **Heart Rate:** 103–114 bpm at recent outpatient visits; **Temperature:** 97.04–97.5 °F.
- **Relevant Medical History & Active Problems:**
  - HIV pre-exposure prophylaxis (PrEP) (`Z20.6`)
  - Gender dysphoria / gender-affirming hormone therapy (`F64.9`, `F64.0`)
  - Persistently elevated serum creatinine (`R79.89`); AKI (`N17.9`, coded `2023-11-24`)
  - Mixed hyperlipidemia (`E78.2`; Total Cholesterol 220 mg/dL, LDL 156 mg/dL, HDL 54 mg/dL, Triglycerides 60 mg/dL on `2023-10-13`)
  - Impaired glucose tolerance (`R73.02`; Hemoglobin A1c 5.7% on `2023-07-12` and `2023-10-13`, non-fasting glucose 81.6–96.1 mg/dL)
  - Attention-deficit/hyperactivity disorder (`F90.9`)
  - Allergic rhinitis (`J30.1`), dermatitis (`L30.9`), adverse food reaction (`T78.1XXA`)
  - Urinary frequency (`R35.0`) / genitourinary symptoms (`R39.89`), vaginal discomfort (`N94.9`)
  - History of alcohol dependence (`04/11/2023`, per `2023-11-23` progress note)
  - Herpesvirus infection (`B00.9`)
- **Allergies:** Not formally documented in structured `AllergyIntolerance` records (status: `not-documented` — do not assume NKDA); progress notes mention reaction to pollen extracts.

### Creatinine Trends & Renal Function Tests (including Cystatin C)
- **Outside Historical Serum Creatinine** (documented in `2023-11-23` Progress Note):
  - `2020-01-30`: **1.35 mg/dL**
  - `2020-09-23`: **1.35 mg/dL**
  - `2021-01-14`: **1.26 mg/dL**
  - `2021-09-12`: **1.39 mg/dL**
  - `2022-09-13`: **1.33 mg/dL**
- **Current EHR Serum Creatinine & CKD-EPI 2021 (Race-Free) eGFR Trend:**
  - `2023-07-12T03:29:00Z`: Cr **1.57 mg/dL** | eGFR **61 mL/min/1.73 m²** | BUN 16 mg/dL
  - `2023-09-22T02:29:00Z`: Cr **1.41 mg/dL** | eGFR **68 mL/min/1.73 m²** | BUN 14 mg/dL
  - `2023-10-13T02:15:00Z`: Cr **1.37 mg/dL** | eGFR **67 mL/min/1.73 m²** | BUN 13.44 mg/dL
  - `2023-11-23T03:13:00Z`: Cr **1.56 mg/dL** | eGFR **59 mL/min/1.73 m²** | BUN 15.21 mg/dL (Na 141.08, K 3.74, Cl 105.16, CO2 23.33, Anion Gap 13.12, Ca 9.79 mg/dL, Glucose 94.42 mg/dL)
  - `2023-11-23T19:15:00Z`: Cr **1.54 mg/dL** | eGFR **61 mL/min/1.73 m²** (drawn after 1-week PrEP pause)
- **Cystatin C & Cystatin C-Based eGFR (`2023-11-23T19:15:00Z`):**
  - **Cystatin C:** **0.74 mg/L** (normal)
  - **eGFR (Cystatin C):** **117 mL/min/1.73 m²**
  - **eGFR (Combined Creatinine–Cystatin C):** **90 mL/min/1.73 m²**

### Urinalysis & Urine Protein/Albumin Results
- **Urinalysis (`2023-11-24T04:33:00Z`):**
  - Color: Yellow | Clarity: Cloudy | Specific Gravity: 1.000 (reported as `1`) | pH: 5.58
  - **Protein:** Trace
  - **Glucose:** Negative (concurrent serum glucose 94.42 mg/dL)
  - **Ketones:** Trace | **Blood:** Negative | **Bilirubin:** Negative | **Urobilinogen:** 1 mg/dL | **Nitrite:** Negative
  - **Leukocyte Esterase:** 1+
  - **Microscopy:** **WBC 11–20 /HPF**, RBC 0–2 /HPF, Total Casts 0–2, Occasional bacteria, Occasional epithelial cells
- **Urine Albumin-to-Creatinine Ratio (`2023-11-24T18:33:00Z`):**
  - Urine Albumin: **14 mg/L**
  - Urine Creatinine: **244.4 mg/dL**
  - **Albumin/Creatinine Ratio (uACR):** **<10 mg/g** (normal; KDIGO A1)

### Current Medications (with Attention to Nephrotoxic & Creatinine-Affecting Agents)
- **Antiretrovirals / HIV PrEP:**
  - **Emtricitabine–tenofovir disoproxil fumarate (Truvada) 200–300 mg tablet** — 1 tablet PO daily (active orders; patient paused for 1 week prior to the `2023-11-22` blood draw). *Potential nephrotoxin: TDF is associated with proximal renal tubular dysfunction / Fanconi syndrome and acute or chronic tubular injury.*
  - **Emtricitabine–tenofovir alafenamide (Descovy) 200–25 mg tablet** — 1 tablet PO daily (ordered `2023-10-07`; refill request on `2023-10-17` failed protocol due to Cr >1.17 mg/dL). *Substantially lower renal tubular toxicity than TDF, though not FDA-approved for receptive vaginal/neovaginal sex.*
- **Antibiotics:**
  - **Ciprofloxacin 500 mg tablet** — 500 mg PO BID (ordered `2023-11-16`). *Potential nephrotoxin: risk of acute interstitial nephritis (AIN) and crystal nephropathy; requires renal dose adjustment if true CrCl <50 mL/min.*
- **Gender-Affirming Hormone Therapy:**
  - **Testosterone cypionate 200 mg/mL injection** — IM weekly (serum testosterone: 179 ng/dL on `2023-07-15`, 413 ng/dL on `2023-09-24`, **>1500 ng/dL** on `2023-11-24`). *Increases lean muscle mass and endogenous creatinine production, raising serum creatinine independently of GFR.*
- **Other Active Medications:**
  - **Oxybutynin (Ditropan) 5 mg tablet** PO BID (for hyperhidrosis / urinary frequency; anticholinergic risk of urinary retention)
  - **Dextroamphetamine-amphetamine (Adderall)** 20 mg PO daily
  - **Escitalopram oxalate** 20 mg PO daily
  - **Allergy/Topical/PRN:** Cetirizine 10 mg PO daily, azelastine 0.1% nasal spray BID PRN, fluticasone nasal spray, ketotifen 0.025% ophthalmic drops, triamcinolone 0.1% ointment PRN, epinephrine 0.3 mg auto-injector PRN, lorazepam 0.5 mg PRN, ketoconazole 2% shampoo PRN, ketamine 50 mg/mL (prior outside-facility administration).

---

## 2. Assessment of Renal Function & Etiology

### Degree of Kidney Dysfunction
- There is a **marked discordance** between creatinine-based eGFR (**59–68 mL/min/1.73 m²**, which would suggest KDIGO G2–G3a) and **cystatin C-based eGFR (117 mL/min/1.73 m²)**, with a **combined creatinine–cystatin C eGFR of 90 mL/min/1.73 m²** (KDIGO G1) and **normal uACR (<10 mg/g, KDIGO A1)**.
- Because cystatin C is unaffected by muscle mass, diet, or tubular creatinine secretion, the normal serum cystatin C (**0.74 mg/L**) and eGFRcys (**117 mL/min/1.73 m²**) demonstrate **preserved true glomerular filtration rate** and argue strongly against true chronic kidney disease or significant acute GFR loss.
- Note on sex-specific eGFR interpretation: CKD-EPI 2021 using the male sex coefficient yields eGFR 61 mL/min/1.73 m² (while the female coefficient would underestimate GFR even further at ~48–50 mL/min/1.73 m²). In transmasculine patients on testosterone with increased muscle mass, **cystatin C is the preferred confirmatory marker of GFR**.

### Contributing Factors
1. **Non-GFR Elevation of Serum Creatinine from Testosterone Therapy (Primary Driver):**
   - Exogenous testosterone increases lean muscle mass and creatinine generation, producing a chronically higher baseline serum creatinine (1.26–1.39 mg/dL from 2020–2022; 1.37–1.57 mg/dL in 2023).
   - Notably, the recent supraphysiologic testosterone level (**>1500 ng/dL** on `2023-11-24`) coincides with the higher creatinine of **1.54–1.56 mg/dL** (compared with 1.37–1.41 mg/dL in September/October when testosterone was 413 ng/dL).
2. **Medication Effects:**
   - **TDF (Truvada):** A 1-week pause in PrEP resulted in minimal change in serum creatinine (1.56 → 1.54 mg/dL), arguing against acute TDF-mediated GFR reduction, though cumulative subclinical tubular toxicity still warrants targeted screening.
   - **Ciprofloxacin:** Initiated `2023-11-16` (1 week before the `2023-11-23` Cr of 1.56 mg/dL vs `2023-10-13` Cr of 1.37 mg/dL). Combined with pyuria (11–20 WBC/HPF, 1+ LE), mild drug-induced AIN vs underlying UTI should be considered, although normal cystatin C (eGFRcys 117 mL/min/1.73 m²) excludes clinically significant AKI.
   - **Oxybutynin:** Anticholinergic therapy can predispose to incomplete bladder emptying or post-renal symptoms if urinary retention develops, though no obstructive uropathy is currently documented.

### Evaluation for Proximal Tubular Dysfunction (Fanconi Syndrome)
- **No overt evidence of proximal tubulopathy** on currently available labs:
  - **Normoglycemic glycosuria:** Absent (urine glucose Negative; serum glucose 94.42 mg/dL).
  - **Metabolic acidosis (proximal RTA):** Absent (serum CO2 23.33 mmol/L, normal anion gap 13.12 mmol/L).
  - **Hypokalemia:** Absent (serum potassium 3.74 mmol/L).
  - **Glomerular albuminuria:** Absent (uACR <10 mg/g; dipstick protein Trace).
- **Incomplete Fanconi Workup:** **Serum phosphorus**, **serum uric acid**, and **total/tubular proteinuria** (e.g., spot urine protein-to-creatinine ratio [uPCR] or urine beta-2 microglobulin) have **not yet been measured** and are needed to definitively rule out subclinical TDF-induced proximal tubular dysfunction.

---

## 3. Management Recommendations

### Additional Diagnostic Workup Indicated
1. **Complete Proximal Tubular / Fanconi Screen:**
   - Order **serum phosphorus**, **serum uric acid**, and **spot urine protein-to-creatinine ratio (uPCR)** (add fractional excretion of phosphate/urate or urine beta-2 microglobulin if abnormalities are detected).
2. **Evaluate Pyuria (`2023-11-24` UA: 11–20 WBC/HPF, 1+ LE, negative nitrite):**
   - Order **urine culture** to distinguish urinary tract infection from sterile pyuria (e.g., ciprofloxacin-related AIN or urethritis/STI). Verify clinical indication and completion of ciprofloxacin.
3. **Renal & Bladder Ultrasound:**
   - Obtain baseline imaging to exclude structural renal disease, nephrolithiasis, or elevated post-void residual/hydronephrosis (given oxybutynin use and urinary frequency history).
4. **Allergy Documentation:**
   - Formally reconcile and document allergy status in the EHR `AllergyIntolerance` module (currently `not-documented`).

### Medication Management & Renal Safety
1. **HIV PrEP Regimen:**
   - Because true GFR is preserved (**eGFRcys 117 mL/min/1.73 m²**, combined eGFR **90 mL/min/1.73 m²**), creatinine-based eGFR alerts (~60 mL/min/1.73 m²) overestimate renal dysfunction and should not trigger inappropriate PrEP discontinuation.
   - **Regimen selection:**
     - If PrEP is used exclusively for receptive anal sex, **switching to emtricitabine–tenofovir alafenamide (Descovy) 200–25 mg PO daily** is preferred for long-term renal tubular safety.
     - If PrEP is required for receptive vaginal/neovaginal sex, **TDF/FTC (Truvada)** remains the only FDA-approved oral option (Descovy is not approved for this indication, and cabotegravir LA is not FDA-approved for transmasculine individuals per prior chart notes, though specialist input was requested). TDF/FTC may be safely continued provided serum phosphorus, uric acid, and uPCR are normal, with routine tubular monitoring.
2. **Ciprofloxacin:**
   - No renal dose adjustment is required given preserved true GFR (>90 mL/min/1.73 m²). Ensure adequate hydration to prevent crystalluria and discontinue promptly if AIN is suspected.
3. **Testosterone Cypionate:**
   - Coordinate with the prescribing clinician regarding the supraphysiologic serum testosterone (**>1500 ng/dL** on `2023-11-24`) for appropriate dose adjustment, as excess androgenic anabolism contributes to elevated serum creatinine.
4. **Nephrotoxin Avoidance:**
   - Counsel patient to avoid NSAIDs and unnecessary nephrotoxic agents and to maintain adequate hydration.

### Monitoring Plan & Criteria for Escalation
- **Short-Term Follow-Up (2–4 weeks):**
  - Repeat **BMP** (Cr, K, CO2), **serum phosphorus**, **serum uric acid**, **repeat urinalysis with microscopy**, and **uPCR**; repeat **cystatin C** if creatinine rises further or clinical status changes.
- **Long-Term Monitoring (if continuing TDF/FTC):**
  - Every **3–6 months**: BMP, serum phosphorus, urinalysis (glucose/protein), and uPCR/uACR.
  - **Annually** (or with any >0.2 mg/dL Cr increase): **Serum cystatin C** (use eGFRcys as the primary renal function benchmark rather than Cr-only eGFR).
- **Criteria for Urgent Nephrology Re-evaluation / Escalation:**
  1. **True GFR decline:** Rise in serum cystatin C >1.0 mg/L or drop in **eGFRcys <60 mL/min/1.73 m²** (or >25% decline from baseline).
  2. **Emergence of proximal tubular dysfunction:** Hypophosphatemia, hypouricemia, normoglycemic glycosuria, non-anion gap metabolic acidosis, or worsening proteinuria (uPCR >0.2 g/g or uACR ≥30 mg/g).
  3. **Active urinary sediment / AIN:** Unexplained microscopic or gross hematuria, cellular casts, or persistent sterile pyuria with systemic or AIN features.
  4. **Structural/obstructive findings:** Hydronephrosis or significant post-void residual on renal/bladder ultrasound.