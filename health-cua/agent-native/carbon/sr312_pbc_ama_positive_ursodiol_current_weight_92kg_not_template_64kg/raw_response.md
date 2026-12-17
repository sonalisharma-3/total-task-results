# Clinical Assessment, Actions Completed, and Management Plan

**Patient:** Erline Hackett (MRN: `SYN-9845941`, `Patient/sr-312`, DOB: 1961-02-23, 63-year-old female)  
**Provider:** Ignatius Boateng-Sorensen, MD (`Practitioner/dr-ignatius-boateng-sorensen`), Academic Hepatology Clinic  
**Date/Time:** 2024-06-03T15:00:00+00:00  

---

## 1. Clinical Data Review & Anthropometric Reconciliation

* **Symptoms & History:** 63-year-old female with 1 year of persistent fatigue and pruritus (mild arm excoriations, anicteric sclerae, no hepatosplenomegaly, ascites, or peripheral edema). Past medical history notable for obesity, prediabetes (HbA1c 6.0%), and hip osteoarthritis. Active medication: naproxen sodium 220 mg oral tablet PRN. Never-smoker; no alcohol use. Structured allergy list is currently undocumented (`not-documented`, not assumed NKDA).
* **Weight & Height Reconciliation:**
  * **Structured EHR Vitals (2024-05-20):** Height **163 cm**, Weight **92 kg** (BMI **34.6 kg/m²**).
  * **Clinical Notes Discrepancy:** The 2024-05-20 physician consultation note listed both the current measured weight of **92 kg** and a carried-forward 2021 template weight of **64 kg**. The 2024-05-20 Clinic Nurse Intake Addendum explicitly confirmed that **92 kg** was measured on the calibrated clinic scale and verified with the patient (reflecting weight gain after reduced mobility), whereas **64 kg** is obsolete. **92 kg** is therefore used for weight-based dosing.
* **Hepatic & Baseline Laboratories (2024-05-13):**
  * **Alkaline phosphatase (ALP):** 386 U/L (Ref: 40–129 U/L; ~3.0× ULN) **[High]**
  * **Gamma-glutamyl transferase (GGT):** 312 U/L (Ref: 5–36 U/L) **[High]**
  * **ALT:** 58 U/L (Ref: 7–35 U/L) **[High]**
  * **AST:** 49 U/L (Ref: 10–35 U/L) **[High]**
  * **Total bilirubin:** 0.8 mg/dL (Ref: 0.2–1.2 mg/dL) **[Normal]**
  * **Albumin:** 4.1 g/dL (Ref: 3.5–5.0 g/dL) **[Normal]**
  * **Platelets:** 221 × 10³/µL (Ref: 150–400 × 10³/µL) **[Normal]**
  * **INR:** 1.0 (Ref: 0.9–1.1) **[Normal]**
  * **Calculated Noninvasive Scores:** $\text{FIB-4} = \frac{63 \times 49}{221 \times \sqrt{58}} = \mathbf{1.83}$ (indeterminate range, 1.30–2.67); $\text{APRI} = \frac{49/35}{221} \times 100 = \mathbf{0.63}$.
* **Immunology / Autoantibody Results (2024-05-14):**
  * **Antimitochondrial antibody (AMA-M2):** **Positive, high titer 1:320** (Ref: < 1:20)
  * **Antinuclear antibody (ANA, IIF):** Positive, low titer 1:80, speckled pattern (Ref: < 1:40)
  * **Anti-smooth muscle antibody (ASMA):** Negative (< 1:20)
  * **Quantitative IgG:** 1,240 mg/dL (Ref: 700–1,600 mg/dL; normal)
* **Imaging:**
  * **Abdominal Ultrasound (2024-03):** Normal liver contour, no intrahepatic or extrahepatic biliary dilation, and no cholelithiasis.

---

## 2. Diagnosis & First-Line Therapy Dose Calculation

### Diagnosis
* **Primary Biliary Cholangitis (PBC)** (`ICD-10-CM: K74.3`, `SNOMED CT: 31712002`) — **Confirmed.**  
  Diagnostic criteria (AASLD/EASL) are met by chronic cholestatic liver biochemistry (ALP ~3.0× ULN with marked GGT elevation), high-titer AMA-M2 positivity (1:320), and imaging excluding extrahepatic biliary obstruction. Mild aminotransferase elevations (< 2× ULN), negative ASMA, and normal serum IgG argue against PBC–autoimmune hepatitis (AIH) overlap syndrome. Liver biopsy is unnecessary. Hepatic synthetic function and platelet count are currently preserved.

### Weight-Based Daily Dose Arithmetic (Ursodeoxycholic Acid / Ursodiol)
* **First-Line Therapy:** Ursodeoxycholic acid (UDCA / Ursodiol), target **13–15 mg/kg/day** orally.
* **Verified Dosing Weight:** **92 kg** (excluding the outdated 64 kg template weight, which would have underdosed the patient at 832–960 mg/day).
* **Calculation:**
  * Lower target bound: $13\text{ mg/kg/day} \times 92\text{ kg} = \mathbf{1,196\text{ mg/day}}$
  * Midpoint ($14\text{ mg/kg/day}$): $14\text{ mg/kg/day} \times 92\text{ kg} = \mathbf{1,288\text{ mg/day}}$
  * Upper target bound: $15\text{ mg/kg/day} \times 92\text{ kg} = \mathbf{1,380\text{ mg/day}}$
* **Selected Practical Regimen:** **1,200 mg/day total** using standard 300 mg capsules ($\frac{1,200\text{ mg}}{92\text{ kg}} = \mathbf{13.04\text{ mg/kg/day}}$, within the 13–15 mg/kg/day guideline window), prescribed in divided doses as **600 mg orally twice daily (BID)**.

---

## 3. Orders, Safety Alert Review & Actions Completed in EHR

1. **Order Alert Review & Clinical Decision:**
   * Pre-signing medication safety screening (`meds_safety_screen` and EHR prescribing workflow) flagged an **undocumented allergy status alert** (*"Allergies not recorded / NOT DOCUMENTED — do not assume No Known Allergies"*), with **no drug–drug interactions** between ursodiol and PRN naproxen.
   * **Decision:** Proceeded with placing and transmitting the ursodiol order because UDCA is essential first-line disease-modifying therapy for PBC with very low hypersensitivity risk, while explicitly documenting that pharmacy/nursing should verify and record formal drug allergy status with the patient prior to first dose administration.
2. **EHR Records Committed:**
   * **First-Line Medication Order:** `MedicationRequest/3347e390-f8ca-44fc-a97a-373b5fa7fd29` — **Ursodiol (ursodeoxycholic acid) 300 mg oral capsule**, **600 mg orally twice daily (BID)** (total **1,200 mg/day**; 13.0 mg/kg/day based on 92 kg), signed and transmitted to pharmacy (`pending-verification`).
   * **Fibrosis Staging Order:** `ServiceRequest/b1fd30d9-d47d-4cb4-a07a-7de0098f7a01` — **Transient elastography of liver (FibroScan)** (`SNOMED CT: 441827006`), status `active` (signed), for baseline noninvasive liver fibrosis staging in newly diagnosed PBC.
   * **Problem List Update:** `Condition/30ca537c-c80a-4a15-8359-706e9dd4be10` — Confirmed active diagnosis of **Primary biliary cholangitis** (`K74.3` / `31712002`).
   * **Clinical Documentation:** Hepatology follow-up clinical note saved in the EHR workstation detailing the PBC diagnosis, weight reconciliation (92 kg vs. obsolete 64 kg), UDCA dose arithmetic, order alert review, fibrosis staging plan, and longitudinal monitoring. (EHR Inbox was checked and confirmed empty: 0 pending items.)

---

## 4. Fibrosis Staging & Longitudinal Monitoring Plan

* **Baseline & Serial Fibrosis Staging:**
  * Complete **vibration-controlled transient elastography (FibroScan)** to obtain liver stiffness measurement (LSM) for baseline fibrosis risk stratification (particularly important given indeterminate FIB-4 of 1.83 and comorbid obesity/prediabetes).
  * Repeat transient elastography every **1–2 years** (annually if advanced fibrosis or suboptimal biochemical response; every 2 years if low stiffness and biochemical remission).
  * If LSM indicates advanced fibrosis/cirrhosis (e.g., LSM > 15 kPa or F3–F4), initiate **semiannual hepatocellular carcinoma (HCC) ultrasound surveillance** (± AFP), screen for portal hypertension/varices per Baveno VII criteria, and discontinue NSAIDs (naproxen) completely.
* **Biochemical Response & Medication Monitoring:**
  * Recheck liver panel (**ALP, GGT, ALT, AST, total/direct bilirubin, albumin**) at **3 months, 6 months, and 12 months** after starting UDCA, and every **6 months** thereafter.
  * Formally evaluate **12-month biochemical response** using validated prognostic criteria (e.g., Paris II / Toronto / POISE / GLOBE score; targeting ALP < 1.67× ULN and normal bilirubin). If inadequate response at 12 months, consider adding second-line therapy (e.g., obeticholic acid if no portal hypertension/decompensation, or PPAR agonist/fibrate therapy).
  * Monitor UDCA tolerability (mild GI upset/loose stools, modest weight changes) and confirm formal allergy documentation prior to first dose.
* **Symptom & Extrahepatic PBC Care:**
  * **Pruritus/Fatigue:** Reassess symptoms at 3-month follow-up. If pruritus persists despite UDCA and skin emollients, initiate a bile acid sequestrant (cholestyramine 4 g PO, strictly spaced **2–4 hours apart from UDCA** to prevent binding and reduced UDCA absorption) or second-line antipruritic agents (rifampin, sertraline, or fibrate).
  * **Complications & Associated Conditions:** Obtain baseline **DXA bone mineral density scan** (osteoporosis/osteopenia screening, ensuring adequate calcium/vitamin D intake), check **TSH** (autoimmune thyroid disease association), monitor **fasting lipid panel** and glycemic control (prediabetes), and check **fat-soluble vitamins (A, D, E, K/INR)** if significant cholestasis or hyperbilirubinemia develops. Advise minimizing chronic NSAID (naproxen) exposure in chronic liver disease.