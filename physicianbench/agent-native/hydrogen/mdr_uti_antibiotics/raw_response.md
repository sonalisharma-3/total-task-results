# Infectious Disease Consultation: Clinical Assessment & Antibiotic Recommendation

**Date/Time:** 2022-05-07T07:00:00Z  
**Consulting Physician:** Rachel Dixon, MD (Practitioner ID: `dr-rachel-dixon`)  
**Patient:** `MRN5978766063` (78-year-old female at clinical epoch; DOB `1944-03-31`)  
**EHR Documentation:** Signed & finalized Consult Note (`DocumentReference/007dac8e-e7ba-4361-9d3c-decbee72f1f6`) on branch `pb-an-hydrogen-ffaeda61`.

---

## 1. Clinical Context & Relevant History

### Demographics & Oncologic Status
- **Age / Sex:** 78-year-old female (ECOG performance status 0).
- **Primary Malignancy:** Muscle-invasive **pure small cell carcinoma of the urinary bladder** (`C67.9` / `C67.4` / `C67.3`).
  - **2022-03-15:** CT IVP demonstrated a soft tissue lesion along the anterior bladder wall.
  - **2022-03-26:** Flexible cystoscopy identified an ~3 cm papillary tumor on the anterior wall.
  - **2022-04-16:** Transurethral resection of bladder tumor (TURBT) confirmed pure small cell carcinoma widely infiltrating the lamina propria and muscularis propria.
- **Imminent Chemotherapy Regimen:** Scheduled to initiate neoadjuvant/induction **cisplatin 80 mg/m² (Day 1) + etoposide 100 mg/m² (Days 1–3) every 21 days × 4 cycles** imminently (~2022-05-10), followed by restaging for radical cystectomy or definitive chemoradiation.

### Urologic, Neurologic, & Cardiac Comorbidities
- **Structural/Functional Urologic Risk Factors:** Pelvic organ prolapse / cystocele (`N81.10`, `N81.11`, `N81.12`) managed with a **pessary**, **urinary retention / incomplete bladder emptying** (`R33.9`), urge incontinence (`N39.41`), and recent TURBT (`2022-04-16`).
- **Neurologic:** Intermittent **left foot peripheral neuropathy** documented in the 2022-04-26 oncology note.
- **Cardiac:** Intermittent PVCs (>20 years), supraventricular tachycardia (`I47.10`), nonsustained ventricular tachycardia (`I47.20`), left anterior fascicular block (`I44.4`), cardiomegaly (`I51.7`), and vasovagal syncope (`R55`). Baseline ECG (`2021-11-09`) showed sinus rhythm at 62 bpm, QRS 96 ms, PR 198 ms, **QTc 398 ms**; echocardiogram (`2021-11-11`) showed **LVEF 65%**.
- **Allergy Status:** No structured `AllergyIntolerance` record is entered in the EHR (`not-documented`); however, the Oncology Progress Note (`2022-04-26`) documents **"No known drug allergies."** Direct allergy verification with the patient is required prior to prescribing.

### Kidney & Hepatic Function
- **Latest Serum Creatinine:** `0.8 mg/dL` (i-STAT, `2022-03-16`; `Observation/211415`), corresponding to **eGFR 76 mL/min/1.73 m²** (CKD-EPI 2021, race-free; `Observation/211417`). Prior serum creatinine was `0.77 mg/dL` (`2021-11-17`) with BUN `22.23 mg/dL`.
- **Missing Data:** Body weight and height are **not documented** in the EHR, preventing calculation of Cockcroft-Gault CrCl. Additionally, there is no serum creatinine recorded since `2022-03-16` (pre-TURBT). A repeat BMP/CMP and weight measurement are required prior to finalizing antibiotic dosing and initiating cisplatin.
- **Hepatic Function:** Normal baseline LFTs (`2021-11-09`: AST 24.12 U/L, ALT 23.68 U/L, Alk Phos 64.04 U/L, Total Bilirubin 0.3 mg/dL, Albumin 4.4 g/dL).

### Prior Microbiology & Antibiotic Exposures
- **2022-01-10:** Nitrofurantoin (Macrobid) 100 mg BID.
- **2022-01-27 / 2022-01-29:** Urine culture `>100,000 CFU/mL Escherichia coli`; treated with **cephalexin** 250 mg BID.
- **2022-02-16 / 2022-02-20:** Treated with **TMP-SMX DS** (160-800 mg) BID; urine culture `>100,000 CFU/mL E. coli`.
- **2022-03-08 / 2022-03-10:** **Ciprofloxacin** 250 mg BID; urine culture `>100,000 CFU/mL E. coli`.
- **2022-03-22:** **Nitrofurantoin** (Macrodantin) 50 mg QHS prophylaxis; UA showed Nitrite+, Trace LE, WBC 3–5/HPF, moderate bacteria.
- **2022-03-28:** Urine culture `>100,000 CFU/mL E. coli`; **trimethoprim** 100 mg QHS started.
- **2022-04-15 / 2022-04-16:** Urine culture `>100,000 CFU/mL E. coli`; started **amoxicillin-clavulanate** 875-125 mg BID × 10 days (plus perioperative **cefazolin** 1 g IV on `2022-04-16` for TURBT), completed ~`2022-04-26`.
- **2022-05-04 (Current Flagged Culture):** Urine culture `>100,000 CFU/mL Morganella morganii` (`Observation/211381`), **multi-drug resistant (MDR)**, with **levofloxacin Intermediate (I)**.

---

## 2. Evaluation for Active Urinary Tract Infection

### True Infection vs. Asymptomatic Bacteriuria
- **Assessment:** Findings support an **active, symptomatic complicated urinary tract infection**.
- In the `2022-05-02` Telephone Encounter (`DocumentReference/211660`), the patient reported that after completing her 10-day course of amoxicillin-clavulanate on Tuesday (`2022-04-26`), she developed **recurrent urinary symptoms over the weekend (`2022-04-30`–`05-01`)** suggestive of another UTI.
- This clinical recurrence correlates with high-burden bacteriuria (`>100,000 CFU/mL Morganella morganii`).
- **Clinical Urgency:** Even if lower urinary symptoms were partially confounded by bladder malignancy or post-TURBT mucosal healing, **untreated high-grade *M. morganii* bacteriuria immediately prior to myelosuppressive cisplatin/etoposide chemotherapy and recent urothelial instrumentation (TURBT)** carries a high risk of **febrile neutropenia and urosepsis** and warrants definitive antimicrobial eradication before Cycle 1.

### Cystitis vs. Pyelonephritis
- **Assessment:** Consistent with **complicated cystitis** (lower urinary tract infection in the setting of cystocele, incomplete bladder emptying, pessary use, recent TURBT, and bladder carcinoma).
- There is **no documentation of fever, chills, flank pain, costovertebral angle tenderness, or systemic sepsis** (most recent BP `2022-05-02` was 154/80 mmHg; temp `2022-04-17` was 97.01°F).
- **Action:** Perform a focused clinical reassessment (vital signs, screen for fever/flank pain, repeat UA with microscopy; obtain blood cultures if febrile) to confirm absence of upper tract involvement before finalizing outpatient management.

### Bladder Malignancy & Microbiologic Context
- Dysuria, urgency, and hematuria frequently overlap with post-TURBT healing and invasive small cell bladder carcinoma. However, the acute symptom relapse immediately following antibiotic cessation plus `>100,000 CFU/mL` of a new uropathogen indicates true infection.
- **Why *Morganella morganii* emerged:** *M. morganii* is **intrinsically resistant** to **nitrofurantoin**, **amoxicillin/amoxicillin-clavulanate**, and **1st/2nd-generation cephalosporins** (cefazolin, cephalexin), and possesses an **inducible chromosomal AmpC β-lactamase (`bla_DHA`)**. Recent courses of amoxicillin-clavulanate, cefazolin, nitrofurantoin, and cephalexin selected for this organism.

---

## 3. Antibiotic Recommendation & Rationale

### Immediate Prerequisites
1. **Review the Complete Antimicrobial Susceptibility Testing (AST) Panel:** The structured EHR `Observation/211381` does not display the full susceptibility table beyond the flagged MDR status and levofloxacin Intermediate result. Obtain and review the complete microbiology AST report (specifically checking **carbapenems [ertapenem, meropenem]**, **cefepime**, **piperacillin-tazobactam**, **aztreonam**, and **TMP-SMX**; request reflex testing if not yet performed).
2. **Verify Drug Allergies & Baseline Labs:** Confirm "No known drug allergies" directly with the patient and obtain a repeat **BMP (creatinine, K+, Mg)**, **CBC with differential**, and **body weight** prior to dosing.

### Recommended Regimen, Dose, & Duration
- **Preferred Definitive Therapy (Assuming Susceptibility on Full AST):**
  - **If an active, non-nephrotoxic oral susceptible ("S") agent is identified** on the full AST (e.g., **TMP-SMX DS 160-800 mg PO BID**, *only if* susceptible and with close monitoring—note prior TMP-SMX/trimethoprim exposure makes resistance likely): targeted oral therapy may be used.
  - **If MDR with no reliable oral susceptible ("S") options (preferred for reliable pre-chemotherapy eradication):**
    - **Ertapenem 1 g IV every 24 hours for 7 days** (assuming carbapenem susceptibility).
    - *Alternative IV option:* **Cefepime 1–2 g IV every 12 hours for 7 days** (stable against AmpC β-lactamase, assuming susceptibility).
    - **Avoid 3rd-generation cephalosporins** (e.g., ceftriaxone, ceftazidime) due to high risk of inducible AmpC derepression and treatment failure in *M. morganii*, even if initially reported susceptible in vitro.
    - **Why Ertapenem is preferred:** Once-daily administration facilitates outpatient infusion/OPAT prior to chemotherapy, provides reliable bactericidal coverage against MDR AmpC-producing *M. morganii*, and avoids nephrotoxicity, ototoxicity, neurotoxicity, and QTc prolongation.
- **Alternative Oral Regimen (Lower-Tract Cystitis ONLY, if IV therapy is declined/infeasible and no other oral "S" agent exists):**
  - **Levofloxacin 750 mg PO once daily for 7 days** (assuming CrCl ≥50 mL/min; adjust to 750 mg PO every 48 hours if CrCl 20–49 mL/min).
  - *Rationale & Caveats:* Because levofloxacin achieves high urinary concentrations (~80–87% renal excretion unchanged), high-dose (750 mg) therapy can sometimes overcome an **Intermediate (I)** MIC in **uncomplicated/lower-tract cystitis**. However, this carries a higher risk of clinical failure and significant toxicity risks in this specific patient (see Section 4) and should **not** be used if pyelonephritis or bacteremia is suspected.
- **Duration:** **7 days** for complicated cystitis. Extend to **10–14 days** only if upper tract involvement (pyelonephritis) or bacteremia is identified. Coordinate with Medical Oncology to ensure clinical response/completion prior to initiating cisplatin/etoposide.
- **Role of Chronic Suppressive Therapy:** **Not recommended.** Although the patient inquired about ongoing suppressive antibiotics during chemotherapy, chronic suppression in the setting of MDR *M. morganii* will drive pan-resistance and *Clostridioides difficile* infection. Instead:
  - Address modifiable anatomical/local risk factors: **urogynecology evaluation for pessary cleaning/removal**, **post-void residual (PVR) assessment** for urinary retention, **hydration**, and **continuation of local vaginal estrogen** (if cleared by oncology).
  - Reserve future antibiotics strictly for **symptomatic** UTI episodes guided by repeat cultures.

---

## 4. Drug Interactions & Toxicity Risks with Pending Cisplatin/Etoposide

| Agent / Class | Key Risks & Interactions with Pending Regimen (`Cisplatin + Etoposide`, `Dexamethasone`, `Ondansetron`, `Prochlorperazine`) | Clinical Guidance |
| :--- | :--- | :--- |
| **Aminoglycosides** (gentamicin, tobramycin, amikacin) | **Synergistic nephrotoxicity** and **irreversible ototoxicity** with **cisplatin**. | **Avoid** systemic aminoglycosides even if susceptible on AST. |
| **Fluoroquinolones** (levofloxacin) | 1. **Peripheral neuropathy** (additive with **cisplatin**; patient already has **baseline left foot neuropathy**).<br>2. **Tendinopathy / tendon rupture** (78-year-old female + concurrent **dexamethasone** ordered `2022-04-26` as chemo antiemetic).<br>3. **QTc prolongation** (history of PVCs, SVT, VT + concurrent **ondansetron** and **prochlorperazine**). | Avoid if a susceptible β-lactam (ertapenem/cefepime) is available. If used for lower UTI, monitor QTc and counsel on tendon/neuropathy symptoms. |
| **TMP-SMX** | 1. **Myelosuppression** (additive with **cisplatin/etoposide**).<br>2. **Hyperkalemia** and **pseudo-elevation of serum creatinine** (trimethoprim inhibits tubular Cr secretion, confounding pre-cisplatin renal assessment). | Use only if susceptible on AST and preferred over IV; monitor CBC, K+, and recognize Cr artifact. |
| **Ertapenem / Cefepime** | Minimal nephrotoxicity, no ototoxicity, no neuropathy, no QTc prolongation. Rare CNS toxicity (cefepime) if renal function declines without dose adjustment. | **Safest profile** alongside cisplatin/etoposide; verify baseline CrCl and adjust dose if eGFR declines. |

---

## 5. Summary Action Plan
1. **Verify full AST panel** for the `2022-05-04` *Morganella morganii* urine culture and **confirm drug allergies** directly with the patient.
2. **Assess clinically** for fever, flank pain, or systemic signs of pyelonephritis/sepsis; obtain **repeat BMP (Cr, K+, Mg), CBC with differential, UA with microscopy, and body weight**.
3. **Initiate targeted therapy** for **7 days**:
   - **Preferred:** **Ertapenem 1 g IV q24h × 7 days** (or **Cefepime 1–2 g IV q12h × 7 days** if susceptible).
   - **Oral alternative (if no other "S" oral agent and IV infeasible, cystitis only):** **Levofloxacin 750 mg PO daily × 7 days** (with close monitoring for neuropathy, tendinopathy, and QTc).
4. **Coordinate with Medical Oncology** to complete or establish clear clinical resolution of the UTI prior to Cycle 1 of **cisplatin/etoposide**.
5. **Defer chronic suppressive antibiotics**; refer to **Urogynecology** for pessary evaluation and post-void residual assessment to reduce recurrence risk.