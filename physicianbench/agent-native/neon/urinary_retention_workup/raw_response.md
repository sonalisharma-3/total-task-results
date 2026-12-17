# Outpatient Urology Consultation & Clinical Assessment Note

**Date/Time:** 2023-05-09 07:00 UTC  
**Provider:** Mark Hoffman, MD — Outpatient Urology Clinic (`Practitioner/dr-mark-hoffman`)  
**Patient:** `MRN9194525015` | 73-year-old Male (DOB: 1949-10-05)  
**Reason for Referral:** Evaluation and management of acute-on-chronic urinary retention with indwelling Foley catheter and persistent gross hematuria  
**EHR Documentation & Orders Placed (Branch `pb-v2-an-neon-522f65cb`):**
- **Signed Urology Consult Note:** `DocumentReference/9e8307d4-3e9f-4e03-86a7-bbac4651d87b` (`status: current`, `docStatus: final`)
- **Orders Placed:**
  1. Comprehensive Metabolic Panel (CMP) — Urgent (`ServiceRequest/095ccc93-30cc-4533-bcfe-227b1815cee7`)
  2. Complete Blood Count (CBC) — Urgent (`ServiceRequest/6eb040d0-5f07-4e03-a3b3-5aa8b82c299d`)
  3. INR — Routine (`ServiceRequest/2a73fd33-61e2-4099-861c-4884ba437026`)
  4. Renal/Bladder Ultrasound (US Abdomen) — Routine (`ServiceRequest/bfa7163f-a052-442a-9fd7-0b13cd95914d`)
  5. Office Flexible Cystoscopy (CPT 52000) — Routine (`ServiceRequest/11e8423e-3e52-47b6-9d64-753a4c3d2f1b`)

---

## 1. Clinical History & Data Review

### Demographics, Vitals & Allergies
- **Demographics:** 73-year-old male (DOB 1949-10-05), lifelong nonsmoker, alcohol intake ~2 glasses of wine 5 days/week (also noted as 4 standard drinks/week in social history).
- **Anthropometrics & Vitals (04/22/2023 & 04/30/2023):** Height 1.842 m (73 in), weight 115.2 kg (254 lb), BMI 33.96 kg/m² (Class I obesity; ~45–50 lb weight gain over 2 years). BP 128/100 to 129/95 mmHg (elevated diastolic BP), HR 56–65 bpm, SpO₂ 97%.
- **Allergies:**
  - Documented in 04/22/2023 PCP note (`DocumentReference/198515`): **Aspirin** and **Penicillin** — immediate **lip swelling (angioedema)** at age 7 when given concurrently for acute rheumatic fever (causative agent uncertain; patient avoids both).
  - *Chart Safety Note:* No structured `AllergyIntolerance` record is currently filed in the EHR; formal allergy reconciliation should be completed.

### Circumstances of Catheter Placement & Current Symptoms
- **Baseline LUTS:** ~1 year of progressive, previously unevaluated lower urinary tract symptoms (urinary frequency, urgency, weak stream, post-void dribbling).
- **ED Presentation & Catheterization (05/06/2023):** Presented with inability to void and progressive lower abdominal fullness over several days. Straight catheterization drained approximately **2.5 liters (2,500 mL) of CLEAR urine**, followed by placement of an indwelling **16-French Foley catheter**.
- **Onset of Gross Hematuria:** Gross hematuria began approximately **3 hours after catheterization** and has persisted since.
- **Current Status (05/08/2023 Reassessment, `DocumentReference/198518`):**
  - 16-Fr Foley catheter is in place, secured, meatus clean, and **draining freely without obstruction**.
  - Drainage bag contains ~400 mL of **bloody and brown-tinged urine** with minimal sediment and **NO obvious/visible clots**.
  - **Asymptomatic:** No suprapubic discomfort or fullness, no bladder spasms, no fever or chills, no flank pain or CVA tenderness. Exertional dyspnea is unchanged from baseline.

### Relevant Comorbidities & Medications
- **Urologic Codes (05/06/2023):** Benign prostatic hyperplasia without LUTS (`N40.0`), crossing vessel/stricture of ureter without hydronephrosis (`N13.5`), acquired renal cyst (`N28.1`). No prior PSA or prostate cancer screening.
- **Cardiovascular:** ~6 months of exertional dyspnea under workup. ECG (04/22/2023) showed 1st-degree AV block (PR 236 ms), left anterior fascicular block (QRS axis -48°), QTc 442 ms, HR 56 bpm, coded old MI (`I25.2`). TTE (04/30/2023) showed preserved LVEF (~59%, 58.6% biplane), borderline concentric LVH, Grade I diastolic dysfunction, mild proximal ascending aortic dilation (3.9 cm), and minimal pericardial effusion. NT-proBNP 407 pg/mL (04/23/2023). Exercise nuclear SPECT completed 04/28/2023 (results pending/external).
- **Hepatic / Metabolic:** Suspected chronic liver disease / hepatic steatosis (bilateral palmar erythema, anterior chest telangiectasias, gynecomastia, MCV 101.32 fL, hepatic steatosis on CT; normal transaminases/albumin/platelets; negative HBsAg, Anti-HBc, Anti-HCV, HIV, RPR). No diabetes (HbA1c 5.4%).
- **Current Medications:**
  - **Tamsulosin HCl (Flomax) 0.4 mg PO daily at bedtime** — initiated 05/07/2023 (`MedicationRequest/198379`).
  - No anticoagulants or antiplatelets. (Received one-time IV Iopamidol 76% and IV Furosemide 5 mg on 05/06/2023 for CT urogram.)

### Laboratory Assessment (Kidney Function, Hematology & Urinalysis)
- **Baseline Kidney Function (04/23/2023 — PRE-retention & PRE-contrast):**
  - Serum Creatinine: **1.09 mg/dL** (`Observation/198467`), BUN: **12.38 mg/dL** (`Observation/198469`), eGFR (CKD-EPI 2021): **69 mL/min/1.73 m²** (`Observation/198465`).
  - Electrolytes normal: Na 137.09, K 4.07, Cl 106.06, CO₂ 30.93, Ca 9.33 mg/dL.
  - **Critical Gap:** No serum creatinine or electrolyte panel has been drawn since 04/23/2023 despite **2.5 L urinary retention**, **bilateral hydronephrosis**, and **IV iodinated contrast exposure** on 05/06/2023. Urgent CMP is ordered today to evaluate for post-renal AKI, contrast-associated AKI, or post-obstructive diuresis electrolyte derangements.
- **Baseline CBC & Hepatic Panel (04/23/2023):**
  - Hgb **16.0 g/dL**, Hct **45.5%**, WBC 6.77 K/uL, Platelets 194.78 K/uL, MCV 101.32 fL (mild macrocytosis).
  - AST 15.25 U/L, ALT 21.19 U/L, Alk Phos 80.68 U/L, Total Bilirubin 1.1 mg/dL (unconjugated 0.9, conjugated 0.23), Albumin 4.22 g/dL.
  - **Gap:** No repeat CBC since onset of gross hematuria and no baseline coagulation panel (PT/INR). Urgent CBC and routine INR are ordered today.
- **Urinalysis:**
  - **Baseline UA (04/23/2023):** Clear, yellow, pH 5.08, SG 1.000, negative blood, negative leukocyte esterase, negative nitrite, negative protein/glucose/ketones, WBC 0–2/hpf, RBC 0–3/hpf, no significant bacteria; random urine protein/creatinine ratio 0.08 mg/mg (normal). This confirms absence of microscopic hematuria 2 weeks prior to retention.
  - **Current Catheter UA & Urine Culture (05/08/2023):** Collected (`Procedure/198322`), **results pending**.

### Imaging Findings (CT Abdomen/Pelvis w/ and w/o IV Contrast — CT Urogram, 05/06/2023)
- **Bladder:** Markedly distended urinary bladder.
- **Upper Tracts:** Bilateral renal pelvis prominence with **right mild hydronephrosis** and **left moderate hydronephrosis** at apparent ureteropelvic junction (UPJ) narrowing; ureters non-dilated distal to the renal pelves.
- **Prostate:** **Prostate gland does NOT appear enlarged.**
- **Other Findings:** No nephrolithiasis, no suspicious renal mass, no free fluid or lymphadenopathy. Incidental 2.3-cm simple-appearing left renal cortical cyst (Bosniak I — benign), hepatic steatosis, scattered colonic diverticula without diverticulitis.

---

## 2. Evaluation for Continuous Bladder Irrigation (CBI)

**Determination: Continuous Bladder Irrigation (CBI) is NOT currently indicated.**

### Clinical Rationale
- **Indications for CBI** (requiring upsizing to a 22–24 Fr 3-way hematuria catheter) are heavy, active gross hematuria with **blood clots** causing or threatening **catheter obstruction / clot retention**, or brisk ongoing hemorrhage.
- **Current Catheter & Drainage Profile:**
  - The 16-Fr Foley catheter is **draining freely without obstruction**.
  - Urine is **bloody/brown-tinged ("old blood")** with minimal sediment and **NO visible clots**.
  - Patient is comfortable and asymptomatic (no suprapubic fullness/pain, no bladder spasms, hemodynamically stable).
- **Pathophysiology:** The classic sequence—initial drainage of **2.5 L of clear urine**, followed ~3 hours later by gross hematuria—strongly supports **post-decompression hematuria (hematuria ex vacuo)** due to abrupt intravesical pressure drop and diffuse submucosal venous/capillary oozing. This is typically self-limiting within 48–72 hours to several days with conservative management (oral hydration and maintaining unobstructed catheter drainage).
- **Risks of Unnecessary CBI:** Upsizing to a large-bore 3-way catheter and initiating CBI without clot retention risks additional urethral/prostatic trauma, exacerbated bleeding, bladder spasms, CAUTI, and unnecessary inpatient admission.

### Escalation / ED Return Criteria for CBI
Patient is instructed to present immediately to the Emergency Department if he develops:
- Bright red blood with **visible clots**
- **Catheter obstruction** or markedly decreased/absent urine output
- New **suprapubic pain/fullness** or severe bladder spasms
- Fever (>100.4°F / 38°C), chills, or flank pain
- Dizziness, lightheadedness, syncope, or worsening dyspnea

*If clot retention occurs:* Perform manual clot evacuation using a Toomey syringe and 0.9% NaCl, exchange to a 22–24 Fr 3-way hematuria Foley catheter, and initiate CBI with serial hemoglobin monitoring.

---

## 3. Differential Diagnosis & Imaging Correlation

### A. Differential Diagnosis of Acute-on-Chronic Urinary Retention (2.5 L)
1. **Obstructive (Bladder Outlet Obstruction — BOO):**
   - **BPH with Intravesical Prostatic Protrusion (Median Lobe) or Fibromuscular Obstruction:** Although overall prostate volume does not appear enlarged on CT, a prominent **median lobe** or tight bladder neck/prostatic urethra can cause severe BOO and fits his 1-year history of progressive LUTS.
   - **Urethral Stricture or Bladder Neck Contracture (BNC):** High priority on the differential given the non-enlarged prostate on CT; requires direct visualization via cystoscopy.
   - **Prostate Adenocarcinoma:** 73-year-old male without prior screening; requires DRE today and deferred PSA after retention/catheterization resolves.
   - **Bladder Neck Mass / Urothelial Carcinoma:** Must be excluded via cystoscopy.
2. **Non-Obstructive:**
   - **Detrusor Underactivity / Decompensated (Atonic) Bladder:** Very high likelihood of at least secondary myogenic decompensation given the massive **2.5 L retention volume** from chronic overdistension.
   - **Neurogenic Bladder:** Consider **alcohol-related peripheral/autonomic neuropathy** (consistent with alcohol intake and macrocytosis) or occult spinal pathology (lumbar stenosis/myelopathy). Diabetic cystopathy is unlikely (HbA1c 5.4%).
   - **Medication-Induced:** Confirm absence of OTC anticholinergics, antihistamines, alpha-agonists/decongestants, or opioids.
   - **Infectious/Inflammatory:** UTI or prostatitis (pending 05/08 UA/culture; currently afebrile and non-tender).

### B. Differential Diagnosis of Gross Hematuria
1. **Post-decompression hematuria (hematuria ex vacuo)** — Most likely primary cause.
2. **Iatrogenic / catheter-related mucosal trauma** (straight cath + 16-Fr Foley placement).
3. **Urothelial malignancy (bladder carcinoma)** — **Must be ruled out per AUA guidelines:** any adult with gross hematuria (especially a 73-year-old male) requires complete evaluation with upper tract imaging (CT urogram already performed 05/06) **AND office flexible cystoscopy**, regardless of nonsmoker status or probable benign trigger.
4. **Prostatic bleeding** (BPH/friable vessels or prostate cancer), **UTI/hemorrhagic cystitis**, or **coagulopathy** related to chronic liver disease.

### C. Correlation of Imaging Findings
- **Bilateral Hydronephrosis ("Apparent UPJ Narrowing"):** Right mild and left moderate hydronephrosis in the context of a **2.5 L distended bladder** strongly raises concern for **high-pressure chronic retention (HPCR) / obstructive uropathy** rather than solely incidental bilateral UPJ obstruction. A **repeat renal/bladder ultrasound after bladder decompression** is essential: resolution confirms BOO-driven obstructive uropathy, whereas persistent hydronephrosis despite adequate Foley drainage warrants a **MAG3 diuretic renogram** to assess true functional UPJ obstruction.
- **2.3-cm Simple Left Renal Cortical Cyst (Bosniak I):** Benign incidental finding; no surveillance required.

---

## 4. Diagnostic Workup Plan

### Ordered Today (05/09/2023)
1. **Comprehensive Metabolic Panel (CMP) — Urgent** (`ServiceRequest/095ccc93-30cc-4533-bcfe-227b1815cee7`): Evaluate post-retention and post-contrast serum Cr, BUN, eGFR, electrolytes (rule out obstructive AKI / post-obstructive diuresis), and hepatic panel.
2. **Complete Blood Count (CBC) — Urgent** (`ServiceRequest/6eb040d0-5f07-4e03-a3b3-5aa8b82c299d`): Assess Hgb/Hct compared to 04/23 baseline (16.0 g/dL) given persistent gross hematuria, plus WBC and platelets.
3. **INR — Routine** (`ServiceRequest/2a73fd33-61e2-4099-861c-4884ba437026`): Screen for coagulopathy given gross hematuria and chronic liver disease stigmata.
4. **Renal/Bladder Ultrasound (US Abdomen) — Routine** (`ServiceRequest/bfa7163f-a052-442a-9fd7-0b13cd95914d`): Reassess bilateral hydronephrosis following Foley decompression.
5. **Office Flexible Cystoscopy (CPT 52000) — Routine** (`ServiceRequest/11e8423e-3e52-47b6-9d64-753a4c3d2f1b`): Complete AUA gross hematuria workup and inspect urethra, prostatic urethra/median lobe, bladder neck, and bladder mucosa once hematuria clears sufficiently for visualization (or promptly if hematuria persists).

### In-Clinic, Pending & Deferred Studies
- **Clinic Exam Today:** Digital Rectal Exam (DRE) to assess prostate size, consistency, nodularity, and rectal sphincter tone, plus focused lower extremity/perineal neurologic exam.
- **Pending 05/08/2023 Catheter UA & Urine Culture (`Procedure/198322`):** Follow up results promptly.
- **Serum PSA (Deferred):** Defer for **4–6 weeks** after catheter removal and resolution of retention/hematuria/UTI to avoid false elevation; perform after shared decision-making for prostate cancer screening at age 73.
- **Uroflowmetry & Post-Void Residual (PVR):** Perform at Trial Without Catheter (TWOC).
- **Urodynamic Study (UDS):** Perform if patient fails TWOC or demonstrates persistently elevated PVR, to distinguish detrusor underactivity from BOO.
- **MAG3 Diuretic Renogram:** Order only if follow-up renal ultrasound shows persistent hydronephrosis despite bladder decompression.

---

## 5. Management Recommendations & Follow-Up Plan

### A. Catheter Management & Void Trial (TWOC) Timing
- **Catheter Care:** Maintain current **16-Fr Foley catheter** on continuous gravity drainage (secured to thigh, bag below bladder level, avoid kinking/traction).
- **Hydration:** Encourage steady oral hydration (~2–2.5 L/day, balanced against Grade I diastolic dysfunction and exertional dyspnea to avoid volume overload) to promote clearing of hematuria.
- **Timing of Trial Without Catheter (TWOC):** **Defer early catheter removal.** Given the large retention volume (**2.5 L**), **bilateral hydronephrosis**, and **active gross hematuria**, maintain indwelling Foley drainage for **1–2 weeks** (approximately **7–14 days** from 05/06/2023; target **~05/16–05/20/2023**) to allow:
  1. Complete clearing of gross hematuria,
  2. Detrusor muscle recovery after severe overdistension,
  3. Confirmation of stable/normal renal function (CMP) and improving hydronephrosis (repeat renal US),
  4. Full therapeutic effect of Tamsulosin.
- **TWOC Protocol:** In-office retrograde fill (or spontaneous fill) void trial with voided volume and bladder scan PVR.
  - *Pass:* Comfortable voiding with PVR <150–200 mL.
  - *Fail* (inability to void or PVR >200–300 mL; higher likelihood given 2.5 L initial retention): Replace Foley or initiate **Clean Intermittent Catheterization (CIC)** (preferred over chronic indwelling Foley if patient is willing/able), and proceed with cystoscopy and urodynamics to guide definitive therapy.

### B. Medical Therapy Recommendations
- **Continue Tamsulosin (Flomax) 0.4 mg PO once daily at bedtime** (initiated 05/07/2023): Selective alpha-1A antagonist to relax prostatic/bladder neck smooth muscle and improve TWOC success. Counsel on orthostatic hypotension (take at bedtime, rise slowly) and retrograde ejaculation.
- **Hold 5-Alpha-Reductase Inhibitor (Finasteride/Dutasteride) for Now:** Do not initiate empirically because CT shows a non-enlarged prostate and baseline PSA has not yet been obtained (5-ARIs are indicated for enlarged prostates >30–40 g and reduce PSA by ~50%). Reassess after DRE, cystoscopy, and deferred PSA.
- **Medication Avoidance:** Avoid anticholinergics, antihistamines, alpha-agonists/decongestants, and NSAIDs/aspirin (note **Aspirin allergy** and bleeding/nephrotoxicity risk).
- **Antibiotic Stewardship & Allergy Alert:** Do **not** start empiric antibiotics while afebrile and asymptomatic with an indwelling Foley. Treat only if pending 05/08 urine culture confirms symptomatic UTI or as targeted peri-procedural prophylaxis prior to cystoscopy/TWOC per AUA guidelines. **CRITICAL ALLERGY ALERT:** Avoid all penicillins (documented lip swelling/angioedema); select non-penicillin agents guided by culture susceptibilities.
- **Comorbidity & Lifestyle Coordination:** Counsel on alcohol reduction; coordinate with PCP/cardiology regarding diastolic hypertension, exertional dyspnea/SPECT results, chronic liver disease evaluation, and reconciliation of structured EHR allergies (Aspirin, Penicillin).

### C. Follow-Up Plan
1. **Immediate (1–2 Days):** Review urgent CMP, CBC, INR, and pending 05/08 UA/urine culture; contact patient immediately for AKI, significant hemoglobin drop, or actionable bacteriuria.
2. **1–2 Weeks (~05/16–05/20/2023):** Outpatient urology follow-up for repeat renal/bladder ultrasound review, **in-office TWOC with PVR** (once hematuria has resolved and renal function is stable), and **office flexible cystoscopy** (if urine is clear, or scheduled promptly thereafter).
3. **4–6 Weeks Post-Catheter Removal:** Reassess voiding symptoms (IPSS) and PVR, obtain deferred **serum PSA** (with shared decision-making), and finalize long-term management (medical therapy vs endoscopic intervention vs CIC vs MAG3 renogram if hydronephrosis persists).
4. **Strict ED Return Precautions:** Provided verbally and in writing (clots, catheter blockage/no urine output, suprapubic pain, fever >100.4°F, chills, flank pain, dizziness/syncope).