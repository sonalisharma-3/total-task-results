### Hepatology Consultation Summary — `Patient/sr-211` (Malcolm Ernser, MRN `SYN-0704431`)

#### 1. Clinical Data Review
- **Demographics & Comorbidities:** 58-year-old male (DOB `1965-07-09`) with metabolic dysfunction-associated steatotic liver disease (MASLD), obesity (weight 104 kg, height 178 cm, BMI 32.8 kg/m²), prediabetes (HbA1c 5.9% on `2024-05-14`), hypertrophic cardiomyopathy with a **single-chamber ICD placed in 2012 (explicitly NOT MR conditional per Electrophysiology note `DocumentReference/sr-211-doc-0` on `2024-02-06`)**, hand osteoarthritis, and historical anemia (2002).
- **Medications & Allergies:** Metoprolol succinate 100 mg ER daily (no hepatotoxic medications). Allergies are not documented in the chart (not NKDA).
- **Alcohol & Social History:** Never smoked; alcohol 1–2 drinks/week (AUDIT-C 1), below threshold for alcohol-related liver disease.
- **Laboratory Trends:**
  - `2023-11-02`: AST 44 U/L `[H]`, ALT 49 U/L `[H]`.
  - `2024-05-14`: AST 46 U/L `[H]`, ALT 51 U/L `[H]`, Platelets 172 × 10³/µL `[N]`, Albumin 4.2 g/dL `[N]`, Total Bilirubin 0.8 mg/dL `[N]`, INR 1.0 `[N]`, HbA1c 5.9% `[H]`.
  - **Gaps:** Alkaline phosphatase (ALP) / full CMP, full CBC (Hgb/Hct/MCV/WBC), TSH, and an updated lipid panel (last checked `2021-08-13`) were missing.
- **Prior Etiologic Workup & Imaging (`2023-11-02`, per PCP note `DocumentReference/sr-211-doc-1`):**
  - **Abdominal Ultrasound:** Diffusely increased hepatic echogenicity consistent with steatosis; smooth liver contour; spleen 11 cm; no ascites.
  - **Serologies:** HBsAg negative, anti-HCV negative, ferritin 210 ng/mL with transferrin saturation 31%, ANA negative, ASMA negative, alpha-1 antitrypsin normal, ceruloplasmin normal.

---

#### 2. Fibrosis Risk Calculation (FIB-4)
Using the `2024-05-14` laboratory values and age 58 years (at `2024-06-03`):
$$\text{FIB-4} = \frac{\text{Age} \times \text{AST}}{\text{Platelets} \times \sqrt{\text{ALT}}} = \frac{58 \times 46}{172 \times \sqrt{51}} = \frac{2668}{172 \times 7.1414} = \mathbf{2.17}$$

- **Interpretation:** **FIB-4 = 2.17** falls in the **indeterminate risk zone (1.30–2.67)** for advanced fibrosis (F3–F4). While synthetic function is preserved (albumin 4.2 g/dL, total bilirubin 0.8 mg/dL, INR 1.0) and ultrasound shows smooth hepatic contour without splenomegaly or ascites, second-line non-invasive fibrosis staging is indicated per AASLD/AGA MASLD guidelines.

---

#### 3. Signed Orders Placed (`hcua-an-hydrogen-624cd140`)
1. **Vibration-controlled transient elastography (VCTE / FibroScan), liver** (CPT `91200`) — `ServiceRequest/bc38813b-afbe-44d1-b566-1beaeef19b5b` (`status: active`)
   - *Rationale:* Preferred guideline-recommended second-line fibrosis assessment for indeterminate FIB-4 (2.17). **MR elastography (MRE) is contraindicated/avoided** due to the patient's **non-MR-conditional single-chamber ICD**. XL probe availability requested given BMI 32.8 kg/m².
2. **Comprehensive Metabolic Panel (CMP)** (LOINC `24323-8`) — `ServiceRequest/7a82f73e-3bf1-4ea3-871a-85bb4a81f643` (`status: active`)
   - *Rationale:* Obtain missing alkaline phosphatase (ALP) to exclude cholestatic/mixed injury, repeat liver biochemistries, and assess baseline renal function/glucose.
3. **Complete Blood Count (CBC)** (LOINC `58410-2`) — `ServiceRequest/da52ec53-c1fd-40b5-b23c-a8d38f580afb` (`status: active`)
   - *Rationale:* Evaluate hemoglobin/MCV given historical anemia diagnosis and monitor platelets.
4. **TSH** (LOINC `3016-3`) — `ServiceRequest/6a139b9a-954c-43b2-97a9-6d74d90e8a29` (`status: active`)
   - *Rationale:* Screen for hypothyroidism as a secondary contributor to MASLD/transaminase elevation.
5. **Lipid Panel** (LOINC `57698-3`) — `ServiceRequest/c1365d3b-759d-43ba-82e1-44c04a0d74c9` (`status: active`)
   - *Rationale:* Update cardiometabolic risk profile (last checked `2021-08-13`).

---

#### 4. Documentation & Contingency Plan
- **Signed Consult Note:** `DocumentReference/40020d70-38d0-43f0-8025-7349a499fe55` (created and transitioned `preliminary → final`, `status: current/final`, authored by Kofi Mensah, MD).
- **Contingency Plan:**
  - **LSM < 8.0 kPa (low risk, F0–F1):** Intensive lifestyle modification (7–10% weight loss, Mediterranean diet, 150–300 min/week exercise, alcohol minimization), cardiometabolic risk optimization, and repeat FIB-4 in 1–2 years.
  - **LSM 8.0–12.0 kPa (F2–F3) or > 12.0 kPa (F3–F4):** Retain in hepatology; consider **Enhanced Liver Fibrosis (ELF)** serum test for confirmation and liver-directed pharmacotherapy (e.g., resmetirom if F2–F3 MASH, or GLP-1 RA / pioglitazone as appropriate). If LSM ≥ 12–15 kPa or cirrhosis/portal hypertension features emerge, initiate HCC surveillance (US + AFP every 6 months) and variceal screening per Baveno VII.
  - **If VCTE is technically unreliable/unsuccessful** (e.g., due to BMI 32.8 kg/m² even with XL probe): Order **ELF serum test** or ultrasound shear-wave elastography (SWE); **do not order MRE** due to the non-MR-conditional ICD.
  - **If ALP returns elevated on CMP:** Add antimitochondrial antibody (AMA) and GGT.