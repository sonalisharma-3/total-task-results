# Oncology Consultation Note: Prostate Cancer Risk Assessment for Pre-Transplant Clearance

- **Date/Time:** 2022-12-17T05:32:00+00:00
- **Author:** Dr. Oliver Owens, MD (Practitioner ID: `dr-oliver-owens`), Medical Oncology
- **Patient:** `MRN7010379415` | 59-year-old male (DOB: 1963-09-26)
- **EHR Documentation:** Signed Oncology Consult Note (`DocumentReference/aa03b70e-af6f-4e29-a542-54daf70284d1`, `docStatus: final`, branch `pb-v2-an-neon-c5884e06`)
- **Reason for Consultation:** Review of newly flagged elevated PSA (**5.5 ng/mL**) obtained during pre-transplant malignancy screening for combined simultaneous heart–kidney transplantation.

---

## 1. Summary of Retrieved Clinical Data

### A. Clinical & Pre-Transplant Context
- **Transplant Indication:** Active evaluation for **combined simultaneous heart–kidney transplantation** (`Z01.818`).
- **Cardiovascular History:**
  - Severe ischemic cardiomyopathy with advanced HFrEF (latest echocardiogram **LVEF 22%**, Stage III diastolic dysfunction, severely enlarged LV cavity, 2+ tricuspid regurgitation).
  - Multivessel CAD status post 4-vessel CABG (12/29/2017: LIMA-LAD, SVG-D2, SVG-OM, SVG-rPDA; grafts patent on 04/29/2021 angiography).
  - **AICD implanted on 10/29/2013** (critical safety consideration prior to any MRI).
  - Markedly elevated **NT-proBNP: 46,593 pg/mL** (12/15/2022); baseline hypotension (**BP 78/50–80/52 mmHg**) and bradycardia (**HR 47 bpm** on amiodarone 200 mg daily).
  - Prior transient ischemic attack (09/29/2021).
  - Declining functional capacity (KCCQ-12 Overall Summary Score 41.69); the heart failure team explicitly supports expediting transplant evaluation due to risk of further clinical deterioration.
- **Renal History:**
  - **End-stage renal disease (ESRD, `N18.6`)** on maintenance nocturnal in-center hemodialysis since 06/04/2014 (6 hours Tue/Thu/Sat + 2 hours Mon; **documented anuric**).
  - Latest renal panel (12/15/2022): Creatinine **7.1 mg/dL**, BUN **23.28 mg/dL**, **eGFR 8 mL/min/1.73 m²**.
  - *Note on urinary symptoms:* "Nocturia" (`R35.1`) is listed on the coded problem list (09/01/2022 and 12/14/2022), which conflicts with documented anuria in the 12/14/2022 nephrology transplant note; lower urinary tract symptoms (LUTS) should be clarified directly with the patient.
- **Other Pre-Transplant Findings & Malignancy Screening:**
  - **Urology Referral Already Initiated:** An **E-consult to Urology** was placed on 12/16/2022 (`Procedure/170767`, CPT `ECON118`) for elevated PSA (`R97.20`).
  - **Infectious Disease Clearance Pending:** Positive QuantiFERON-TB Gold (12/16/2022) and positive treponemal screen/TPPA with negative RPR (12/16/2022); e-consult to Infectious Disease placed 12/16/2022 (`Procedure/170769`). Prior HCV genotype 1a achieved sustained virologic response (SVR) on 11/03/2016; quantitative HCV RNA PCR ordered 12/16/2022.
  - **Prior Colonoscopy Screening:** 11/29/2014 (multiple tubular adenomas removed) and 08/29/2020 (two benign-appearing polyps removed).
  - **Current Medications:** Amiodarone 200 mg daily, Aspirin 81 mg daily, Atorvastatin 40 mg daily, Sodium zirconium cyclosilicate (Lokelma) 10 g QOD, Renal vitamin B complex (Nephlex). **Not taking 5-alpha-reductase inhibitors** (e.g., finasteride or dutasteride), which would otherwise suppress PSA by ~50%.
  - **Allergies:** Narrative nephrology note (12/14/2022, `DocumentReference/171327`) documents "No known drug allergies," though no structured `AllergyIntolerance` record exists in the EHR (should be formally reconciled).
  - **Other Pertinent Labs (12/15/2022):** Hemoglobin 16.28 g/dL, Platelets 218.81 K/uL, WBC 7.28 K/uL, INR 1.09, Alkaline Phosphatase 118.47 U/L (normal; no biochemical suggestion of osteoblastic skeletal metastases), Calcium 10.29 mg/dL, Albumin 5.07 g/dL, AST 22.52 U/L, ALT 20.96 U/L, Total Bilirubin 0.5 mg/dL.

### B. Historical and Current PSA Values & Kinetics
| Date | PSA Value | Source Record | Notes |
|---|---|---|---|
| **2020-07-10** (00:57) | **0.3 ng/mL** | `Observation/171323` | Baseline historical PSA (normal) |
| 2022-09-01 | *No result on file* | `Procedure/170855` | PSA order/procedure logged without numeric Observation |
| **2022-12-15** (03:56) | **5.5 ng/mL** | `Observation/171230` | Newly flagged elevated PSA |

- **Elapsed Interval:** 888 days (**~2.43 years / 29.2 months**).
- **Absolute Change:** **+5.2 ng/mL** (**18.3-fold increase** from baseline).
- **PSA Velocity (PSAV):** $\frac{5.5 - 0.3}{2.43\text{ years}} \approx \mathbf{2.14\text{ ng/mL/year}}$ (nearly 3× the standard concerning threshold of **> 0.75 ng/mL/year** for men with PSA > 4.0 ng/mL).
- **PSA Doubling Time (PSADT):** $\frac{2.43 \times \ln(2)}{\ln(5.5 / 0.3)} \approx \mathbf{0.58\text{ years (~7.0 months)}}$.
- **Reference Comparison:** Exceeds both the age-specific upper limit of normal for ages 50–59 (**3.5 ng/mL**), the NCCN further-evaluation threshold (**> 3.0 ng/mL**), and the conventional threshold (**4.0 ng/mL**).

### C. Recent Imaging Findings Related to the Prostate
- **CT Chest/Abdomen/Pelvis with IV Contrast (2022-11-07, `Procedure/170811`; summarized in 11/10/2022 H&P `DocumentReference/171335`):**
  - Documented findings: Cardiomegaly with prior CABG, small right pleural effusion, and atrophic kidneys with innumerable cysts.
  - **No discrete prostatic mass, pelvic lymphadenopathy, or osseous metastatic lesions** were reported.
- **Diagnostic Limitation:** Conventional CT of the abdomen and pelvis has **very poor sensitivity and specificity for localized intraprostatic malignancy** and cannot exclude clinically significant prostate cancer (csPCa, ISUP Grade Group ≥ 2), provide PI-RADS lesion characterization, or accurately quantify prostate volume for PSA density calculation. **No prostate MRI or transrectal/transperineal ultrasound has been performed.**

---

## 2. Prostate Cancer Risk Assessment & Transplant Context

### A. Significance of PSA Elevation and Kinetics
- A rise in total PSA from **0.3 ng/mL to 5.5 ng/mL over 2.43 years (PSAV ~2.14 ng/mL/yr; PSADT ~7.0 months)** in a 59-year-old man is **clinically significant and warrants prompt, structured diagnostic evaluation**.
- **Differential Diagnosis:**
  1. **Occult clinically significant prostate cancer (csPCa, ISUP Grade Group ≥ 2):** Must be actively ruled out given both the absolute PSA > 4.0 ng/mL and rapid PSA velocity/doubling time.
  2. **Benign or transient etiologies:** Acute/chronic prostatitis or subclinical prostatic inflammation, benign prostatic hyperplasia (BPH), recent urinary instrumentation/catheterization, recent ejaculation or vigorous perineal activity/cycling, or pre-analytic/laboratory artifact.
- **ESRD / Hemodialysis Interpretation Caveat:**
  - **Total PSA** (predominantly protein-bound, ~90–100 kDa) is **not cleared by the kidneys or by standard hemodialysis** and remains a valid, reliable screening test in ESRD.
  - Conversely, **free PSA** (~30 kDa) is renally cleared and accumulates in ESRD/anuria, which can **falsely elevate % free PSA (fPSA/tPSA ratio)** and distort free-PSA-based biomarker panels (e.g., PHI, 4Kscore). Therefore, **clinical decisions should rely on confirmatory total PSA, DRE, and prostate MRI** rather than % free PSA alone.

### B. Implications for Combined Heart–Kidney Transplantation
- **Immunosuppression Risk:** Chronic post-transplant immunosuppression impairs anti-tumor immune surveillance and can accelerate progression of an undiagnosed malignancy.
- **Transplant Candidacy Standards (AST / KDIGO / ISHLT):**
  - An **unexplained, newly elevated PSA must be clarified before active transplant listing**.
  - Active, untreated **clinically significant prostate cancer (intermediate- or high-risk, Grade Group ≥ 2)** is a contraindication to immediate solid organ transplantation and requires definitive treatment plus a risk-stratified waiting period.
  - Conversely, per modern **AST 2021 consensus guidelines**, **low-risk / very low-risk prostate cancer (ISUP Grade Group 1 / Gleason 3+3)** generally does **not** require a waiting period and may be managed with active surveillance without precluding transplantation.
- **Balancing Urgency and Oncologic Safety:** Because this patient has **severe, symptomatic HFrEF (LVEF 22%, NT-proBNP 46,593 pg/mL)** with declining functional status, the diagnostic pathway must be **expedited and risk-stratified** so benign/transient elevation or indolent disease does not unnecessarily delay life-saving combined heart–kidney transplantation.

---

## 3. Risk-Stratified Follow-Up & Management Plan

### Step 1: Initial Follow-Up Testing (Specific Timing: 2–4 Weeks)
1. **Repeat Confirmatory Total PSA in 2–4 Weeks:**
   - Expedited within **2–4 weeks** (within the NCCN 2–6 week confirmatory window, favoring the earlier end given urgent heart–kidney transplant evaluation) to exclude transient elevation or laboratory artifact before proceeding to invasive testing.
   - **Pre-Test Preparation:** Instruct the patient to abstain from ejaculation and vigorous bicycling/perineal trauma for **48–72 hours** prior to venipuncture, and draw blood **before** any DRE or instrumentation.
   - **Do NOT prescribe empiric antibiotics** prior to repeat PSA in the absence of clinical symptoms or signs of prostatitis/UTI (per AUA/NCCN guidelines).
2. **Digital Rectal Examination (DRE):**
   - Perform at the expedited Urology visit (**after** the repeat PSA blood draw) to assess prostate size, symmetry, consistency, and any palpable nodules or induration.
3. **Targeted History:**
   - Clarify LUTS (reconciling coded nocturia with documented anuria), hematuria, pelvic/perineal pain, skeletal pain, and family history of prostate, breast, ovarian, or pancreatic cancer (germline predisposition).

### Step 2: Criteria Warranting Advanced Imaging (Prostate MRI)
- **Indications to Proceed to Prostate MRI:**
  1. **Repeat total PSA remains elevated (> 3.0–4.0 ng/mL)** — particularly if persistent **≥ 3.5–4.0 ng/mL** or rising; **OR**
  2. **Abnormal DRE** (palpable nodule, induration, or asymmetry), regardless of the repeat PSA level; **OR**
  3. **Persistent concerning PSA velocity (> 0.75 ng/mL/year)** even if repeat PSA modestly declines into the 3.0–4.0 ng/mL range.
- **Patient-Specific MRI Protocol & Safety Prerequisites:**
  - **Preferred Imaging Modality — Biparametric Prostate MRI (bpMRI):** High-resolution T2-weighted imaging + diffusion-weighted imaging (DWI/ADC) **without IV gadolinium**. Avoiding gadolinium eliminates nephrogenic systemic fibrosis (NSF) risk in anuric ESRD (eGFR 8 mL/min/1.73 m²) while preserving high diagnostic sensitivity for PI-RADS ≥ 3 lesions.
  - **Mandatory AICD Safety Clearance:** Because the patient has an **AICD implanted in 2013**, Cardiology/Electrophysiology must verify **MRI-conditional status of both generator and leads** prior to scheduling and coordinate institutional pre-/post-MRI device interrogation and programming. If MRI is strictly contraindicated due to non-conditional hardware, proceed directly to **Urology-guided systematic prostate biopsy**.
- **MRI-Guided Decision Thresholds:**
  - **PI-RADS 4–5 (High / Very High Suspicion):** Urgent MRI-targeted + systematic prostate biopsy.
  - **PI-RADS 3 (Equivocal):** Low threshold for MRI-targeted + systematic biopsy given rapid PSA rise (0.3 → 5.5 ng/mL) and high-stakes pre-transplant clearance, especially if **PSA density (PSAD) ≥ 0.15 ng/mL/cc**.
  - **PI-RADS 1–2 (Low Suspicion):** Calculate **PSAD (PSA ÷ MRI prostate volume)**.
    - If **PSAD < 0.15 ng/mL/cc** and DRE is normal: Low probability of csPCa; consider clearing for transplant listing with Urology/Oncology concordance and close serial PSA surveillance every **3–6 months**.
    - If **PSAD ≥ 0.15 ng/mL/cc**: Consider systematic biopsy given rapid PSA velocity.
- **If Repeat PSA Normalizes (< 3.0 ng/mL) and DRE is Normal:**
  - Advanced imaging (MRI) may be **deferred**; likely reflects transient benign elevation or lab artifact. Clear for transplant listing from a prostate cancer standpoint with repeat PSA in **3–6 months** to confirm stability.

### Step 3: Referral Pathway & Multidisciplinary Coordination
1. **Expedited Urology Evaluation:**
   - Follow up on the **12/16/2022 E-consult to Urology (`Procedure/170767`)** to secure an expedited in-person Urology appointment for DRE, review of repeat PSA, and MRI/biopsy coordination.
   - **Scheduling Logistics:** Coordinate visits on **Monday, Wednesday, or Friday** (patient undergoes nocturnal hemodialysis Tue/Thu/Sat and prefers single-day trips).
2. **Periprocedural Safety (If Biopsy Is Indicated):**
   - Prefer **transperineal MRI-targeted + systematic prostate biopsy** over transrectal biopsy to minimize post-biopsy urosepsis risk (especially critical in an ESRD/pre-transplant patient).
   - Obtain **Cardiology and Anesthesiology pre-procedural clearance** given severe HFrEF (LVEF 22%), baseline hypotension (BP ~80/52), AICD, and daily **aspirin 81 mg** (coordinate continuation vs. brief hold with Cardiology/Urology; aspirin is often continued for prostate biopsy in high-risk CAD).
3. **Pathology-Driven Oncology & Transplant Clearance Pathway:**
   - **Benign Pathology:** Clear for combined heart–kidney transplant listing; continue PSA surveillance every 6–12 months.
   - **Low-Risk / Very Low-Risk Prostate Cancer (ISUP Grade Group 1 / Gleason 3+3, cT1–cT2a, PSA < 10 ng/mL):** Present at **Multidisciplinary Transplant Tumor Board** (Urologic Oncology, Medical Oncology, Transplant Cardiology/Nephrology/Surgery); per AST 2021 consensus guidelines, generally eligible for **active surveillance without a mandatory waiting period**, allowing heart–kidney listing to proceed.
   - **Intermediate-Risk (Grade Group 2–3) or High-Risk (Grade Group 4–5) Prostate Cancer:** Urgent referral to **Urologic Oncology, Radiation Oncology, and Medical Oncology**; complete staging (e.g., PSMA PET/CT for unfavorable intermediate- or high-risk disease); pursue definitive local therapy (**radiation therapy is generally favored over radical prostatectomy** given LVEF 22% and high surgical risk); and observe a risk-stratified post-treatment waiting period prior to transplant listing per AST/ISHLT guidelines.
4. **Transplant Selection Committee Communication:**
   - Communicate interim status (**"Pending confirmatory PSA in 2–4 weeks and expedited Urology evaluation"**) to the Combined Heart–Kidney Transplant team so parallel workup items (Infectious Disease clearance for latent TB and treponemal positivity, transplant surgery vascular CT review, right heart catheterization, and VO2 testing) continue without delay.