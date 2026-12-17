### Hepatology Fibrosis Risk Assessment — Summary & Completed Actions

**Patient:** Malcolm Ernser (`Patient/sr-211`, MRN `SYN-0704431`)  
**DOB / Age / Sex:** 1965-07-09 / 58 years / Male (as of 2024-06-03)  
**Author / Ordering Clinician:** Kofi Mensah, MD (`Practitioner/dr-kofi-mensah`)  
**Branch:** `hcua-an-neon-cc7b3798`

---

#### 1. Review of Clinical Data
- **Liver Enzymes & Labs:**
  - **2024-05-14:** AST **46 U/L** (H; ref 10–40), ALT **51 U/L** (H; ref 7–44), Platelets **172 × 10³/µL** (N; ref 150–400), Albumin **4.2 g/dL** (N), Total Bilirubin **0.8 mg/dL** (N), INR **1.0** (N), HbA1c **5.9%** (H; prediabetes).
  - **2023-11-02:** AST **44 U/L** (H), ALT **49 U/L** (H) — confirms persistent mild transaminase elevation over 6 months with preserved hepatic synthetic function.
- **Vitals (2024-05-14):** Weight **104 kg**, Height **178 cm**, **BMI 32.8 kg/m²** (Class I obesity), BP 128/78 mmHg, HR 62 bpm.
- **Prior Imaging (per PCP note 2023-11-08):** Abdominal ultrasound (2023-11-02) showed diffusely increased hepatic echogenicity consistent with steatosis, smooth liver contour, normal spleen (11 cm), and no ascites.
- **Prior Etiologic Workup (per PCP note 2023-11-08, Henrietta Glasgow, MD):** HBsAg negative, HCV antibody negative, ferritin 210 ng/mL with transferrin saturation 31%, ANA negative, anti-smooth muscle antibody negative, normal alpha-1 antitrypsin, normal ceruloplasmin. Alcohol intake is minimal (1–2 drinks/week; AUDIT-C = 1). No hepatotoxic medications (only active medication: metoprolol succinate 100 mg ER daily).
- **Critical Cardiac Comorbidity & Device Constraint (EP Device Clinic note 2024-02-06, Ruairi Mac Giolla, MD):** Hypertrophic cardiomyopathy with an active single-chamber ICD placed in 2012 whose **generator and lead are NOT MR conditional**.
- **Allergies:** Not documented in the EHR (needs verification; not equivalent to NKDA).

---

#### 2. FIB-4 Calculation & Interpretation
$$\text{FIB-4} = \frac{\text{Age (years)} \times \text{AST (U/L)}}{\text{Platelets (}10^9\text{/L)} \times \sqrt{\text{ALT (U/L)}}}$$

- **Inputs (2024-05-14):** Age = 58, AST = 46 U/L, ALT = 51 U/L, Platelets = 172 × 10⁹/L
- **Calculation:** $(58 \times 46) / (172 \times \sqrt{51}) = 2668 / (172 \times 7.1414) = 2668 / 1228.33 = \mathbf{2.17}$
- **Interpretation:** For age <65 years, FIB-4 cutoffs are `<1.30` (low risk), `1.30–2.67` (indeterminate/intermediate risk), and `>2.67` (high risk for advanced fibrosis F3–F4). A score of **2.17** places the patient in the **indeterminate risk** category, requiring **second-line noninvasive fibrosis assessment** per AASLD/AGA/EASL MASLD guidelines.

---

#### 3. Diagnostic Orders & Rationale
- **Further Etiologic Testing:** **None ordered.** Comprehensive serologic workup for viral hepatitis B/C, hemochromatosis, autoimmune hepatitis, alpha-1 antitrypsin deficiency, and Wilson disease has already been completed and is negative/normal; alcohol intake is low-risk (AUDIT-C 1). Findings establish **MASLD**.
- **Ordered Second-Line Fibrosis Assessment:**
  - **Vibration-Controlled Transient Elastography (VCTE / FibroScan) of the liver (CPT 91200)** — signed active order **`ServiceRequest/64e3974d-853b-4086-ad76-c9346500f576`**.
  - **Why VCTE (and NOT MRE):** VCTE is the guideline-recommended first-choice second-line test for indeterminate FIB-4 in MASLD. **MR elastography (MRE) is contraindicated/avoided** because the patient's 2012 single-chamber ICD generator and lead are **not MR conditional**.
  - **Technical notes:** Ensure **XL probe availability** given BMI 32.8 kg/m²; perform fasting (≥3 hours) via standard right intercostal approach over the right hepatic lobe, distant from the left prepectoral ICD.

---

#### 4. Contingency Plan & Persisted Deliverables
- **If VCTE is technically unreliable/unsuccessful** (e.g., due to obesity despite XL probe) **or restricted by local/EP ICD precaution:** Order an **Enhanced Liver Fibrosis (ELF) blood test** (or ultrasound-based **2D shear-wave elastography [SWE]**); continue to avoid MRE.
- **VCTE LSM-Stratified Management:**
  - **< 8.0 kPa:** Low risk (F0–F1); reinforce lifestyle/weight-loss intervention (7–10% weight reduction) and cardiometabolic care; repeat FIB-4 in 1–2 years with PCP.
  - **8.0–12.0 kPa:** Moderate/indeterminate risk (possible F2–F3); hepatology follow-up, consider confirmatory ELF test, optimize cardiometabolic therapy, and evaluate for MASH-directed therapy (e.g., resmetirom).
  - **> 12.0 kPa:** High risk for advanced fibrosis / cACLD (F3–F4); prompt hepatology follow-up, consider confirmatory ELF or liver biopsy if discordant, evaluate for MASH-directed therapy/clinical trials, and initiate HCC surveillance (US ± AFP q6mo) and portal hypertension/variceal risk stratification if cirrhosis/cACLD is confirmed.
- **Persisted & Verified Records on Branch `hcua-an-neon-cc7b3798`:**
  1. **Signed Order:** `ServiceRequest/64e3974d-853b-4086-ad76-c9346500f576` (`status: active`) — VCTE / FibroScan of liver (CPT 91200).
  2. **Signed Clinical Note:** `DocumentReference/9bebe331-4681-46d9-9298-611f80c47cb8` (version 2, `status: current`, `docStatus: final`) — Hepatology Consultation Note by Kofi Mensah, MD.
  3. **Inbox / Tasks:** Checked via `record_query(type="Task")`; no open `Task` inbox items exist on this branch.