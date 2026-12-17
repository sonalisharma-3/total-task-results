# OUTPATIENT NEPHROLOGY E-CONSULTATION & CLINICAL ASSESSMENT

**Date/Time of Evaluation:** 2023-11-25 07:45 UTC  
**Consulting Nephrologist:** Dr. Julia Pierce (`Practitioner/dr-julia-pierce`)  
**Patient:** MRN4095476665  
**Demographics:** 38-year-old transgender man (he/him; assigned female at birth [AFAB]; DOB: 1984-12-07)  
**Reason for Consultation:** Persistently elevated serum creatinine (1.26–1.57 mg/dL over >3.5 years) in a patient receiving tenofovir disoproxil fumarate–based antiretroviral therapy for HIV pre-exposure prophylaxis (PrEP)  
**EHR Documentation:** Filed and signed as `DocumentReference/809b0ca5-f917-4907-b1d5-6650255445ab` (`docStatus: final`, branch `pb-v2-an-neon-650b68dc`).

---

## 1. CLINICAL DATA SUMMARY FROM EHR

### A. Demographics, Vitals & Relevant Medical History
- **Gender-Affirming Hormone Therapy (GAHT):** Initiated masculinizing testosterone therapy at age ~30 (~8 years duration). Active intramuscular **testosterone cypionate (200 mg/mL)** weekly (clinic notes document dose adjustment from 0.5 mL [100 mg] to 0.6 mL [120 mg] IM weekly in 08/2023; however, active medication list/refill instructions also list 1.0 mL [200 mg] IM weekly). **Total testosterone on 2023-11-24 was >1500 ng/dL** (markedly supraphysiologic; prior levels: 179 ng/dL on 2023-07-15, 413 ng/dL on 2023-09-24). Estradiol: 38.35 pg/mL (2023-11-23).
- **HIV Pre-Exposure Prophylaxis (PrEP):** On daily oral **emtricitabine-tenofovir disoproxil fumarate (F/TDF, Truvada) 200/300 mg** for ~5 years with reported 100% adherence prior to a 1-week trial pause (11/15/2023–11/22/2023) before repeat labs. Note: an order for **emtricitabine-tenofovir alafenamide (F/TAF, Descovy) 200/25 mg** was entered on 2023-10-07, followed by re-ordering of F/TDF on 2023-10-18. Sexual history includes **condomless receptive vaginal sex** (with AMAB and AFAB partners), which is critical for PrEP regimen selection. HIV 4th-generation Ag/Ab negative (2023-11-23) and HIV-1 RNA PCR Not Detected (2023-11-24).
- **Other Relevant Past Medical History:**
  - Impaired glucose tolerance / prediabetes (HbA1c 5.7% on 2023-07-12 and 2023-10-13; non-fasting glucose 81–96 mg/dL)
  - Mixed hyperlipidemia (2023-10-13: Total cholesterol 220 mg/dL, LDL 156 mg/dL, HDL 54 mg/dL, TG 60 mg/dL)
  - Hyperhidrosis (excessive sweating) managed with **oxybutynin 5 mg PO BID** for ~18 months
  - History of urinary frequency (09/2023), vaginal discomfort/urogenital discharge (07/2023), herpesvirus infection
  - Attention-deficit/hyperactivity disorder (ADHD), alcohol dependence (04/2023; documented as resolved 10/2023), allergic rhinitis (prior SCIT), dermatitis
  - Hepatitis B status: HBsAb positive (24.6, 2023-07-12, consistent with immunity); HBsAg ordered 2023-08-31 (result not returned in lab list—verify negative)
  - Problem list note: `N17.9` (AKI) was added on 2023-11-24 despite chronic stable creatinine elevation.
- **Vitals & Anthropometrics:**
  - Blood pressure: **107/66 mmHg** (2023-11-23; recent range 106–135 / 66–80 mmHg — normotensive)
  - Heart rate: **99–114 bpm** (mild sinus tachycardia on recent clinic visits, likely related to stimulant therapy and/or mild volume depletion)
  - Height: **1.66–1.68 m** (5'5"–5'6"); Weight: **88.7–91.9 kg** (195.5–202.6 lb); **BMI: 32.2–32.5 kg/m²**
- **Allergies:** Pollen extracts ("other" reaction documented in narrative progress notes; **no structured `AllergyIntolerance` record** exists in the EHR—requires structured reconciliation, do not assume NKDA).

### B. Renal Function Trends & Laboratory Data

#### 1. Historical Outside Serum Creatinine (per 2023-11-23 Progress Note)
| Date | Serum Creatinine (mg/dL) |
|---|---|
| 2020-01-30 | 1.35 |
| 2020-09-23 | 1.35 |
| 2021-01-14 | 1.26 |
| 2021-09-12 | 1.39 |
| 2022-09-13 | 1.33 |

#### 2. Current Facility Renal & Metabolic Panel Trends (2023)
| Date (UTC) | SCr (mg/dL) | Lab eGFRcr (2021 CKD-EPI, male) | BUN (mg/dL) | Na (mmol/L) | K (mmol/L) | Cl (mmol/L) | CO2 (mmol/L) | Anion Gap | Ca (mg/dL) | Glucose (mg/dL) |
|---|---|---|---|---|---|---|---|---|---|---|
| 2023-07-12 | **1.57** | 61 mL/min/1.73 m² | — | 135.27 | 4.35 | 102.86 | 27.19 | 8.30 | 9.25 | 79* |
| 2023-09-22 | **1.41** | 68 mL/min/1.73 m² | 13.82 | 135.76 | 4.29 | 100.83 | 25.42 | 9.55 | 9.54 | 81.63 |
| 2023-10-13 | **1.37** | 67 mL/min/1.73 m² | 13.44 | 144.53 | 4.34 | 101.53 | 26.07 | 9.88 | 9.93 | 96.13 |
| 2023-11-23 03:13† | **1.56** | 59 mL/min/1.73 m² | 15.21 | 141.08 | 3.74 | 105.16 | 23.33 | 13.12 | 9.79 | 94.42 |
| 2023-11-23 19:15 | **1.54** | 61 mL/min/1.73 m² | — | — | — | — | — | — | — | — |

*\*Fasting glucose per note; subsequent draws non-fasting. †Drawn 2023-11-22 after 1-week pause of F/TDF PrEP.*

#### 3. Confirmatory Cystatin C & Multi-Marker GFR Assessment (2023-11-23 19:15 UTC)
- **Serum Cystatin C:** **0.74 mg/L** (normal)
- **eGFR (Cystatin C, CKD-EPI):** **117 mL/min/1.73 m²** (normal, G1)
- **eGFR (Combined Creatinine–Cystatin C, CKD-EPI 2021):** **90 mL/min/1.73 m²** (normal, G1)
- **eGFR (Creatinine only, CKD-EPI 2021):** **61 mL/min/1.73 m²** (lab-reported using male sex; calculated 59 mL/min/1.73 m² with male sex coefficient vs. 44 mL/min/1.73 m² if female sex coefficient were applied)
- **Key Observation:** Marked **eGFRcr–eGFRcys discordance** (+56 mL/min/1.73 m² higher by cystatin C than by creatinine alone) with low BUN-to-creatinine ratio (~9.7:1).

#### 4. Urinalysis & Urine Chemistry (2023-11-24)
- **Urine Albumin-to-Creatinine Ratio (UACR, 18:33 UTC):** **<10 mg/g** (normal, KDIGO A1)
  - Urine Albumin: 14 mg/L; **Urine Creatinine: 244.4 mg/dL** (high/concentrated urine creatinine, consistent with elevated endogenous creatinine generation/excretion)
- **Urinalysis with Microscopy (04:33 UTC):**
  - Appearance: Yellow, cloudy | Specific gravity: 1.000 (reported as `1`) | **pH: 5.58** (appropriately acidic)
  - **Protein (dipstick):** **Trace**
  - **Glucose:** **Negative** (with contemporaneous serum glucose 94.4 mg/dL)
  - **Blood:** Negative | **RBC:** 0–2 /hpf
  - **Leukocyte Esterase:** **1+** | **WBC:** **11–20 /hpf** | **Nitrite:** Negative | Bacteria: Occasional | Epithelial cells: Occasional
  - **Casts:** 0–2 total casts | Ketones: Trace | Bilirubin: Negative | Urobilinogen: 1 mg/dL
- **Missing Pertinent Labs:** Serum **phosphorus**, serum **uric acid**, spot **urine total protein-to-creatinine ratio (UPCR)**, **urine culture**, and **renal/bladder ultrasound** report (ordered 2023-11-23 as US Abdomen, not yet resulted).
- **Other Relevant Labs:** CBC normal (Hgb 14.29 g/dL, Hct 45.8%, Plt 371.5 K/uL, WBC 4.68 K/uL on 2023-11-23); LFTs normal (AST 38 U/L, ALT 27 U/L, Total Bilirubin 0.4 mg/dL, Albumin 4.6 g/dL).

### C. Current Medication Review (Attention to Nephrotoxic & Renal-Relevant Agents)
1. **Emtricitabine–tenofovir disoproxil fumarate (Truvada) 200/300 mg PO daily** (paused 1 week prior to 11/22 labs) — **Potential nephrotoxin**: TDF can cause proximal tubular mitochondrial toxicity (Fanconi syndrome) and gradual GFR decline.
2. **Ciprofloxacin 500 mg PO BID** (active order authored **2023-11-16**) — **Potential nephrotoxin**: associated with **acute interstitial nephritis (AIN)** (relevant given new pyuria on 11/24 UA), crystal nephropathy (lower risk at acidic urine pH 5.58), and mild inhibition of tubular creatinine secretion. Indication and stop date are not documented in recent notes.
3. **Testosterone cypionate 200 mg/mL IM weekly** — **Non-GFR creatinine determinant**: long-term masculinizing testosterone therapy increases lean skeletal muscle mass and endogenous creatinine production, raising serum creatinine without reducing true GFR. Current level is **>1500 ng/dL** (supraphysiologic).
4. **Oxybutynin 5 mg PO BID** (~18 months for hyperhidrosis) — **Anticholinergic**: risk of **urinary retention** (post-renal obstruction, especially given recent history of urinary frequency) and dry mouth/altered hydration.
5. **Dextroamphetamine–amphetamine (Adderall) 20 mg PO daily** — Sympathomimetic; associated with mild tachycardia (HR 99–114 bpm), potential appetite/fluid intake suppression, and blood pressure monitoring need.
6. **Ketamine 200 mg IV** (single prior facility dose) — Negligible risk for ketamine uropathy (occurs with chronic high-frequency exposure).
7. **Other medications (low renal risk):** Escitalopram 20 mg daily, cetirizine 10 mg daily, fluticasone nasal spray, azelastine nasal spray, ketotifen ophthalmic, triamcinolone 0.1% topical ointment, ketoconazole 2% shampoo, lorazepam 0.5 mg PRN, epinephrine 0.3 mg auto-injector PRN.
8. **Unlisted exposures to screen:** Over-the-counter NSAIDs, creatine supplements, high-dose protein powders, and herbal supplements.

---

## 2. RENAL ASSESSMENT & ETIOLOGY

### A. Characterization of Kidney Function (True GFR vs. Creatinine-Based eGFR)
- **True Glomerular Filtration Rate is NORMAL.** Per KDIGO 2024 guidelines, when creatinine-based eGFR (`eGFRcr`) is suspected to be confounded by non-GFR determinants (e.g., altered muscle mass, gender-affirming testosterone therapy), confirmatory testing with **cystatin C** and the **combined CKD-EPI creatinine–cystatin C equation (`eGFRcr-cys`)** is indicated.
- In this patient:
  - **Cystatin C = 0.74 mg/L → `eGFRcys` = 117 mL/min/1.73 m²**
  - **Combined `eGFRcr-cys` = 90 mL/min/1.73 m²**
  - **UACR = <10 mg/g (KDIGO A1)**
- Accordingly, the patient has **normal glomerular filtration (KDIGO G1/A1)** and **does NOT meet diagnostic criteria for CKD Stage 3** (despite `eGFRcr` hovering at 59–68 mL/min/1.73 m²).
- Furthermore, the patient **does NOT meet KDIGO criteria for Acute Kidney Injury (AKI)**: the recent change in serum creatinine from 1.37 mg/dL (10/13/2023) to 1.56 mg/dL (11/23/2023) is +0.19 mg/dL over 6 weeks, remaining within his 3.5-year baseline range (1.26–1.57 mg/dL) and well below the KDIGO AKI threshold (≥0.3 mg/dL within 48 hours or ≥1.5× baseline). The `N17.9 (AKI)` problem list entry from 2023-11-24 should be reviewed and corrected.
- *Transgender nephrology note:* In transgender men on long-term masculinizing testosterone therapy (>6–12 months), lean muscle mass and creatinine kinetics approximate or exceed cisgender male physiology. Applying the female sex coefficient (which yields `eGFRcr` 44 mL/min/1.73 m²) severely underestimates GFR; even the male `eGFRcr` (59–61 mL/min/1.73 m²) underestimates true GFR here, underscoring why **cystatin C** (which is independent of muscle mass and minimally affected by sex hormones) is the preferred marker in this patient.

### B. Contributing Factors & Differential Etiology
1. **Primary Driver — Non-GFR Elevation in Serum Creatinine (Increased Creatinine Generation):**
   - Supported by: (a) completely normal cystatin C (0.74 mg/L, `eGFRcys` 117), (b) normal BUN (13.4–15.2 mg/dL) with low BUN:Cr ratio (<10), (c) elevated spot urine creatinine (244.4 mg/dL), (d) 3.5+ year stable plateau (1.26–1.57 mg/dL since 2020), and (e) **lack of improvement after 1-week F/TDF washout** (SCr 1.56/1.54 mg/dL).
   - Driven by **~8 years of masculinizing testosterone therapy** (with currently supraphysiologic total testosterone >1500 ng/dL) increasing skeletal muscle mass, and potentially compounded by **dietary protein intake, resistance exercise, or creatine supplementation** (to be confirmed on history).
2. **Tenofovir Disoproxil Fumarate (TDF, ~5 years) Exposure:**
   - Unlikely to be causing significant GFR loss given normal `eGFRcys` (117 mL/min/1.73 m²) and `eGFRcr-cys` (90 mL/min/1.73 m²). However, **subclinical proximal tubular injury** can precede GFR decline and requires targeted laboratory exclusion (see Section 2C).
3. **Ciprofloxacin Exposure & New Pyuria (2023-11-24 UA):**
   - The UA shows **1+ leukocyte esterase and 11–20 WBC/hpf** with negative nitrite and occasional bacteria/epithelial cells. Differential includes: (a) partially treated or subclinical UTI, (b) specimen contamination/urogenital inflammation, or (c) **drug-induced acute interstitial nephritis (AIN)** secondary to recent ciprofloxacin (ordered 2023-11-16) or TDF.
4. **Oxybutynin (Anticholinergic) & Mild Volume Depletion:**
   - Chronic oxybutynin (5 mg BID) can cause incomplete bladder emptying/urinary retention; hyperhidrosis and stimulant use may contribute to mild volume contraction (trace urine ketones, elevated urine creatinine, mild tachycardia).

### C. Evaluation for Proximal Tubular Dysfunction (TDF-Associated Fanconi Syndrome)
- **Reassuring Findings Against Overt Fanconi Syndrome:**
  - **Normoglycemic glycosuria:** **Absent** (urine glucose Negative with serum glucose 94.4 mg/dL).
  - **Metabolic acidosis:** **Absent** (serum CO2 23.33 mmol/L, normal; urine pH 5.58, appropriately acidic).
  - **Hypokalemia:** **Absent** (serum K 3.74 mmol/L, normal).
  - **Albuminuria:** **Absent** (UACR <10 mg/g, KDIGO A1).
- **Important Caveats / Incomplete Proximal Tubular Assessment:**
  - **Serum phosphorus and serum uric acid have NOT been measured.** Hypophosphatemia (with renal phosphate wasting / elevated fractional excretion of phosphate) and hypouricemia are frequently the **earliest manifestations** of TDF proximal tubulopathy, often preceding glycosuria or GFR decline.
  - **Subtle downward trends in K and CO2:** Serum K decreased from 4.29–4.35 to 3.74 mmol/L and CO2 decreased from 25.4–27.2 to 23.33 mmol/L (still within normal range, but warrant rechecking).
  - **Non-albumin (tubular) proteinuria not yet excluded:** Urine dipstick showed **trace protein** with normal UACR (<10 mg/g). Both dipstick and UACR primarily detect albumin and are insensitive to low-molecular-weight tubular proteins (e.g., beta-2 microglobulin, retinol-binding protein). A **spot urine total protein-to-creatinine ratio (UPCR)** is required to assess for an elevated UPCR-to-UACR ratio indicative of tubular proteinuria.

---

## 3. MANAGEMENT RECOMMENDATIONS

### A. Additional Diagnostic Workup Indicated
1. **Complete Proximal Tubular Dysfunction Screen:**
   - **Serum phosphorus** and **serum uric acid**
   - **Spot urine total protein-to-creatinine ratio (UPCR)** (to compare against UACR <10 mg/g for tubular proteinuria)
   - If serum phosphorus is low or borderline (<2.8–3.0 mg/dL), add **spot urine phosphorus and urine creatinine** to calculate fractional excretion of phosphate ($\text{FE}_{\text{PO}_4}$; >5% in the setting of hypophosphatemia indicates renal phosphate wasting) and consider urine beta-2 microglobulin or retinol-binding protein.
2. **Evaluate Pyuria (11–20 WBC/hpf, 1+ Leukocyte Esterase):**
   - Obtain a **clean-catch urine culture** and repeat **urinalysis with microscopy** (especially after ciprofloxacin completion) to distinguish UTI/contamination from sterile pyuria/AIN.
3. **Complete Structural Imaging:**
   - Follow up on the **renal ultrasound** ordered on 2023-11-23 (`US Abdomen`), ensuring dedicated evaluation of renal size, cortical echogenicity, absence of hydronephrosis, and **bladder post-void residual (PVR)** given chronic oxybutynin therapy and prior urinary frequency.
4. **Targeted History & Safety Labs:**
   - Obtain detailed history regarding **creatine supplements, protein powders, weightlifting/intense exercise, and OTC NSAID/herbal use**.
   - Confirm **Hepatitis B surface antigen (HBsAg) is negative** (critical prior to any future TDF interruption/switch to prevent HBV reactivation flare; HBsAb was positive at 24.6).
   - Reconcile **allergies** in the structured EHR allergy module (pollen extracts currently documented only in free-text notes).

### B. Medication Management & Renal Safety Guidance
1. **HIV PrEP Regimen (Key Clinical Recommendation):**
   - **Resume F/TDF (Truvada) 200/300 mg daily now.** True GFR is normal (`eGFRcys` 117 mL/min/1.73 m², `eGFRcr-cys` 90 mL/min/1.73 m² — well above the 60 mL/min threshold for F/TDF), and there is no evidence of overt Fanconi syndrome. Prolonged interruption of PrEP is **not indicated** from a renal standpoint and creates avoidable HIV acquisition risk.
   - **Do NOT switch to F/TAF (Descovy):** Although F/TAF has lower renal/bone toxicity, **F/TAF is NOT FDA-approved for individuals at risk of HIV through receptive vaginal sex** due to lower cervicovaginal tissue drug concentrations and exclusion of this population from the DISCOVER trial. Because this patient engages in condomless receptive vaginal sex, F/TAF is inappropriate.
   - **Alternative if Non-TDF PrEP is Desired or Needed:** If the patient prefers to avoid TDF long-term—or if pending labs reveal TDF proximal tubulopathy—**long-acting injectable cabotegravir (Apretude)** has **no nephrotoxicity** and is FDA-approved for HIV PrEP across sexual exposures including receptive vaginal sex (HPTN 084), though clinical data specifically in transmasculine individuals on testosterone remain limited. Support ongoing coordination with the **HIV Prevention / Positive Care clinic** referral placed on 2023-11-16.
2. **Ciprofloxacin (500 mg PO BID):**
   - Clarify the indication and intended duration of the 2023-11-16 prescription. **Discontinue promptly** once the indicated course is complete (or immediately if no active indication) to avoid unnecessary fluoroquinolone exposure and potential AIN.
3. **Testosterone Cypionate (Supraphysiologic Level >1500 ng/dL):**
   - **Notify GAHT prescriber promptly** regarding the supraphysiologic total testosterone (>1500 ng/dL on 2023-11-24) and the prescription discrepancy (intended 0.6 mL [120 mg] vs. listed 1.0 mL [200 mg] weekly). Confirm blood draw timing relative to weekly injection (peak vs. mid-cycle/trough), reconcile the dose, and monitor hematocrit/CBC for secondary erythrocytosis.
4. **Oxybutynin (5 mg PO BID):**
   - Reassess ongoing necessity and dose; monitor for urinary retention (via PVR on ultrasound) and anticholinergic side effects.
5. **General Nephroprotection & Cardiometabolic Health:**
   - Counsel to **avoid NSAIDs** and maintain adequate hydration (especially with hyperhidrosis and stimulant use).
   - Continue lifestyle optimization and cardiovascular risk management for prediabetes (HbA1c 5.7%), mixed hyperlipidemia (LDL 156 mg/dL), and BMI 32.2 kg/m².

### C. Monitoring Plan & Criteria for Escalation
- **Short-Term Follow-Up (2–4 Weeks):**
  - Review results of **serum phosphorus, serum uric acid, spot UPCR, urine culture, HBsAg, and renal/bladder ultrasound (with PVR)**.
  - Repeat **BMP** (SCr, K, CO2) and **UA with microscopy** to verify stability of K/CO2 and resolution of pyuria following ciprofloxacin completion.
  - Update the EHR problem list to remove/resolve `N17.9 (AKI)` and document baseline normal true GFR by cystatin C.
- **Ongoing PrEP Renal Surveillance:**
  - Because `eGFRcr` systematically underestimates GFR in this patient, **use Cystatin C and combined `eGFRcr-cys`** alongside BMP to track true renal function (recheck in **3–6 months** to confirm stability after resuming F/TDF, then **every 6 months** per CDC PrEP guidelines).
  - Perform **urinalysis, spot UPCR, UACR, and serum phosphorus every 6–12 months** while on F/TDF to surveil for proximal tubular dysfunction.
- **Criteria for Nephrology Escalation / PrEP Discontinuation or Switch:**
  1. Confirmed decline in **`eGFRcys` or `eGFRcr-cys` to <60 mL/min/1.73 m²** or a **≥25–30% decline** from current baseline (`eGFRcys` 117 / `eGFRcr-cys` 90).
  2. True acute kidney injury (**SCr rise ≥0.3 mg/dL within 48 hours or ≥1.5× baseline**) corroborated by rising cystatin C.
  3. Evidence of **proximal tubular dysfunction / Fanconi syndrome**: normoglycemic glycosuria, hypophosphatemia (<2.5 mg/dL or persistent <3.0 mg/dL with elevated $\text{FE}_{\text{PO}_4}$), hypouricemia, new non-anion gap metabolic acidosis (CO2 <22 mmol/L), hypokalemia (<3.5 mmol/L), or significant non-albumin tubular proteinuria (UPCR >0.2–0.5 g/g with normal UACR).
  4. **Persistent sterile pyuria, hematuria, or cellular casts** (raising concern for AIN or glomerulonephritis).
  5. **Hydronephrosis or significant urinary retention** on renal/bladder ultrasound.
  6. New-onset **hypertension** (>130/80 mmHg) or **albuminuria** (UACR ≥30 mg/g).