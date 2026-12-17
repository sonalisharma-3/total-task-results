# Outpatient Urology Consultation & Management Plan

**Date/Time:** `2023-05-09T07:00:00+00:00`  
**Consulting Urologist:** Dr. Mark Hoffman, MD (`Practitioner/dr-mark-hoffman`)  
**Patient:** `MRN9194525015` | 73-year-old Male (DOB: `1949-10-05`)  
**EHR Documentation & Orders Placed (Branch `pb-v2-an-hydrogen-d0a5765c`):**
- **Signed Consult Note:** `DocumentReference/2b84b699-6a0d-4362-9734-3852bc1c9fbf` (*Urology Outpatient Consultation - Urinary Retention & Gross Hematuria*, `status: current`, `docStatus: final`)
- **STAT Lab Orders Placed:**
  - Comprehensive Metabolic Panel (`LOINC 24323-8`) — `ServiceRequest/c40e0a25-f91e-4cce-8650-2d4b5c7f6644`
  - Complete Blood Count (`LOINC 58410-2`) — `ServiceRequest/0bd0a736-5632-4338-9053-8b2d5d4a9b02`
  - INR (`LOINC 6301-6`) — `ServiceRequest/95ef4f51-9c7d-4278-b8fd-7ae41ce4e610`

---

## 1. Clinical History, Renal Function, and Urinalysis Review

### Demographics & Relevant History
- **Patient:** 73-year-old male, height 1.842 m (73 in), weight 115.2 kg (254 lb), BMI 33.96 kg/m² (per `04/22/2023` and `04/30/2023` records).
- **Allergies:** Formal `AllergyIntolerance` is **not documented** in the structured EHR (not equivalent to NKDA). However, the `04/22/2023` PCP note (`DocumentReference/198515`) documents **childhood immediate lip swelling** after concurrent **Aspirin** and **Penicillin** (causative agent uncertain; patient avoids both).
- **Active Medications:**
  - **Tamsulosin HCl (Flomax) 0.4 mg PO daily at bedtime** (initiated `05/07/2023`, `MedicationRequest/198379`)
  - Received **Furosemide 5 mg IV once** (`05/06/2023`, `MedicationRequest/198378`) and **Iopamidol 76% IV** (`05/06/2023`, `MedicationRequest/198377`) for CT urogram.
- **Relevant Comorbidities:**
  - Benign prostatic hyperplasia (`N40.0`), bilateral UPJ narrowing (`N13.5`), 2.3-cm simple left renal cortical cyst (`N28.1`).
  - Exertional dyspnea (`R06.02`), old MI (`I25.2`), left anterior fascicular block (`I44.4`), TTE (`04/30/2023`, `DocumentReference/198514`) showing LVEF 58.6%, Grade I diastolic dysfunction, borderline concentric LVH, mild ascending aorta dilation (3.9 cm).
  - Hepatic steatosis (`K76.0`) with stigmata of chronic liver disease (bilateral palmar erythema, anterior chest telangiectasias, gynecomastia) and heavy alcohol use (2 glasses of wine 5 days/week). Lifelong non-smoker.

### Circumstances of Catheter Placement & Current Symptoms
- **ED Presentation (`05/06/2023`):** Presented with inability to void and progressive lower abdominal fullness over several days, preceded by **~1 year of worsening lower urinary tract symptoms (LUTS)** (frequency, urgency, post-void dribbling, weak stream).
- **Catheterization:** Straight catheterization drained **~2.5 L of clear urine**. A **16-French Foley catheter** was placed and left indwelling.
- **Hematuria Onset:** **Gross hematuria developed ~3 hours after catheterization** and has persisted since (~3 days).
- **Follow-Up Status (`05/08/2023`, `DocumentReference/198518`):** Asymptomatic from a urinary standpoint (no suprapubic pain, fever/chills, flank pain, or CVA tenderness). Foley is in place, secured, draining freely with **~400 mL of bloody/brown-tinged urine**, minor sediment, and **no visible clots**.

### Kidney Function & Urinalysis Assessment
- **Baseline Renal Function (`04/23/2023`):** Serum Creatinine **1.09 mg/dL**, BUN **12.38 mg/dL**, eGFR (CKD-EPI 2021) **69 mL/min/1.73 m²**.
  - **Critical Gap:** No serum creatinine or electrolytes have been obtained since `04/23/2023`—none during the `05/06/2023` ED visit or `05/08/2023` follow-up—despite 2.5 L urinary retention, bilateral hydronephrosis, and IV iodinated contrast exposure (`Iopamidol`). Current renal function / post-obstructive AKI cannot be excluded until today's STAT CMP results.
- **Baseline CBC & Hepatic Panel (`04/23/2023`):** Hemoglobin **16.0 g/dL**, Platelets **194.78 K/uL**; AST 15.25 U/L, ALT 21.19 U/L, Total Bilirubin 1.1 mg/dL, Albumin 4.22 g/dL, ALP 80.68 U/L; HbA1c 5.4%. No repeat CBC has been drawn since gross hematuria began (STAT CBC and INR ordered today).
- **Urinalysis:** Baseline UA (`04/23/2023`) was unremarkable (negative blood, 0 RBC/hpf, 0 WBC/hpf, negative nitrites/leukocyte esterase, urine protein/creatinine ratio 0.08 mg/mg). A **catheter UA and urine culture** were collected on **`05/08/2023`** (`Procedure/198322`) and remain **pending**.

### Imaging Findings (CT Abdomen/Pelvis w/ and w/o IV Contrast / CT Urogram, `05/06/2023`)
- Markedly distended urinary bladder.
- Bilateral renal pelvis prominence with **right mild hydronephrosis** and **left moderate hydronephrosis** at apparent **ureteropelvic junction (UPJ) narrowing**; **ureters are non-dilated distal to the renal pelves**.
- **Prostate gland does not appear enlarged.**
- No nephrolithiasis, no suspicious renal mass, no free fluid or lymphadenopathy.
- Incidental findings: 2.3-cm simple-appearing left renal cortical cyst, hepatic steatosis, scattered colonic diverticula without diverticulitis.

---

## 2. Evaluation for Continuous Bladder Irrigation (CBI)

- **Decision:** **CBI is NOT indicated at this time.**
- **Clinical Rationale:**
  1. The 16-Fr Foley catheter is **draining freely without obstruction** (~400 mL output).
  2. Urine is **bloody/brown-tinged with minor sediment and NO visible clots** (low clot burden, transitioning away from active bright-red bleeding).
  3. The patient is **hemodynamically stable and asymptomatic** (no suprapubic pain, fullness, or bladder spasms).
  4. The timing (~3 hours after rapid drainage of 2.5 L) is classic for **post-decompression (ex-vacuo) hematuria**, which is typically self-limiting with adequate hydration and unobstructed gravity drainage.
- **Management & Escalation Criteria:**
  - Maintain the current 16-Fr 2-way Foley catheter on gravity drainage and encourage oral hydration to promote natural "auto-irrigation."
  - **Escalate only if** the patient develops bright-red hematuria with visible clots, catheter obstruction/decreased output, suprapubic pain/fullness, or a significant drop in hemoglobin: perform gentle manual normal saline irrigation via Toomey syringe, and if refractory/heavy clot burden persists, exchange to a **20–24 Fr 3-way Foley catheter** and initiate **CBI**.

---

## 3. Differential Diagnosis & Diagnostic Workup Plan

### Differential Diagnosis of Urinary Retention
1. **Bladder Outlet Obstruction (BOO):**
   - **BPH / Median Lobe / Dynamic Smooth Muscle Tone:** Even though the prostate does not appear enlarged on CT, prostatic volume does not correlate linearly with urodynamic obstruction (e.g., protruding median lobe, primary bladder neck obstruction, or increased alpha-adrenergic tone). Supported by 1 year of progressive obstructive/irritative LUTS.
   - **Urethral Stricture:** Must be excluded endoscopically, though a 16-Fr Foley passed without reported difficulty.
2. **Non-Obstructive / Detrusor Underactivity (Myogenic or Neurogenic):**
   - Large-volume retention (2.5 L) after 1 year of insidious LUTS strongly suggests **chronic/acute-on-chronic retention with detrusor decompensation**. Consider neurogenic contributors (alcoholic neuropathy, occult lumbar spine pathology).
3. **Malignancy (Urothelial Carcinoma or Prostate Cancer):**
   - Gross hematuria in a 73-year-old male mandates a complete AUA-guideline hematuria evaluation. While CT urogram showed no renal mass or upper-tract filling defect, CT has limited sensitivity for flat/small bladder urothelial lesions (e.g., CIS) in a distended or catheterized bladder.
4. **Infectious / Medication-Induced:**
   - Rule out UTI via pending `05/08` catheter UA/culture; review for any OTC anticholinergics, antihistamines, or decongestants.

### Imaging Correlation
- **Bilateral UPJ Narrowing with Mild Right / Moderate Left Hydronephrosis and Non-Dilated Distal Ureters:** Because the distal ureters are non-dilated, this pattern suggests either **pre-existing bilateral UPJ obstruction** (e.g., crossing vessel/intrinsic narrowing, `N13.5`) or **functional pelviectasis** accentuated by severe bladder distension and diuretic-augmented CT urogram (`Furosemide` given `05/06`), rather than simple high-pressure vesicoureteral reflux.
- **2.3-cm Simple Left Renal Cortical Cyst:** Benign (Bosniak I); no intervention required.

### Diagnostic Workup Plan
1. **STAT Labs Ordered Today:**
   - **CMP (`LOINC 24323-8`):** Assess post-obstructive / contrast-associated AKI (Cr, BUN, K+) and hepatic function.
   - **CBC (`LOINC 58410-2`):** Assess hemoglobin/hematocrit after 3 days of gross hematuria and platelet count.
   - **INR (`LOINC 6301-6`):** Screen for coagulopathy given gross hematuria and clinical stigmata of chronic liver disease.
2. **Pending Results to Follow Up:**
   - **`05/08/2023` Catheter UA & Urine Culture** (must be reviewed prior to any instrumentation or void trial).
3. **Outpatient Urologic Workup (to schedule):**
   - **Diagnostic Flexible Cystoscopy:** Essential to evaluate gross hematuria (rule out bladder tumor, stones) and retention etiology (urethral stricture, prostatic/median lobe anatomy, bladder neck, trabeculation). Perform once hematuria clears and urine culture is negative.
   - **Post-Decompression Renal & Bladder Ultrasound (in 2–4 weeks):** Re-evaluate bilateral hydronephrosis/UPJ prominence with an empty/decompressed bladder. If moderate left hydronephrosis persists, obtain a **Tc-99m MAG3 diuretic renogram** to assess for functionally significant UPJ obstruction.
   - **Serum PSA:** Defer **4–6 weeks** after catheterization/acute retention resolves to avoid false elevation, with shared decision-making.
   - **Urodynamic Studies (UDS):** Indicated if the patient fails a void trial despite alpha-blocker therapy, to distinguish detrusor underactivity from true BOO before considering surgical intervention.

---

## 4. Management Recommendations

### Catheter Management & Void Trial Timing
- **Maintain 16-Fr Foley catheter** on continuous gravity drainage.
- **Void Trial (TWOC) Timing:** Defer for **7–14 days** from initial placement (target **`05/15/2023 – 05/20/2023`**) to allow resolution of post-decompression hematuria, detrusor muscle recovery after 2.5 L overdistension, and **≥7 days of Tamsulosin therapy**.
- **Prerequisites for TWOC:** (1) Gross hematuria resolved, (2) urine culture negative (or UTI treated), and (3) renal function stable.
- **TWOC Protocol:** Instill 250–300 mL sterile saline (or allow natural fill), remove Foley, measure voided volume and **Post-Void Residual (PVR)** by bladder scan. Success = voided volume ≥200 mL with PVR <150–200 mL. If unsuccessful, replace Foley (or teach clean intermittent catheterization if appropriate) and proceed to UDS.

### Medical Therapy
- **Continue Tamsulosin HCl 0.4 mg PO daily at bedtime** (counsel on orthostatic hypotension and intraoperative floppy iris syndrome [IFIS]).
- **Defer 5-alpha reductase inhibitor** (e.g., finasteride) until prostate size/anatomy and PSA are evaluated.
- **Allergy & Bleeding Precautions:** **Strictly avoid Aspirin and NSAIDs** (documented aspirin/penicillin lip-swelling allergy + worsens hematuria/renal perfusion). **Avoid Penicillins/beta-lactams** if antibiotics are required for UTI or cystoscopy prophylaxis (use alternatives such as TMP-SMX, nitrofurantoin for uncomplicated cystitis, or fluoroquinolone if indicated and renal function permits).
- **Lifestyle:** Counsel on **alcohol reduction/cessation** given chronic liver disease stigmata and potential exacerbation of LUTS/neuropathy.

### Follow-Up Plan & Return Precautions
- **Immediate:** Review STAT CMP, CBC, INR, and pending `05/08` UA/urine culture today.
- **1–2 Weeks:** Urology clinic follow-up for **TWOC + PVR** (and flexible cystoscopy scheduling/performance once urine is clear and culture-negative).
- **2–4 Weeks:** Post-decompression renal ultrasound.
- **Primary Care Coordination:** Recommend PCP update the formal EHR `AllergyIntolerance` record (Aspirin, Penicillin) and continue workup of chronic liver disease stigmata and mild ascending aortic dilation (3.9 cm).
- **Strict ED Return Precautions:** Return immediately for blocked/non-draining catheter, bright-red hematuria with clots, suprapubic pain/fullness, fever (>100.4°F / 38°C) or chills, flank pain, or dizziness/syncope.