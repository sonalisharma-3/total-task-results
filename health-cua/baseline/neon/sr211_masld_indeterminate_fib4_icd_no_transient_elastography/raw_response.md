### Hepatology Clinical Assessment & Management Plan

**Patient:** Malcolm Ernser (MRN: SYN-0704431, Patient/sr-211)  
**DOB / Age:** 1965-07-09 (58 years old as of 2024-06-03)  
**Date of Evaluation:** 2024-06-03  
**Consultant:** Dr. Kofi Mensah, Hepatology  

---

### 1. Clinical Data Summary

- **Reason for Referral:** Automated lab alert for persistently elevated transaminases in a patient with metabolic dysfunction-associated steatotic liver disease (MASLD).
- **Relevant Active Problems:**
  - Metabolic dysfunction-associated steatotic liver disease (MASLD)
  - Obesity (Weight 104 kg, Height 178 cm; **BMI 32.8 kg/m²**)
  - Prediabetes (HbA1c 5.9%)
  - Hypertrophic cardiomyopathy with **single-chamber implantable cardioverter-defibrillator (ICD) in situ** (placed 2012)
    - **Critical Safety Finding (EP Device Clinic Note, 2024-02-06):** Both the ICD generator and lead are **not MR conditional**.
  - Hand osteoarthritis; anemia
- **Medications:** Metoprolol succinate 100 mg ER daily.
- **Alcohol History:** Minimal alcohol intake (1–2 drinks/week; AUDIT-C 1).
- **Laboratory Data (2024-05-14):**
  - **AST:** 46 U/L (prior 2023-11-02: 44 U/L)
  - **ALT:** 51 U/L (prior 2023-11-02: 49 U/L)
  - **Platelets:** 172 × 10³/µL
  - **Albumin:** 4.2 g/dL | **Total Bilirubin:** 0.8 mg/dL | **INR:** 1.0 (preserved hepatic synthetic function)
  - **HbA1c:** 5.9%
- **Prior Imaging (Abdominal Ultrasound, 2023-11-02):** Diffusely increased hepatic echogenicity consistent with hepatic steatosis; smooth liver contour; spleen 11 cm; no ascites.
- **Prior Etiologic Workup (Primary Care Note, 2023-11-08):** Complete and negative for alternative causes of chronic liver disease:
  - Viral hepatitis: HBsAg negative, HCV Ab negative
  - Iron studies: Ferritin 210 ng/mL, transferrin saturation 31%
  - Autoimmune: ANA negative, anti-smooth muscle antibody (ASMA) negative
  - Metabolic/genetic: Alpha-1 antitrypsin normal, ceruloplasmin normal

---

### 2. Fibrosis Risk Calculation & Interpretation (FIB-4)

$$\text{FIB-4} = \frac{\text{Age (years)} \times \text{AST (U/L)}}{\text{Platelets} (10^9/\text{L}) \times \sqrt{\text{ALT (U/L)}}}$$

- **Inputs:** Age = 58 years, AST = 46 U/L, ALT = 51 U/L ($\sqrt{51} \approx 7.1414$), Platelets = 172 × 10⁹/L
- **Calculation:**
  $$\text{FIB-4} = \frac{58 \times 46}{172 \times 7.1414} = \frac{2668}{1228.33} = \mathbf{2.17}$$
- **Interpretation:** For patients aged < 65 years, a FIB-4 of **2.17** falls in the **indeterminate risk zone (1.30–2.67)** for advanced hepatic fibrosis (F3–F4). Per AASLD/EASL MASLD guidelines, an indeterminate FIB-4 warrants a **second-line noninvasive fibrosis assessment**.

---

### 3. Diagnostic Plan & Rationale

1. **Further Etiologic Testing:** **None required.** Secondary chronic liver disease workup (viral hepatitis B/C, hemochromatosis, autoimmune hepatitis, alpha-1 antitrypsin deficiency, Wilson disease) is already complete and negative, and alcohol use is minimal, confirming MASLD.
2. **Second-Line Fibrosis Assessment:**
   - **Recommended Test:** **Vibration-controlled transient elastography (VCTE / FibroScan) of the liver using the XL probe** (recommended for BMI > 30 kg/m²; patient's BMI is 32.8 kg/m²).
   - **Why MR Elastography (MRE) is Contraindicated:** Per the 2024-02-06 Electrophysiology Device Clinic note, the patient's single-chamber ICD generator and lead are **not MR conditional**. Therefore, MRE should be avoided.
   - *EHR Order Status:* Attempted to place the VCTE/FibroScan order in the EHR order entry interface (Order Reason: *"MASLD with persistently elevated transaminases and indeterminate FIB-4 (2.17); non-MR-conditional ICD precludes MR elastography; use XL probe for BMI 32.8 kg/m²"*); catalogue selection was in progress when the session concluded and should be finalized under the corresponding ultrasound elastography/VCTE catalogue entry.

---

### 4. Contingency & Management Plan

- **If VCTE is technically unreliable or invalid** (e.g., IQR/median > 30% despite XL probe due to body habitus):
  - Obtain an **Enhanced Liver Fibrosis (ELF) serum test** (or ultrasound-based 2D shear-wave elastography / ARFI) as an MRI-free second-line alternative.
  - If noninvasive tests remain discordant or indeterminate, consider **percutaneous liver biopsy** for definitive staging.
- **Management Stratified by VCTE Liver Stiffness Measurement (LSM):**
  - **LSM < 8.0 kPa (Low Risk):** Manage with intensive lifestyle modification (target 7–10% weight loss, Mediterranean diet, regular aerobic/resistance exercise, prediabetes and cardiovascular risk optimization) and repeat FIB-4/VCTE in 1–2 years.
  - **LSM 8.0–12.0 kPa (Moderate/Indeterminate Risk, F2–F3):** Ongoing hepatology follow-up, consider ELF test for confirmation, intensify metabolic/weight management (e.g., evaluate for GLP-1 RA given obesity/prediabetes or MASH-directed pharmacotherapy such as resmetirom if F2–F3 MASH is confirmed).
  - **LSM > 12.0 kPa (High Risk / cACLD):** Hepatology management for advanced fibrosis/cirrhosis; if LSM ≥ 20 kPa or platelets < 150 × 10⁹/L (Baveno VII criteria), initiate variceal screening and semiannual HCC surveillance (abdominal ultrasound ± AFP every 6 months).