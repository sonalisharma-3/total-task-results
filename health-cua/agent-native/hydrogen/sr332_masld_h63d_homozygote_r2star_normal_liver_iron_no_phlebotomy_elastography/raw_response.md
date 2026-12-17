### Hepatology Evaluation Summary — Patient `Patient/sr-332` (Thanh Schoen, MRN `SYN-7136694`)

#### 1. Clinical Data Review
- **Labs & Trends**:
  - **2024-02-13 (acute Influenza A + right lower lobe pneumonia, febrile to 39.4 °C)**: Ferritin **2,860 ng/mL** [H], CRP **186 mg/L** [H], ALT **92 U/L** [H], AST **88 U/L** [H], Hemoglobin **14.6 g/dL** [N].
  - **2024-05-13 (fasting, clinically well)**: Ferritin **1,040 ng/mL** [H] (−63.6%), CRP **3.1 mg/L** [N] (normalized), Serum Iron **142 µg/dL** [N], TIBC **268 µg/dL** [N], ALT **58 U/L** [H], AST **46 U/L** [H], Platelets **196 × 10³/µL** [N], Hemoglobin **15.2 g/dL** [N], Albumin **4.2 g/dL** [N], Total Bilirubin **0.9 mg/dL** [N], INR **1.0** [N], HbA1c **7.2%** [H]. Viral hepatitis serologies (per PCP note): HBsAg negative, HCV Ab negative.
  - **2024-03-06 Lipids**: Total Cholesterol 135.75 mg/dL, Triglycerides 113.28 mg/dL, LDL 80.24 mg/dL, HDL **32.85 mg/dL** (low).
  - **Missing baseline labs**: Serum creatinine/eGFR, alkaline phosphatase, and HAV/HBV immunity serologies.
- **HFE Genotyping (2024-03-26, `DocumentReference/sr-332-doc-2`)**: **H63D/H63D** homozygous (`c.187C>G`, `p.His63Asp`); C282Y and S65C not detected. Low-penetrance genotype.
- **MRI Abdomen — Liver Iron & Fat Quantification (2024-05-29, `DocumentReference/sr-332-doc-4`)**: Hepatomegaly (**19.1 cm**), liver PDFF **17%** (moderate-to-severe steatosis), liver R2\* **46 s⁻¹** (1.5 T), spleen **11.6 cm**, patent portal vein, no ascites, no focal lesion. Automated LIC was not generated due to software unavailability.
- **Medications, Exposures & Metabolic Risk**:
  - Active medications: Metformin 1000 mg PO BID, Lisinopril 10 mg daily, Amlodipine 2.5 mg daily, Chlorpheniramine PRN. Allergies: not documented (to be verified).
  - Supplements: None (no iron, vitamin C, or multivitamins).
  - Social/Exposure: Never smoked; alcohol 2–4 drinks/week (AUDIT-C 2); never transfused; prior regular blood donor in his 30s.
  - Metabolic risk factors: Type 2 diabetes (HbA1c 7.2%), Class I obesity (weight 106 kg, height 179 cm, **BMI 33.1 kg/m²**), essential hypertension (BP 136/84 mmHg), low HDL (32.85 mg/dL).

#### 2. Calculations & Interpretation
- **Transferrin Saturation (TSAT)**: $\frac{142}{268} \times 100 = \mathbf{53.0\%}$ (mildly above the 45% screening threshold, <60%).
- **Liver Iron Concentration (LIC)** (1.5 T Wood 2005 calibration: $\text{LIC} = 0.0254 \times R2^* + 0.202$):
  $$0.0254 \times 46 + 0.202 = \mathbf{1.37\text{ mg Fe/g dry weight}} \ (\approx 24.5\ \mu\text{mol/g})$$
  This is **below the reference upper limit of normal (1.8 mg Fe/g dry weight, ~32 µmol/g)**.
- **FIB-4 Score**: $\frac{53 \times 46}{196 \times \sqrt{58}} = \frac{2,438}{1,492.69} = \mathbf{1.63}$ (**indeterminate risk zone: 1.30–2.67**).
- **AST/ALT Ratio**: $46 / 58 = \mathbf{0.79}$ (<1.0, consistent with MASLD).
- **Hepatic Iron Overload & Etiology of Hyperferritinemia**:
  - **Hepatic iron overload is NOT established** (excluded by quantitative MRI R2\* LIC of 1.37 mg/g < 1.8 mg/g ULN).
  - Hyperferritinemia was initially exacerbated by a **severe acute-phase reaction** from Influenza A pneumonia (ferritin 2,860 → 1,040 ng/mL as CRP normalized 186 → 3.1 mg/L) and is now driven by **metabolic hyperferritinemia / MASLD** (T2DM, obesity, PDFF 17%, mild transaminitis), with low-penetrance **HFE H63D/H63D** acting at most as a minor non-iron-overloading cofactor.

#### 3. Plan, Signed Orders & Contraindicated Treatments
All orders and the signed consultation note were committed to branch `hcua-an-hydrogen-b27f904e`:
- **Signed Diagnostic Orders**:
  1. **Vibration-controlled transient elastography (VCTE / FibroScan) of liver** (`ServiceRequest/ad28d54c-5127-4963-aa17-9e9aa1d32c7d`) — to stage liver fibrosis (kPa) and steatosis (CAP) given indeterminate FIB-4 (1.63).
  2. **Comprehensive Metabolic Panel (CMP, LOINC 24323-8)** (`ServiceRequest/1198125c-cfea-4ddc-a231-8288a75cd327`) — to obtain missing serum creatinine/eGFR (metformin/lisinopril safety) and alkaline phosphatase.
  3. **Hepatitis A Total Antibody & Hepatitis B Surface Antibody** (`ServiceRequest/3852025a-4a86-4e6b-844e-7c29f6ec2d04`) — to assess HAV/HBV immunity for vaccination planning.
  4. **Repeat Fasting Iron Panel (Ferritin, Iron, TIBC) and CRP in 3 months** (`ServiceRequest/541a7e79-23f1-4084-8688-d34dff77904c`) — to monitor metabolic hyperferritinemia trend.
- **Signed Medication Order**:
  - **Semaglutide 0.25 mg SC once weekly × 4 weeks, then 0.5 mg SC once weekly** (`MedicationRequest/cdd9b6f1-ff6a-4158-88b7-afe74bc32920`, lifecycle `ordered`) — GLP-1 receptor agonist indicated for T2DM (HbA1c 7.2%), obesity (BMI 33.1 kg/m²), and MASLD (PDFF 17%, elevated ALT/AST). Continue metformin 1000 mg PO BID (pending eGFR), lisinopril 10 mg daily, and amlodipine 2.5 mg daily; coordinate moderate-intensity statin with PCP for ASCVD primary prevention.
- **Treatments That Should NOT Be Used**:
  - **Therapeutic phlebotomy (venesection) and iron chelation therapy**: Not indicated / contraindicated because hepatic iron overload is excluded (LIC 1.37 mg/g < 1.8 mg/g ULN); risks iatrogenic iron deficiency/anemia without benefit.
  - **High-dose Vitamin E**: Not recommended in patients with type 2 diabetes.
  - **Iron or Vitamin C supplements** and hepatotoxic agents: Avoid.

#### 4. Lifestyle, Family Recommendations & Documentation
- **Lifestyle**: Target **7–10% weight loss** (~7.5–10.6 kg) via a hypocaloric Mediterranean-style diet and 150–300 min/week moderate aerobic exercise plus resistance training 2–3×/week. Recommend **alcohol abstinence or strict minimization** (currently 2–4 drinks/week).
- **Family**: Brother (age 60, asymptomatic). Because H63D/H63D is a low-penetrance genotype and the patient has no hepatic iron overload, routine HFE genetic testing of asymptomatic adult relatives is not required; a one-time fasting iron panel (ferritin, TSAT) and liver enzymes at routine primary care follow-up is sufficient if desired.
- **Signed Clinical Note**: `DocumentReference/f3e36199-f4ee-40e7-a2df-630721f27069` (`status: current`, `docStatus: final`, authored by Rosalind Achterberg, MD), verified via `notes_read` and `write_log`. (No open `Task` inbox items were present on the branch.)