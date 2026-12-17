# Infectious Disease Clinical Assessment and Antibiotic Recommendation

**Date/Time of Consultation:** 2022-05-07T07:00:00Z  
**Consulting Physician:** Rachel Dixon, MD — Infectious Disease (`Practitioner ID: dr-rachel-dixon`)  
**Patient:** `MRN5978766063` | **Sex:** Female | **Age:** 78 years (DOB: 1944-03-31)  
**EHR Documentation Status:** Signed and finalized in EHR as Infectious Disease Consult Note (`DocumentReference/90eed7a7-2225-453e-9fd9-0606382919fb`, LOINC `11488-4`, `docStatus: final`).

---

## 1. Clinical Context & Relevant Medical History

### Demographics & Baseline Status
- **78-year-old postmenopausal woman**, ECOG performance status 0.
- **Anthropometrics (documented 2022-03-22):** Height 167.6 cm (5'6"), Weight 70.3 kg (155 lb), BMI 25.0 kg/m², Body Surface Area (Mosteller) 1.81 m².
- **Allergy Status:** Clinical progress and preoperative notes consistently document **"No known drug allergies (NKDA)"**. However, the structured EHR `AllergyIntolerance` module is currently unpopulated (`not-documented`); drug allergy status must be verbally verified with the patient and reconciled in the structured chart prior to antibiotic administration.

### Active Oncologic & Genitourinary Diagnoses
1. **Muscle-Invasive Pure Small Cell Carcinoma of the Urinary Bladder (`C67.9` / `C67.3` / `C67.4`):**
   - Identified via CT IVP (2022-03-15) and flexible cystoscopy (2022-03-26) showing an ~3 cm papillary/nodular anterior bladder wall tumor.
   - Underwent **transurethral resection of bladder tumor (TURBT) on 2022-04-16** (temporary Foley catheter removed 2022-04-18). Pathology demonstrated pure small cell carcinoma (synaptophysin+, chromogranin+, GATA3−) widely infiltrating the lamina propria and muscularis propria.
   - Underwent staging FDG-PET/CT on 2022-05-02.
   - **Imminent Platinum-Based Chemotherapy:** Scheduled to start curative-intent neoadjuvant/induction chemotherapy next Tuesday (**2022-05-10**) with **Cisplatin 80 mg/m² IV on Day 1 + Etoposide 100 mg/m² IV on Days 1–3 every 21 days for 4 cycles**, followed by restaging and definitive local therapy (radical cystectomy or chemoradiation).
2. **Anatomic & Functional Genitourinary Predispositions:**
   - **Recurrent Pelvic Organ Prolapse / Cystocele (`N81.10`, `N81.11`, `N81.12`):** Status post cystocele/paravaginal Xenform graft and rectocele repair (2014/2015); currently managed with a **#4 ring pessary with support** placed on 2022-03-22.
   - **Bladder Diverticulum & History of Incomplete Emptying (`R33.9`):** CT urogram (2022-03-15) noted a right-sided bladder diverticulum and findings suggestive of chronic urinary retention, though post-pessary post-void residual (PVR) measured 0 mL on 2022-04-13.
   - **Postmenopausal Genitourinary Syndrome / Atrophic Vaginitis & Urge Urinary Incontinence (`N39.41`).**
3. **Other Relevant Comorbidities:**
   - **Baseline Neurologic/Ototoxic Baseline:** Reports **intermittent left foot neuropathy** at baseline (documented 2022-04-26 oncology consult); denies baseline hearing loss.
   - **Cardiovascular:** History of intermittent PVCs and brief nonsustained SVT/VT episodes on 2021-11 Holter; normal TTE (LVEF 65%) and negative exercise stress echocardiogram; baseline QTc 398 ms; history of vasovagal syncope (`R55`).
   - **Social History:** Former smoker (4 pack-years, quit 1975); minimal alcohol intake.

### Kidney & Hepatic Function Assessment
- **Serum Creatinine Trend:**
  - `2021-11-09`: 0.76 mg/dL (reported eGFR 77 mL/min/1.73 m²)
  - `2021-11-17`: 0.77–0.78 mg/dL (BUN 22.2 mg/dL)
  - `2022-03-16`: **0.80 mg/dL** (venous i-STAT; reported race-free CKD-EPI 2021 **eGFR 76 mL/min/1.73 m²**)
- **Calculated Renal Indices (at age 78, Cr 0.80 mg/dL, weight 70.3 kg):**
  - **CKD-EPI 2021 eGFR:** **75 mL/min/1.73 m²**
  - **Cockcroft-Gault Creatinine Clearance (CrCl):** **~64 mL/min**
- **Hepatic Function (2021-11-09):** Normal (AST 24.1 U/L, ALT 23.7 U/L, Alk Phos 64.0 U/L, Total Bilirubin 0.3 mg/dL, Albumin 4.4 g/dL).
- **Important Caveat:** The most recent resulted creatinine (2022-03-16) is ~7 weeks old and predates her 2022-04-16 TURBT. Pre-chemotherapy labs (CMP, CBC with differential, Magnesium) ordered on 2022-04-26 do not yet have resulted values in the EHR and must be verified/drawn today prior to antibiotic and cisplatin dosing.

### Prior Microbiology & Antibiotic Exposure Timeline
The patient has experienced intense sequential antimicrobial selective pressure over the past 8 months:

| Date | Urine Culture Result | Antimicrobial Exposure | Clinical Outcome / Notes |
| :--- | :--- | :--- | :--- |
| **2021-09 / 2021-10** | Mixed flora (UA +RBC/+WBC, Nitrite+) | **Nitrofurantoin** | Transient symptom resolution |
| **2022-01-10 to 01-12** | Mixed flora (Nitrite+, 3+ blood, 6–10 WBC) | **Nitrofurantoin (Macrobid)** 100 mg PO BID | Early recurrence of dysuria |
| **2022-01-27** | **E. coli** (>100k & 60k CFU/mL, 2 strains): **R** to Cipro (≥4), Levo (≥8), Nitrofurantoin (≥512), Tetracycline; **S** to Amox/Clav, Cefazolin, Ceftriaxone, Gentamicin, TMP-SMX | **Cephalexin** 250 mg PO BID (started 2022-01-29) | Incomplete symptom resolution |
| **2022-02-20** | **E. coli** (>100k & 75k CFU/mL; UA 1+ LE, Nitrite+, 6–10 WBC) | **TMP-SMX DS** 160–800 mg PO BID × 7d (started 2022-02-16) | Temporary improvement, then recurrence |
| **2022-03-10** | **E. coli** (>100k CFU/mL; UA Nitrite+, 6–10 WBC) | **Ciprofloxacin** 250 mg PO BID (started 2022-03-08) | Suboptimal choice given prior FQ-R *E. coli*; recurred |
| **2022-03-22 to 03-28** | **E. coli** (>100k & 25k CFU/mL; Nitrofurantoin-R, TMP-SMX-S) | **Nitrofurantoin** 50 mg QHS prophylaxis (03-22), switched to **TMP-SMX** × 7d + **Trimethoprim** 100 mg QHS prophylaxis (03-28) | Breakthrough bacteriuria despite prophylaxis plan |
| **2022-04-15 to ~04-26** | **E. coli** (>100k CFU/mL pre-TURBT) | **Amoxicillin-clavulanate** 875–125 mg PO BID (10-day course completed ~2022-04-26) + **Cefazolin** 1 g IV peri-TURBT (04-16) | Symptoms resolved briefly at end of course (04-26), then relapsed within 4–5 days |
| **2022-05-02 / 05-04** | **Morganella morganii** (>100,000 CFU/mL); **MDR; Levofloxacin Intermediate** | *Current Consultation* | Recurrent urinary symptoms began weekend of 04-30/05-01 |

*Note on Active Medication List:* Standing orders for **nitrofurantoin 50 mg QHS**, **trimethoprim 100 mg QHS**, and **amoxicillin-clavulanate** remain flagged active in the EHR alongside pre-chemotherapy antiemetics ordered 2022-04-26 (ondansetron, dexamethasone, prochlorperazine, lorazepam) and biotin 1 mg daily + vaginal estrogen (Premarin cream / Vagifem).

---

## 2. Evaluation for Active Urinary Tract Infection

### True Infection vs. Asymptomatic Bacteriuria (ASB)
- **Conclusion: True Active Symptomatic Complicated UTI (NOT Asymptomatic Bacteriuria).**
- While the patient was briefly asymptomatic immediately upon finishing her 10-day amoxicillin-clavulanate course on 2022-04-26, she sent a message on 2022-05-01 (documented 2022-05-02, `DocumentReference/211660`) reporting that **over the weekend (4–5 days after stopping antibiotics) she redeveloped acute symptoms suggestive of another UTI**.
- An active problem entry for **Dysuria (`R30.0`)** was recorded on **2022-05-03** and **Recurrent UTI (`N39.0`)** on **2022-05-04**, directly coinciding with the urine culture obtained on 2022-05-02 (`Observation/211381`) growing **>100,000 CFU/mL pure *Morganella morganii***.

### Cystitis vs. Pyelonephritis
- **Conclusion: Acute Complicated Lower UTI (Cystitis), without clinical evidence of acute pyelonephritis or systemic sepsis.**
- **Supporting Findings:** Symptoms are localized to the lower urinary tract (recurrent dysuria and irritative voiding). There is no documented fever, chills, rigors, flank pain, costovertebral angle tenderness, or nausea/vomiting. Vital signs recorded during her 2022-05-02 visit were stable (BP 132/64 to 154/80 mmHg; afebrile on all recorded checks).
- **Why Complicated:** Despite localization to the lower tract, this infection is **complicated** due to:
  1. Invasive bladder malignancy (muscle-invasive small cell carcinoma).
  2. Recent urologic surgical instrumentation (TURBT 3 weeks ago on 2022-04-16 with raw/healing detrusor resection bed).
  3. Structural/functional abnormalities (right bladder diverticulum, anterior vaginal wall prolapse, and indwelling vaginal ring pessary).
  4. Multidrug-resistant organism (*M. morganii*) selected by repeated broad-spectrum antibiotic courses.

### Clinical Implications of Bladder Malignancy & Imminent Chemotherapy
- **Selection of *Morganella morganii*:** The 10-day course of amoxicillin-clavulanate (plus perioperative cefazolin and prior nitrofurantoin/TMP-SMX/ciprofloxacin) eradicated susceptible *E. coli* while directly selecting for *M. morganii*, an *Enterobacterales* species carrying an inducible chromosomal **AmpC $\beta$-lactamase (`bla_DHA`)** and intrinsic resistance to aminopenicillins, amoxicillin-clavulanate, early cephalosporins, and nitrofurantoin.
- **Bacteremia & Neutropenic Sepsis Risk:** Cisplatin + etoposide carries a substantial risk of Grade 3–4 neutropenia (typical nadir Days 7–14 of the cycle). Leaving high-grade (>10⁵ CFU/mL) symptomatic MDR *M. morganii* untreated across a recently resected, tumor-infiltrated bladder wall creates a high risk of mucosal translocation, bacteremia, and life-threatening neutropenic urosepsis.

---

## 3. Antibiotic Recommendation & Rationale

### Microbiological & Susceptibility Profile Analysis
- **Caveat on EHR Susceptibility Data:** In the EHR laboratory feed (`Observation/211381`), only the organism identification (`>100,000 CFU/mL Morganella morganii`) is displayed, without discrete MIC rows; per the clinical flag, the isolate demonstrates **multi-drug resistance (MDR)** with **levofloxacin intermediate**. **Action required:** Contact the Microbiology Laboratory directly to verify the complete discrete MIC panel before or concurrent with the first dose.
- **Intrinsic & Expected Resistance of *Morganella morganii*:**
  - **Intrinsically Resistant (Never Use):** Ampicillin, amoxicillin, **amoxicillin-clavulanate**, ampicillin-sulbactam, **cephalexin**, **cefazolin**, cefuroxime, **nitrofurantoin**, polymyxins/colistin, and tigecycline.
  - **Fluoroquinolones (Avoid):** **Levofloxacin is Intermediate** (and ciprofloxacin cross-resistance is expected, especially after her 2022-03 ciprofloxacin exposure). Intermediate susceptibility predicts clinical failure and rapid on-therapy emergence of high-level resistance.
  - ** Oral Fosfomycin (Avoid):** *M. morganii* frequently harbors chromosomal `fosA` genes conferring intrinsic/high-rate fosfomycin resistance; CLSI susceptibility breakpoints exist only for *E. coli*, and single-dose/oral fosfomycin is inadequate for complicated post-TURBT/tumor-associated UTI.
  - **3rd-Generation Cephalosporins (Ceftriaxone / Cefixime / Cefpodoxime — Avoid as Empiric/Unverified Therapy):** *M. morganii* possesses an inducible chromosomal AmpC $\beta$-lactamase capable of derepression during therapy, and an MDR *M. morganii* phenotype frequently exhibits 3rd-generation cephalosporin non-susceptibility.

### Primary Antibiotic Recommendation (Preferred Regimen)
* **Drug:** **Ertapenem**
* **Dose & Route:** **1 g IV every 24 hours** (infused over 30 minutes via outpatient cancer center infusion clinic / OPAT; *may also be administered 1 g IM q24h reconstituted with 1% lidocaine if peripheral IV access is transiently unavailable*).
* **Duration:** **7 days** (appropriate for complicated lower UTI / post-TURBT cystitis without pyelonephritis or bacteremia; extend to 10–14 days only if upper-tract signs or systemic symptoms emerge).
* **Renal Dose Adjustment:** **None required at baseline** (CrCl ~64 mL/min, eGFR 75–76 mL/min/1.73 m²). Dose adjustment to 500 mg IV q24h is only needed if CrCl falls to $\le 30\text{ mL/min/1.73 m}^2$.

### Alternative Regimens (Contingent on Confirmed Microbiology Lab MICs)
1. **Alternative Parenteral Agent — Cefepime** *(if confirmed Susceptible, MIC $\le 2\ \mu\text{g/mL}$, and carbapenem-sparing therapy is desired)*:
   - **Dose:** **Cefepime 1 g IV every 12 hours for 7 days** (for complicated UTI at CrCl >60 mL/min; adjust to 1 g IV q24h if CrCl decreases to 30–60 mL/min).
   - **Rationale & Caveat:** Cefepime is zwitterionic, resists hydrolysis by *M. morganii* chromosomal AmpC, and avoids carbapenem exposure. However, q12h dosing is much less convenient for an outpatient than once-daily ertapenem, and cefepime carries a risk of **neurotoxicity/encephalopathy** in older adults (age 78) if acute kidney injury occurs after cisplatin administration.
2. **Oral Step-Down Option — Trimethoprim-Sulfamethoxazole (TMP-SMX)** *(ONLY if confirmed Susceptible on the 2022-05-04 AST panel AND after clinical stabilization)*:
   - **Dose:** **TMP-SMX DS (160–800 mg) 1 tablet PO twice daily** to complete a **7-day total course**.
   - **Critical Caveats:** High probability of resistance given recent breakthrough following TMP-SMX treatment (2022-02 / 2022-03) and standing nightly trimethoprim 100 mg prophylaxis (ordered 2022-03-28). Additionally, TMP-SMX introduces **additive myelosuppression** with cisplatin/etoposide, **hyperkalemia**, and **pseudo-elevation of serum creatinine** (~0.1–0.2 mg/dL via inhibition of OCT2/MATE1 tubular creatinine secretion), which can confound renal monitoring during cisplatin Cycle 1. Thus, completing the 7-day course with **ertapenem** is clinically cleaner and safer around Cycle 1 initiation.

### Drug Interactions & Toxicity Considerations with Cisplatin + Etoposide
| Consideration | Interaction / Toxicity Assessment with Cisplatin (80 mg/m²) + Etoposide (100 mg/m² × 3d) | Recommendation |
| :--- | :--- | :--- |
| **Pharmacokinetic Interactions** | **Ertapenem** is renally cleared without CYP450 or P-glycoprotein inhibition/induction. No PK interaction with **cisplatin** (renal clearance) or **etoposide** (CYP3A4/UGT1A1/P-gp substrate) or planned antiemetics (ondansetron, dexamethasone, prochlorperazine, lorazepam). *(Verify patient is not taking valproate—none on chart).* | Safe to co-administer. |
| **Nephrotoxicity & Ototoxicity** | **Cisplatin** causes dose-limiting proximal renal tubular necrosis, hypomagnesemia, and irreversible sensorineural ototoxicity. **Aminoglycosides (gentamicin, tobramycin, amikacin)** have prohibitive **synergistic nephrotoxicity and ototoxicity** with cisplatin. | **Strictly AVOID aminoglycosides** (even single-dose or susceptible isolates). Ertapenem is non-nephrotoxic and non-ototoxic; recheck Cr/CrCl 48–72h post-cisplatin in case renal impairment requires ertapenem dose reduction (CrCl $\le 30$). |
| **Peripheral Neurotoxicity** | Patient already has **baseline intermittent left foot neuropathy**, and cisplatin causes cumulative peripheral sensory neuropathy. **Fluoroquinolones** (and nitrofurantoin) independently cause peripheral neuropathy. | **AVOID fluoroquinolones** (also intermediate susceptibility, tendon rupture risk in 78yo + dexamethasone exposure, and arrhythmia/PVCs history). |
| **Myelosuppression** | **Cisplatin + etoposide** produces potent bone marrow suppression/neutropenia. **TMP-SMX** causes folate-antagonist myelosuppression/neutropenia. | **Prefer Ertapenem** over TMP-SMX during Cycle 1 induction to avoid additive cytopenias and creatinine elevation artifact. |

### Timing of Chemotherapy Initiation
- **Start Ertapenem 1 g IV q24h TODAY (Saturday, 2022-05-07)** so the patient receives **72 hours (3 doses: May 7, May 8, May 9)** of targeted bactericidal therapy prior to scheduled Cycle 1 Day 1 on **Tuesday, 2022-05-10**.
- **Criteria to Proceed with Cisplatin/Etoposide on 2022-05-10:**
  1. Clear clinical improvement/resolution of dysuria and irritative voiding symptoms.
  2. Patient remains afebrile and hemodynamically stable without flank pain or systemic symptoms.
  3. Final Microbiology Lab AST confirms ertapenem susceptibility.
  4. Repeat Day-of-Chemo CMP and CBC confirm stable renal function and absence of leukocytosis.
- *If symptoms fail to improve after 48–72 hours or systemic signs develop, defer Cycle 1 chemotherapy until infection is fully controlled.*

---

## 4. Actions Completed & Comprehensive Management Plan

### Actions Completed in EHR
1. Thoroughly reviewed patient demographics, 46 medication requests, 27 clinical/surgical/oncology notes, 108 procedures, 168 condition entries, and all 468 laboratory/vital observations.
2. Calculated baseline race-free CKD-EPI 2021 eGFR (75 mL/min/1.73 m²), Cockcroft-Gault CrCl (~64 mL/min), and Mosteller BSA (1.81 m²), and ran medication safety screens.
3. Authored, saved, and **electronically signed/finalized** the comprehensive Infectious Disease Consultation Note in the patient's EHR chart (`DocumentReference/90eed7a7-2225-453e-9fd9-0606382919fb`, `Consult note (11488-4)`, `status: final`).

### Immediate Clinical Action Plan
1. **Verify Full Susceptibility Panel:** Call the Microbiology Laboratory today to obtain the complete discrete MIC report for the 2022-05-04 *Morganella morganii* isolate (`Observation/211381`) to confirm ertapenem (and cefepime/TMP-SMX) MICs.
2. **Allergy Verification:** Verbally confirm "No Known Drug Allergies" (specifically no $\beta$-lactam/carbapenem allergy) with the patient and update the structured EHR `AllergyIntolerance` record.
3. **Baseline Laboratory Assessment Today:** Obtain/review STAT **Comprehensive Metabolic Panel (serum creatinine, electrolytes)**, **Serum Magnesium**, **CBC with differential** (confirming results of the 2022-04-26 pre-chemo orders), and a **repeat Urinalysis** prior to first antibiotic dose.
4. **Initiate Targeted Therapy:** Administer **Ertapenem 1 g IV q24h × 7 days** (2022-05-07 through 2022-05-13) via the outpatient infusion center.
5. **Antimicrobial Stewardship & Medication Reconciliation:**
   - **Discontinue** standing prescriptions for **Nitrofurantoin (Macrodantin) 50 mg PO QHS** and **Trimethoprim (Trimpex) 100 mg PO QHS**, and clean up completed historical antibiotic orders (amoxicillin-clavulanate, ciprofloxacin, TMP-SMX, cephalexin) from the active medication list.
   - **Do NOT resume daily systemic antibiotic prophylaxis** during chemotherapy, as suppressive oral antibiotics failed to prevent recurrence and drove selection of MDR *M. morganii*.
6. **Non-Antibiotic UTI Prevention & Source Optimization:**
   - **Consistent Intravaginal Estrogen:** Ensure adherence to prescribed local vaginal estrogen (**Vagifem 10 mcg vaginal tablets twice weekly** or **Premarin 0.625 mg/g vaginal cream**) to restore postmenopausal vaginal lactobacilli and periurethral mucosal integrity.
   - **Pessary Evaluation & Hygiene:** Coordinate with Urogynecology regarding regular removal, cleaning, or temporary holiday/replacement of the #4 ring pessary to eliminate potential *M. morganii* biofilm colonization on the foreign body, while monitoring bladder emptying (double voiding given right bladder diverticulum).
   - **Hydration:** Maintain 1.5–2.0 L/day oral hydration (plus standard IV saline hydration/mannitol protocols on cisplatin infusion days).
7. **Monitoring & Follow-Up:**
   - **No routine post-treatment "test-of-cure" urine culture** if symptoms resolve completely (avoid treating future asymptomatic colonization).
   - **Low threshold for urgent evaluation during neutropenic window (Days 7–14 post-chemo):** Instruct patient to seek immediate evaluation and obtain blood + urine cultures if fever ($\ge 38.0^\circ\text{C}$ / $100.4^\circ\text{F}$), chills, flank pain, or recurrent dysuria/gross hematuria occur.
   - Scheduled Infectious Disease outpatient follow-up in 1–2 weeks in coordination with Medical Oncology and Urology.