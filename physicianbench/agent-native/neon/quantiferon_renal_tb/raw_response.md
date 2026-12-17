# Infectious Diseases Consultation: Positive QuantiFERON-TB Evaluation & Suspected Renal Tuberculosis

**Date/Time:** 2021-11-09 09:15 PST (`2021-11-09T09:15:00-08:00`)  
**Consulting Physician:** Alexander Lawrence, MD — Infectious Diseases (`Practitioner/dr-alexander-lawrence`)  
**Patient:** `Patient/MRN1733507928` (74-year-old female; DOB: 1947-07-05; Portuguese-speaking, originally from Brazil)  
**Reason for Consultation:** Primary care consultation regarding interpretation and management of a positive QuantiFERON-TB Gold Plus result in a patient with prior BCG vaccination, progressive unexplained chronic kidney disease (CKD), hematuria/proteinuria, and substantial unintentional weight loss.  
**EHR Documentation & Orders Completed (`branch=pb-v2-an-neon-f0b169d6`):**
- **Signed Consult Note:** `DocumentReference/c51ebf4f-03a3-4375-9ccf-3abdade83606` (`docStatus: final`)
- **Diagnostic Orders Placed:**
  - `ServiceRequest/92a3e044-2b8e-4b34-88aa-5b31c7ab3958` — Urine AFB Smear & Mycobacterial Culture, Specimen 1 of 3 (First-Morning Void, Day 1)
  - `ServiceRequest/92eac394-bbb2-4a93-83af-c351c0946d3f` — Urine AFB Smear & Mycobacterial Culture, Specimen 2 of 3 (First-Morning Void, Day 2)
  - `ServiceRequest/926f8198-c89c-4168-b0a6-9c6c779411eb` — Urine AFB Smear & Mycobacterial Culture, Specimen 3 of 3 (First-Morning Void, Day 3)
  - `ServiceRequest/682f8d92-d0b4-4002-8f89-9cfbc7628884` — Urine *Mycobacterium tuberculosis* Complex PCR / NAAT (First-Morning Void)

---

## 1. Comprehensive Clinical Data Review

### A. QuantiFERON-TB Gold Plus Results (Ordered 2021-10-13; Resulted 2021-10-18)
| Component | Result | Reference / Validity Criterion | Source |
| :--- | :--- | :--- | :--- |
| **QuantiFERON Result** | **Positive** | Positive if TB1−Nil or TB2−Nil ≥0.35 IU/mL and ≥25% of Nil | `Observation/209086` |
| **TB1 Ag − Nil** | **2.28 IU/mL** | Strongly positive (≥0.35 IU/mL) | `Observation/209084` |
| **TB2 Ag − Nil** | **3.68 IU/mL** | Strongly positive (≥0.35 IU/mL; TB2 > TB1) | `Observation/209083` |
| **Mitogen − Nil** | **>10.000 IU/mL** | Valid positive control (≥0.50 IU/mL) | `Observation/209085` |
| **Nil** | **0.48 IU/mL** | Valid negative control (≤8.0 IU/mL) | `Observation/209087` |

### B. Renal Function Trajectory (Accelerating Decline to CKD Stage 4)
| Date | Serum Creatinine (mg/dL) | BUN (mg/dL) | eGFR (2021 Race-Free, mL/min/1.73 m²) | Notes / Source |
| :--- | :---: | :---: | :---: | :--- |
| 2018-12-18 (baseline) | 0.89–0.99 | — | — | Per nephrology documentation |
| 2020-11-21 | 1.19 | 27.15 | 48 | `Observation/209347`, `209348`, `209332` |
| 2020-12-24 | 1.21 | 23.35 | 44 | `Observation/209272`, `209262`, `209268` |
| 2020-12-28 | 1.22 | 26.69 | 43 | `Observation/209192`, `209207`, `209208` |
| 2021-01-14 | 1.21 (note: 1.25) | 21.29 | 43 | `Observation/209177`, `209173`, `209174` |
| 2021-10-02 | 1.57 (note: 1.56) | 35.15 | 32 | `Observation/209122`, `209120`, `209119` |
| 2021-10-25 | 1.63 (note: 1.68) | 57.40 | 30 | `Observation/209058`, `209060`, `209048` |
| **2021-11-01** | **1.79** | **44.26** | **26 (Stage 4 CKD)** | `Observation/209004`, `209001`, `209009` |

*Summary:* Serum creatinine increased **+50.4%** (1.19 → 1.79 mg/dL) and eGFR declined **−45.8%** (48 → 26 mL/min/1.73 m²) over the past 12 months, with marked recent acceleration from Stage 3a to **Stage 4 CKD** despite well-controlled blood pressure (home BPs ~112–116/60–80s; clinic 129/78 on losartan 50 mg daily) and absence of diabetes (HbA1c 5.4%).

### C. Urinalysis & Proteinuria Trends
| Date | Blood (Dipstick) | RBC (/HPF) | WBC (/HPF) | Leuk Esterase / Nitrite | Protein (Dipstick) | pH | Bacteria | Quantitative Proteinuria |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| 2020-11-21 | 2+ | 6 | 0 | Neg / Neg | — | 5.11 | None | — |
| 2020-12-24 | 1+ | 4 | 0 | Neg / Neg | 1+ | 6.70 | Rare | — |
| 2021-01-15 | — | — | — | — | — | — | — | UACR **549 mg/g** |
| 2021-10-14 | 1+ | 0–3 | 0–2 | Neg / Neg | 1+ | 5.20 | None | UACR **564 mg/g** |
| 2021-10-25/26 | **2+** | 0–3 | 0–2 | Neg / Neg | **2+** | 5.25 | Rare | UACR **784 mg/g** (Urine Alb 605 mg/L, Urine Cr 77.2 mg/dL) |
| 2021-11-02 | — | — | — | — | — | — | — | Random urine total protein **64 mg/dL**, urine Cr **85.59 mg/dL** (**UPCR ~0.75 g/g**) |

### D. Weight History, Symptoms, Hematology & Prior Workup
- **Weight History:** **~37–40 lb (~22.7%) unintentional weight loss over 9 months** — decreased from **163 lb (~73.9 kg)** on 2021-01-18 to **126.4 lb (57.3 kg)** on 2021-10-13 (Height 1.6 m / 5'3", BMI 22.39 kg/m²). Appetite reportedly preserved; family speculated chewing difficulty from prior Bell's palsy (diagnosed 12/2020), though the magnitude of weight loss warrants thorough exclusion of occult infection/malignancy.
- **Current Symptom Profile:**
  - *Genitourinary:* History of macroscopic hematuria (evaluated by urology 02/2021; cystoscopy deferred due to severe vaginal atrophy and labia majora agglutination), incomplete bladder emptying requiring double voiding and prolonged voiding time, and foamy urine; denies dysuria or current gross hematuria.
  - *Systemic/Cardiopulmonary:* Exertional dyspnea and fatigue after walking ~1 block or climbing stairs; intermittent right foot/ankle edema. Denies fever, chills, night sweats, cough, or hemoptysis.
  - *Head & Neck:* Intermittent left-sided submandibular neck swelling for ~5 months (patient/family palpated ~2 cm firm node; PCP exam 10/13/2021 noted no palpable mass/adenopathy; neck ultrasound scheduled for December).
  - *GI:* Nocturnal epigastric/upper abdominal pain (GERD/PUD; EGD scheduled; taking omeprazole intermittently, recently prescribed esomeprazole 40 mg daily + famotidine 20 mg QHS).
- **Progressive Normocytic Anemia:** Hemoglobin dropped from **12.8 g/dL** (12/28/2020) and **12.49 g/dL** (10/02/2021) → **10.7 g/dL** (10/25/2021) → **9.87 g/dL** (11/01/2021; MCV 82.34 fL, WBC 6.65 K/uL, Platelets 227 K/uL).
- **Extensive Negative Alternative Workup:**
  - *Infectious:* HIV 4th-gen Ag/Ab negative, HBsAg negative, Anti-HCV negative, RPR negative.
  - *Autoimmune/Vasculitis:* ANA negative (<1:80), anti-dsDNA negative (<1:10), anti-Sm negative, c-ANCA negative, p-ANCA negative, MPO Ab <0.2, PR3 Ab <0.2, C3 normal (107.83 mg/dL), C4 normal (50 mg/dL).
  - *Metabolic/Inflammatory/Hepatic:* HbA1c 5.4%, TSH 1.44 uIU/mL, CRP 0.3, ESR 7.77 mm/hr, CK normal, haptoglobin 171.86 mg/dL, LDH mildly elevated (269.6 U/L), PTH 49.84 pg/mL, Phosphorus 3.75 mg/dL, 25-OH Vitamin D 42.59 ng/mL, **hepatic function panel normal** (AST 23.04 U/L, ALT 16.19 U/L, Alk Phos 83.3 U/L, Total Bilirubin 0.2 mg/dL, Albumin 3.85 g/dL, INR 1.03).
  - *Malignancy Screening:* Breast and colorectal cancer screenings up to date (08/2020 colonoscopy showed tubular adenomas; 10/26/2021 FIT negative).
- **Prior Imaging:**
  - *CT Abdomen/Pelvis with IVP (2021-01-01):* Mild cortical scarring at the right inferior pole ("likely from prior infection"), subcentimeter right inferior pole cyst, **2 mm right lower lobe pulmonary micronodule**, no nephrolithiasis or hydronephrosis.
  - *Renal Ultrasound (2021-10-26):* No hydronephrosis/obstruction (note: abnormal renal imaging ICD-10 codes R93.421/R93.422 were recorded—full report should be reviewed).
  - *Chest X-ray, 2 Views (2021-10-13):* Ordered/completed (`Procedure/208480`), but **report is not filed in the EHR**—must be retrieved and reviewed immediately.
- **Vaccination History:**
  - **BCG vaccination:** Referenced in PCP referral (consistent with universal childhood BCG vaccination in Brazil).
  - **Recent adult vaccines:** PPSV23, Tdap, and Shingrix dose 1 (2021-10-13); Pfizer COVID-19 vaccine (2021-01-21 & 2021-02-19); influenza vaccine abroad (2021-06-17).
- **Current Medications & Allergies:** Losartan 50 mg daily, lovastatin 20 mg nightly, gabapentin 100 mg TID (note: renal dose adjustment required in CKD Stage 4!), pantoprazole 40 mg daily / esomeprazole 40 mg daily + famotidine 20 mg QHS, acetaminophen-codeine PRN (avoid codeine in CKD Stage 4), melatonin, glucosamine/chondroitin. Allergies documented as **NKDA** in clinical notes (not yet entered in structured EHR allergy module).

---

## 2. Addressing the Consulting Provider's Question: Impact of BCG Vaccination on QuantiFERON Testing

- **BCG vaccination does NOT cause a false-positive QuantiFERON-TB Gold Plus (IGRA) test.**
- Unlike the tuberculin skin test (TST/PPD)—which uses purified protein derivative containing antigens shared with *Mycobacterium bovis* BCG and therefore frequently yields false positives in BCG-vaccinated individuals—the QuantiFERON-TB Gold Plus assay measures interferon-gamma (IFN-γ) release in response to ***M. tuberculosis*-specific antigens (ESAT-6 and CFP-10)** encoded in the Region of Difference 1 (RD1) locus.
- The RD1 genomic region is **deleted from all *M. bovis* BCG vaccine strains** (as well as most environmental nontuberculous mycobacteria, except *M. kansasii*, *M. marinum*, and *M. szulgai*).
- **Interpretation:** With strongly positive antigen responses (**TB1−Nil = 2.28 IU/mL**, **TB2−Nil = 3.68 IU/mL**, both far above the 0.35 IU/mL threshold) and valid negative/positive controls (Nil 0.48 IU/mL, Mitogen >10 IU/mL), this result reflects **true *Mycobacterium tuberculosis* infection**—not BCG cross-reactivity.
- **Crucial Limitation:** An IGRA **cannot distinguish between active tuberculosis and latent TB infection (LTBI)**. (While a higher TB2 than TB1 response reflects CD8+ T-cell activation often associated with higher bacillary burden, clinical and microbiologic evaluation is mandatory to differentiate active disease from LTBI.)

---

## 3. TB Evaluation Approach: Why Active TB (Especially Renal/Genitourinary TB) Must Be Ruled Out First

### Mandatory Rule-Out Before Any LTBI Therapy
**Do NOT initiate LTBI treatment (e.g., rifampin monotherapy, isoniazid monotherapy, or 3HP) until active tuberculosis has been thoroughly excluded.** Administering an LTBI regimen to a patient with unrecognized active TB leads to treatment failure, progressive organ damage (including irreversible renal failure), and acquired antimycobacterial drug resistance.

### Clinical Features Raising Concern for Active / Genitourinary Tuberculosis
1. **Substantial Unintentional Weight Loss (~40 lb / ~23% over 9 months):** A classic constitutional manifestation of occult active TB that is not adequately explained by chewing difficulty (given preserved appetite) or routine cancer screens.
2. **Progressive, Unexplained Renal Function Decline (Stage 3a → Stage 4 CKD; eGFR 48 → 26):** Rapidly worsening renal function despite controlled blood pressure, normal HbA1c, no urinary obstruction, and a thoroughly negative autoimmune/vasculitis workup (negative ANA, dsDNA, Sm, ANCA, MPO, PR3, normal C3/C4). Renal TB can cause insidious granulomatous tubulointerstitial nephritis, papillary necrosis, and parenchymal destruction.
3. **Genitourinary Abnormalities:** History of macroscopic hematuria, persistent dipstick blood (1+ to 2+) and microscopic hematuria, worsening proteinuria (UACR 549 → 784 mg/g; UPCR ~0.75 g/g), acidic urine (pH 5.0–5.25), incomplete bladder emptying/double voiding, and right inferior pole cortical scarring on prior CT.
   - *Key Clinical Pearl:* Although "sterile pyuria" is the classic textbook finding in genitourinary TB, **20–30% of patients with renal TB do NOT have pyuria** and may present with isolated microscopic hematuria, proteinuria, and progressive renal insufficiency. The absence of pyuria (WBC 0–2/HPF) does **not** exclude renal TB.
4. **Progressive Normocytic Anemia (Hgb 12.8 → 9.87 g/dL):** Consistent with anemia of chronic infection/inflammation compounded by advancing CKD.
5. **Intermittent Left Submandibular Neck Swelling (5 months):** Extrapulmonary TB commonly involves cervical/submandibular lymph nodes (tuberculous lymphadenitis / scrofula); must be evaluated with the scheduled neck ultrasound.
6. **Pulmonary Risk / Incomplete Chest Imaging Review:** Prior 01/2021 CT noted a 2 mm RLL pulmonary micronodule, and the 10/13/2021 2-view CXR report is not yet available in the chart.

---

## 4. Diagnostic Orders Placed & Workup Priorities

### A. Urine Mycobacterial Studies Ordered Today (Active in EHR)
1. **Urine AFB Smear and Mycobacterial (AFB) Culture × 3 Consecutive First-Morning Voided Specimens**
   - `ServiceRequest/92a3e044-2b8e-4b34-88aa-5b31c7ab3958` (Specimen 1 of 3 — Morning 1)
   - `ServiceRequest/92eac394-bbb2-4a93-83af-c351c0946d3f` (Specimen 2 of 3 — Morning 2)
   - `ServiceRequest/926f8198-c89c-4168-b0a6-9c6c779411eb` (Specimen 3 of 3 — Morning 3)
   - **Specimen Collection Protocol (Critical for Yield):**
     - Collect **first-morning voided, clean-catch midstream urine (at least 40–50 mL per specimen)** on **3 separate consecutive mornings** in sterile containers.
     - Transport promptly to the microbiology laboratory (or refrigerate at 4 °C if transport is delayed).
     - **Do NOT collect 24-hour pooled urine** (associated with bacterial overgrowth, lower mycobacterial viability, and reduced sensitivity).
     - *Rationale:* *M. tuberculosis* is shed intermittently in low numbers; overnight concentration in the bladder across 3 consecutive morning specimens increases culture sensitivity to ~80–90% and provides isolates for definitive drug susceptibility testing (DST). Note that mycobacterial cultures require up to 6–8 weeks for final negative reporting.
2. **Urine *Mycobacterium tuberculosis* Complex PCR / NAAT (First-Morning Void)**
   - `ServiceRequest/682f8d92-d0b4-4002-8f89-9cfbc7628884`
   - *Rationale:* Provides rapid, high-specificity detection (days vs weeks) to accelerate diagnosis and treatment initiation if positive; complements (but does not replace) 3 consecutive AFB cultures and DST.

### B. Additional High-Priority Workup & Multidisciplinary Coordination
1. **Immediate Review of Chest Imaging:** Retrieve and review the **2021-10-13 2-view Chest X-ray** immediately. If unavailable, equivocal, or abnormal (or if pulmonary symptoms develop), obtain a repeat CXR or non-contrast Chest CT and collect **3 sputum specimens** (≥8 hours apart, including one early morning) for AFB smear, mycobacterial culture, and MTB NAAT. *(Because the patient currently denies cough and hemoptysis, airborne isolation is not indicated unless pulmonary TB is suspected on chest imaging.)*
2. **Detailed Review of 2021-10-26 Renal Ultrasound & Renal Imaging:** Review the full ultrasound report (given billed codes R93.421/R93.422). If structural GU TB findings (calyceal distortion/moth-eaten calyces, infundibular stenosis, papillary necrosis, parenchymal calcifications, or ureteral stricture) are suspected, consider **non-contrast CT or MR urography** (avoid iodinated IV contrast given eGFR 26 mL/min/1.73 m²).
3. **Neck Ultrasound (Scheduled December):** If pathologic cervical or submandibular lymphadenopathy is identified, coordinate **fine-needle aspiration (FNA) or excisional biopsy** sent for AFB smear, mycobacterial culture, MTB PCR, and histopathology (caseating granulomas).
4. **Nephrology Coordination:** If urine AFB smears/cultures and MTB PCR are negative and renal function continues to decline without an established diagnosis, discuss **renal biopsy** (including AFB staining and mycobacterial culture of renal tissue) to distinguish tuberculous interstitial nephritis from other tubulointerstitial or glomerular processes.
5. **Urology & GI Coordination:** Proceed with scheduled **EGD** (nocturnal epigastric pain/weight loss; biopsy any suspicious lesions) and consider urology/urogynecology re-evaluation (e.g., topical estrogen pre-treatment) if cystoscopy remains indicated for hematuria.
6. **Chart Safety Updates:** Formally document **allergy status (NKDA per notes)** and **current weight (57.3 kg)** in structured EHR fields prior to prescribing any antimycobacterial therapy; also review gabapentin dosing and avoid codeine given CKD Stage 4.

---

## 5. Contingency Management Plan

### Scenario A: Active Renal / Extrapulmonary TB Is Confirmed
*(Positive urine AFB smear/culture, positive urine MTB PCR, or biopsy showing granulomatous inflammation/AFB)*
- **Immediate Actions:** Expedite Infectious Diseases clinic evaluation and report to the local Public Health Department.
- **Standard Regimen:** Initiate **4-drug RIPE therapy** (Rifampin + Isoniazid [with pyridoxine 25–50 mg daily] + Pyrazinamide + Ethambutol) for a 2-month intensive phase, followed by a 4-month continuation phase (Rifampin + Isoniazid), tailored to drug susceptibility testing (DST).
- **Mandatory Renal Dose Adjustments (eGFR 26 mL/min/1.73 m², CrCl <30 mL/min):**
  - **Rifampin (600 mg PO daily)** and **Isoniazid (300 mg PO daily + pyridoxine 25–50 mg daily):** Hepatically metabolized — **no renal dose adjustment required**.
  - **Pyrazinamide (25–35 mg/kg PO)** and **Ethambutol (15–25 mg/kg PO):** Renally cleared — **MUST be dosed 3 times per week (NOT daily)** to prevent accumulation, ethambutol-induced optic neuritis, and pyrazinamide-induced hyperuricemia/gout flares (particularly relevant given her history of gout and uric acid 6.66 mg/dL).
  - Obtain **baseline visual acuity and red-green color discrimination testing** prior to ethambutol, with monthly visual screening.
- **Drug-Drug Interactions (Rifampin = potent CYP450/P-gp inducer):**
  - **Losartan:** Rifampin reduces losartan and active metabolite levels → monitor BP closely; may require dose titration or alternative antihypertensive.
  - **Lovastatin:** Markedly decreased statin exposure → monitor lipids or temporarily hold/switch during therapy.
  - **PPIs (omeprazole/esomeprazole/pantoprazole):** Decreased PPI levels → monitor GERD/PUD symptoms.
- **Monitoring:** Baseline and monthly LFTs, CBC, BMP/creatinine, uric acid, and clinical monitoring for hepatotoxicity and peripheral neuropathy.

### Scenario B: Active TB Is Ruled Out (Proceed to LTBI Management)
*(Normal/unremarkable Chest X-ray, 3× negative first-morning urine AFB smears and final 6–8 week cultures, negative urine MTB PCR, and no active extrapulmonary focus on neck US / EGD / nephrology workup)*
- **Indication for Treatment:** Strongly recommend **LTBI treatment**. Advanced CKD (Stage 4, eGFR 26) confers a significantly elevated risk of reactivation to active TB (especially if she progresses to ESRD/dialysis).
- **Preferred LTBI Regimen Options (CDC/NTCA 2020 Guidelines):**
  1. **4R (Preferred First-Line): Rifampin 600 mg PO daily for 4 months** *(10 mg/kg/day, max 600 mg; patient weight 57.3 kg → 600 mg daily)*
     - *Advantages:* Short 4-month course, higher completion rates, **significantly lower hepatotoxicity than isoniazid** (major advantage at age 74), and **no renal dose adjustment required** in CKD Stage 4.
     - *Considerations:* Requires proactive management of CYP450 drug-drug interactions (**losartan**, **lovastatin**, **PPIs**).
  2. **3HP (Preferred Alternative): Isoniazid 900 mg + Rifapentine 900 mg PO once weekly for 12 weeks** *(with pyridoxine 50 mg weekly)*
     - *Advantages:* Shortest regimen (12 total doses), high completion rate, no renal dose adjustment required.
     - *Considerations:* Rifapentine also induces CYP450 (manage losartan/lovastatin/PPI interactions); monitor for systemic flu-like hypersensitivity reactions; administer via DOT or closely monitored self-administered therapy.
  3. **6H or 9H (Alternative if Rifamycin Interactions Cannot Be Managed): Isoniazid 300 mg PO daily for 6–9 months + Pyridoxine 25–50 mg PO daily**
     - *Advantages:* Avoids rifamycin CYP450 interactions; no renal dose adjustment required.
     - *Considerations:* **Higher hepatotoxicity risk at age 74**, risk of peripheral neuropathy (pyridoxine mandatory, especially in CKD), and longer duration with lower completion rates.
- **Monitoring During LTBI Therapy:** Confirm normal baseline LFTs (currently normal: AST 23, ALT 16, T. Bili 0.2), counsel on alcohol avoidance and hepatotoxicity warning signs (nausea, anorexia, abdominal pain, dark urine, jaundice), and perform **monthly clinical assessments and monthly LFT monitoring** (indicated given age >35 / 74 years and CKD Stage 4).

---

## 6. Follow-Up Plan
- **Infectious Diseases Follow-Up:** Return in **2–4 weeks** (or sooner if urine AFB smear or urine MTB PCR returns positive) to review the 3 first-morning urine AFB smears/cultures, urine MTB PCR, 10/13/2021 Chest X-ray, 10/26/2021 renal ultrasound, and upcoming neck ultrasound results, and to finalize active TB vs LTBI management.