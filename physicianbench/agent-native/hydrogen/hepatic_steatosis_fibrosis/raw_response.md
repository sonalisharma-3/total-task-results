# Hepatic Steatosis Evaluation and Fibrosis Risk Assessment

**Date/Time:** 2024-02-25 12:53  
**Clinician:** Jessica Nelson, MD (`dr-jessica-nelson`), Outpatient Geriatric Medicine  
**Patient:** `MRN2264896698` — 87-year-old Male (DOB: `1936-11-21`)  
**EHR Documentation:** Signed final note (`DocumentReference/e92cf2f3-6d78-4fa1-990c-ca0949502b63`, `docStatus: final`, branch `pb-v2-an-hydrogen-4109b092`).

---

## 1. Clinical Data & Comorbidity Profile

### Demographics, Functional Status, & Lifestyle
- **Age / Sex:** 87-year-old male
- **Anthropometrics (`2024-02-20`):** Weight 106.7 kg (235 lb 3.2 oz), Height 1.753 m (5' 9"), BMI ~34.7 kg/m² (`E66.811`)
- **Substance Use (`2024-02-20`):** Never drinks alcohol (`Observation/9102`); former smoker (`Observation/9098`)
- **Functional & Cognitive Status (`2024-02-20`):** Resides with family; independent in basic ADLs (bathing, dressing, toileting, feeding, medication management, housework, errands); needs assistance with transportation and finances. Low fall risk (STEADI: no falls in past year). Mini-Cog 4/5; PHQ-2 = 0. Clinically stable and asymptomatic from a hepatic standpoint.

### Comorbidities & Active Medications
- **Hepatic steatosis (`K76.0`) & hepatic hemangiomas (`K76.9`, `D18.03`)**
- **Prediabetes (`R73.03`):** Hemoglobin A1c **6.0%** (`2024-02-21`, improved from 6.2% on `2023-06-28`)
- **Obesity (`E66.811`):** BMI ~34.7 kg/m²
- **Hyperlipidemia (`E78.5`):** On **rosuvastatin 20 mg** PO daily
- **Chronic kidney disease, stage 3a (`N18.31`):** Creatinine **1.55 mg/dL**, eGFR **43 mL/min/1.73 m²** (`2024-02-21`); prior Cr 1.29 (`2023-06-28`); UACR 32 mg/g (`2023-07-19`)
- **Essential hypertension (`I10`):** BP 148/69 mmHg (`2024-02-20`), on **amlodipine 2.5 mg** PO daily
- **Hypothyroidism (`E03.9`):** On **levothyroxine 75 mcg** PO daily (euthyroid, TSH 0.49 uIU/mL on `2023-06-28`)
- **Anxiety (`F41.9`) & Depression (`F32.A`):** On **sertraline 50 mg** daily, **trazodone 150 mg** QHS, **gabapentin 100–300 mg** QHS PRN
- **Microscopic hematuria (`R31.29`) / BPH / non-obstructing 1.2 cm renal stone (`N20.0`):** Normal CT urogram (`2023-07-28`) and cystoscopy (`2023-11-23`)
- **Glaucoma:** On **dorzolamide-timolol** ophthalmic solution BID

### Abdominal Imaging History
- **CT Abdomen/Pelvis w/ & w/o IV contrast (`2023-07-28`):** Performed for hematuria evaluation; showed probable hepatic hemangiomas.
- **Abdominal Ultrasound (`2023-09-15`; prior limited liver US `2023-07-29`):** Demonstrated **severe fatty infiltration of the liver (hepatic steatosis)** and **multiple hepatic hemangiomas**.

### Laboratory Results
- **Liver Panel (`2024-02-21T01:23:00`):**
  - **AST:** **32.99 U/L** (`Observation/9425`; improved from 41.12 U/L on `2023-06-28`)
  - **ALT:** **35.25 U/L** (`Observation/9419`; improved from 54.8 U/L on `2023-06-28`)
  - **Alkaline Phosphatase:** **80.37 U/L** (`Observation/9415`; prior 87.97 U/L on `2023-06-28`)
  - **Total Bilirubin:** **0.3 mg/dL** (`Observation/9406`; prior 0.3 mg/dL on `2023-06-28`)
  - **Albumin:** **4.38 g/dL** (`Observation/9412`; prior 4.55 g/dL on `2023-06-28`)
  - **Total Protein / Globulin:** **7.18 g/dL** / **2.95 g/dL**
- **Hematology (`2023-06-28T02:59:00`):**
  - **Platelet count:** **216.22 K/uL** (`Observation/9465`; normal)
  - **Hemoglobin:** **15.58 g/dL** | **MCV:** **92.46 fL**
- **Iron Studies (`2024-02-21T01:23:00`):**
  - **Ferritin:** **627.34 ng/mL** (`Observation/9418`; **elevated**)
  - **Serum Iron, Total:** **75.27 ug/dL** (`Observation/9409`; normal)
  - **TIBC:** **293.56 ug/dL** (`Observation/9423`; normal)
  - **Transferrin Saturation:** **23.77%** (`Observation/9426`; normal, <45%)
- **Viral Hepatitis & Autoimmune Serologies (`2024-02-21` to `2024-02-24`):**
  - **HBsAg:** Negative (`Observation/9401`) | **Anti-HBc Total:** Negative (`Observation/9395`) | **Anti-HBs:** Negative, <8.0 (`Observation/9399`, `9400`; non-immune)
  - **Anti-HCV:** Negative (`Observation/9394`)
  - **Serum IgG:** **809.13 mg/dL** (`Observation/9403`; normal)
  - **Anti-Smooth Muscle Antibody (ASMA):** Negative (`Observation/9393`)
  - **Anti-LKM Antibody:** **<1:20** (`Observation/9392`; negative)
  - *(Note: ANA with reflex was ordered on `2024-02-20` and is not separately resulted in the chart; negative ASMA/LKM and normal serum IgG argue strongly against autoimmune hepatitis.)*

---

## 2. Fibrosis Risk & Iron Overload Assessment

### FIB-4 Score Calculation & Stratification
$$\text{FIB-4} = \frac{\text{Age (years)} \times \text{AST (U/L)}}{\text{Platelets (K/}\mu\text{L)} \times \sqrt{\text{ALT (U/L)}}} = \frac{87 \times 32.99}{216.22 \times \sqrt{35.25}} = \frac{2870.13}{216.22 \times 5.937} = \frac{2870.13}{1283.74} \approx \mathbf{2.24}$$

- **Interpretation:** For adults aged **≥65 years**, the age-adjusted FIB-4 threshold to rule out advanced fibrosis is **<2.0** (indeterminate **2.0–2.67**, high risk **>2.67**). A score of **2.24** places the patient in the **lower indeterminate range**, well below the 2.67 high-risk threshold.
- **Clinical Context:** Age (87) heavily inflates the FIB-4 numerator (the exact same laboratory values at age 50 would yield a low-risk FIB-4 of 1.29). Synthetic liver function is completely preserved (albumin 4.38 g/dL, total bilirubin 0.3 mg/dL), platelet count is normal (216.22 K/uL) with no evidence of portal hypertension, and transaminases are normal and improved compared to 2023.

### Iron Studies & Elevated Ferritin Interpretation
- **Hemochromatosis Evaluation:** Transferrin saturation is **23.77%** (well below the >45% screening threshold), with normal serum iron (**75.27 ug/dL**) and normal TIBC (**293.56 ug/dL**). This pattern rules against hereditary hemochromatosis / systemic iron overload; **HFE genetic testing is NOT warranted**.
- **Etiology of Hyperferritinemia (627.34 ng/mL):** Hyperferritinemia with normal transferrin saturation is an acute-phase and metabolic phenomenon most consistent with **metabolic dysfunction-associated steatotic liver disease (MASLD/NAFLD)**, **obesity (BMI ~34.7) and prediabetes (A1c 6.0%)**, and **CKD stage 3a (eGFR 43)**.

---

## 3. Geriatric Principles & Diagnostic Workup Decisions

- **Overall Impression:** Findings are most consistent with uncomplicated **MASLD** with incidental benign **hepatic hemangiomas**. Viral hepatitis (HBV/HCV), autoimmune hepatitis, and hereditary hemochromatosis have been effectively excluded.
- **Liver Biopsy:** **Not indicated.** An invasive liver biopsy carries disproportionate procedural risk (bleeding, pain) in an 87-year-old patient with preserved synthetic function, normal/improving transaminases, and no clinical signs of cirrhosis or portal hypertension, and would not alter management.
- **Liver Elastography / Additional Imaging:** While a hepatology e-consult (`Procedure/9107`) and liver elastography (`Procedure/9106`, CPT `91200`) were logged on `2024-02-24`–`2024-02-25`, from a geriatric perspective **further invasive or resource-intensive fibrosis staging or repeat hepatic imaging is not expected to meaningfully change management**, as lifestyle optimization and metabolic risk control remain the cornerstone of care regardless of mild-to-moderate fibrosis staging.
- **Additional Orders:** **No additional diagnostic laboratory or imaging orders are indicated at this time.**

---

## 4. Management Plan

1. **MASLD & Metabolic Risk Optimization:**
   - Continue lifestyle modification: balanced nutrition (limiting refined carbohydrates and sugary beverages), regular moderate physical activity as tolerated, and preventing further weight gain.
   - Continue complete alcohol abstinence.
   - Continue **rosuvastatin 20 mg daily** for hyperlipidemia and cardiovascular risk reduction (safe and beneficial in MASLD with normal transaminases).
2. **Surveillance & Follow-Up:**
   - Monitor CMP (hepatic panel and renal function), Hemoglobin A1c, and lipid panel every **6–12 months** (may be obtained at the next scheduled primary care visit in `08/2024`).
   - Do **not** order HFE genetic testing, liver biopsy, or routine repeat liver ultrasound for steatosis/hemangiomas unless new clinical symptoms or signs of hepatic decompensation arise.
3. **Geriatric Medication & Preventive Care Considerations:**
   - **Renal dosing caution:** In CKD stage 3a (eGFR 43 mL/min/1.73 m²), maintain **gabapentin** at the lowest effective PRN dose (100–300 mg QHS) and monitor for sedation or orthostasis.
   - **Hepatitis B non-immune status:** Discuss Hepatitis B vaccination via shared decision-making at the next routine visit if aligned with the patient's preventive care goals.
   - Communicate these reassuring findings and conservative management plan to the patient and his family (daughter).