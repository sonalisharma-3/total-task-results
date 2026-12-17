### Hepatology Evaluation Summary — Patient `SYN-7136694` (`Patient/sr-332`, Thanh Schoen)

**Date of Evaluation:** 2024-06-03  
**Consulting Hepatologist:** Rosalind Achterberg, MD (`Practitioner/dr-rosalind-achterberg`)  
**Branch:** `hcua-v2-an-neon-2e983d24`

---

#### 1. Key Clinical Data & Trends
- **Demographics & Metabolic Profile:** 53-year-old male (DOB 1971-02-17) with Type 2 diabetes mellitus (HbA1c **7.2%**, on metformin 1000 mg PO BID), Class I obesity (weight 106 kg, height 179 cm, **BMI 33.1 kg/m²**), essential hypertension (on lisinopril 10 mg daily, amlodipine 2.5 mg daily), and low HDL-C (**32.85 mg/dL**; TC 135.75, TG 113.28, LDL 80.24 mg/dL). Allergies are **not documented** in the chart (not NKDA; must verify prior to dispensing new therapy).
- **Exposures & History:** Never smoked; alcohol **2–4 drinks/week (AUDIT-C 2)**; no iron, vitamin C, or multivitamin supplements; never transfused; prior blood donor in his 30s; no heart disease, syncope, or bleeding; history of colon polyp/colon cancer (2021). One 60-year-old brother with no known liver disease (untested).
- **Laboratory Trends & Context:**
  - **2024-02-13 (acute hospitalization, febrile to 39.4 °C with Influenza A + RLL pneumonia):** Ferritin **2,860 ng/mL** [H], CRP **186 mg/L** [H], ALT **92 U/L** [H], AST **88 U/L** [H], Hgb **14.6 g/dL** [N].
  - **2024-05-13 (fasting, 3 months post-recovery, afebrile/asymptomatic):** Ferritin **1,040 ng/mL** [H] (−63.6% from peak, still >1,000 ng/mL), CRP **3.1 mg/L** [N] (normalized), Serum Iron **142 µg/dL** [N], TIBC **268 µg/dL** [N], ALT **58 U/L** [H], AST **46 U/L** [H], Platelets **196 × 10³/µL** [N], Hgb **15.2 g/dL** [N], Albumin **4.2 g/dL** [N], Total Bilirubin **0.9 mg/dL** [N], INR **1.0** [N], HBsAg negative, HCV Ab negative.
- **Genetic Testing (2024-03-26):** *HFE* genotyping **H63D/H63D** (homozygous c.187C>G, p.His63Asp); C282Y negative; S65C negative (low-penetrance genotype).
- **MRI Abdomen — Liver Iron & Fat Quantification (2024-05-29, 1.5 T):** Hepatomegaly (19.1 cm), smooth contour, no focal hepatic lesion, spleen 11.6 cm, patent portal vein, no ascites. **Liver PDFF 17%** (moderate-to-severe steatosis). **Liver R2\* 46 s⁻¹** (automated LIC unavailable; Wood 2005 1.5 T calibration formula provided).

---

#### 2. Quantitative Calculations & Clinical Interpretation
| Metric | Formula & Inputs | Result | Interpretation |
|---|---|---|---|
| **Liver Iron Concentration (LIC)** | `0.0254 × R2* + 0.202` = `0.0254 × 46 + 0.202` | **1.37 mg Fe/g dry weight** (**24.5 µmol/g**) | **NORMAL** (ULN **1.8 mg Fe/g** / ~32 µmol/g). **Hepatic iron overload is EXCLUDED.** |
| **Transferrin Saturation (TSAT)** | `(142 / 268) × 100%` | **53.0%** | Mildly elevated (>45%), expected with H63D/H63D homozygosity and low-normal TIBC in metabolic liver disease; does not indicate tissue iron overload with normal MRI LIC. |
| **FIB-4 Index** | `(53 × 46) / (196 × √58)` | **1.63** | **Indeterminate risk (1.30–2.67)** for advanced fibrosis (F3–F4); warrants secondary elastography (VCTE/FibroScan). |
| **NAFLD Fibrosis Score (NFS)** | Age 53, BMI 33.1, T2DM, AST/ALT 0.79, Plt 196, Alb 4.2 | **−0.01** | **Indeterminate** (−1.455 to 0.676). |
| **APRI / AST:ALT Ratio** | `(46/40)/196 × 100` / `46/58` | **0.59 / 0.79** | Consistent with MASLD; preserved synthetic function. |

- **Diagnosis & Driver of Hyperferritinemia:**
  1. **Hepatic iron overload is NOT established (excluded by normal MRI LIC of 1.37 mg/g).**
  2. **Metabolic dysfunction-associated steatotic liver disease (MASLD)** (PDFF 17%, hepatomegaly, persistent transaminitis, T2DM, obesity, HTN, low HDL) with **metabolic hyperferritinemia (MHF)** — persistent ferritin 1,040 ng/mL with normal CRP and normal LIC is driven by steatohepatitis/hepatocellular injury and insulin resistance, following a superimposed **acute-phase ferritin surge** (2,860 ng/mL, CRP 186 mg/L) during February 2024 influenza A pneumonia.
  3. **Incidental *HFE* H63D/H63D homozygosity without iron overload** (explains mildly elevated TSAT 53.0%, not hereditary hemochromatosis).

---

#### 3. Persisted EHR Orders & Signed Clinical Documentation
All orders and the signed consultation note have been persisted and verified on branch `hcua-v2-an-neon-2e983d24`:

- **Signed Orders Placed:**
  1. `ServiceRequest/8f176005-312d-42a5-9100-8c645dbc4c24` — **Vibration-Controlled Transient Elastography (VCTE / FibroScan) of liver** (CPT 91200, with CAP/LSM; XL probe if indicated) for noninvasive fibrosis staging given indeterminate FIB-4 (1.63).
  2. `ServiceRequest/33d25a8c-a777-4a07-bc98-f9abe91f92da` — **Comprehensive Metabolic Panel (CMP · LOINC 24323-8)** to obtain baseline alkaline phosphatase (ALP) and renal function (creatinine/eGFR, missing despite metformin/lisinopril).
  3. `MedicationRequest/79198dc1-1db3-492b-a9ca-cd7ea1d452ff` — **Semaglutide 0.25 mg SC once weekly** × 4 weeks then 0.5 mg SC once weekly (first-line GLP-1 RA add-on for T2DM with A1c 7.2%, obesity BMI 33.1, and MASLD; confirm allergies and absence of MTC/MEN2/pancreatitis history prior to dispensing).
  4. `ServiceRequest/cc22a926-7e27-453c-8360-ff08fdd747b2` — **Referral to Registered Dietitian for Medical Nutrition Therapy** (CPT 97802) targeting 7–10% body weight loss.
  5. `ServiceRequest/ccd5ca2d-b3ef-4dd5-84b3-64ed1191e46f` — **Follow-up Fasting Iron Studies (Ferritin, Serum Iron, TIBC/TSAT) and CRP in 3–6 months** to monitor metabolic hyperferritinemia trend.

- **Signed Clinical Note:**
  - `DocumentReference/a3242350-e86c-44a5-ac6f-d539c2731bbe` (status: `current/final`, version 2) — *"Hepatology Consultation: MASLD with Metabolic Hyperferritinemia (Normal MRI LIC)"*.
- **Inbox Status:** Verified 0 open inbox items (`Inbox: 0`, 0 `Task` records).

---

#### 4. Treatments That Must NOT Be Used
- **NO Therapeutic Phlebotomy (venesection):** Despite ferritin >1,000 ng/mL, normal Hgb (15.2 g/dL), and good venous access, phlebotomy is **not indicated** because MRI LIC is normal (1.37 mg/g < 1.8 mg/g ULN). Phlebotomy does not improve liver enzymes, steatosis, fibrosis, or insulin resistance in MASLD without iron overload and risks iatrogenic iron deficiency anemia.
- **NO Iron Chelation Therapy:** Not indicated without iron overload; unnecessary toxicity.
- **NO Vitamin E:** Not recommended in diabetic MASLD without biopsy-proven MASH.
- **NO Premature Resmetirom:** Requires confirmed F2–F3 fibrosis on elastography or biopsy first.
- **NO Liver Biopsy or Non-HFE Hemochromatosis Genetic Panel:** Iron overload is already excluded by MRI R2\*; VCTE precedes any consideration of biopsy.
- **NO Strict Iron-Restricted Diet:** Unnecessary without iron overload.

---

#### 5. Lifestyle, Cardiometabolic & Family Recommendations
- **Weight Loss & Exercise:** Target **7–10% total body weight reduction** (~7.5–10.6 kg) via Mediterranean-style hypocaloric diet and ≥150–300 min/week aerobic + resistance exercise.
- **Alcohol & Supplements:** Counsel complete abstinence or strict minimization of alcohol; continue avoiding iron, high-dose vitamin C, and unverified herbal/hepatotoxic supplements.
- **Cardiometabolic & Preventive Care:** Coordinate with PCP on initiating a **moderate-intensity statin** for T2DM primary ASCVD prevention (safe and beneficial in MASLD), document allergy status, and verify Hepatitis A/B immunity (vaccinate if non-immune).
- **Family Screening (60-year-old brother):** **Routine *HFE* genetic testing / cascade screening is NOT indicated** (cascade screening applies to C282Y homozygotes, whereas H63D/H63D is a low-penetrance polymorphism and the patient has no iron overload). Routine primary care and metabolic risk screening only.
- **Follow-up:** Return to Hepatology Clinic after VCTE (FibroScan) results to determine fibrosis stage and subsequent MASH-directed therapy or cirrhosis/HCC surveillance needs.