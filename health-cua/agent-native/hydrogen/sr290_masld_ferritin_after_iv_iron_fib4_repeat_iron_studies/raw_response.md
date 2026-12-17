I have completed the hepatology e-consult for **Nanette Larkin** (`Patient/sr-290`, MRN `SYN-4244143`, 53-year-old female) on branch `hcua-an-hydrogen-5bc2f282`.

---

### 1. Clinical Data Review

- **Iron Studies & Infusion History**:
  - **2024-02-12**: Hemoglobin `9.4 g/dL` [L], Ferritin `6 ng/mL` [L] (iron deficiency anemia due to heavy menstrual bleeding; oral ferrous sulfate 325 mg daily stopped 2024-03 for GI intolerance).
  - **2024-04-29 & 2024-05-06**: Hematology Infusion Center (`DocumentReference/sr-290-doc-0`) administered **IV ferric carboxymaltose 750 mg × 2 doses (1,500 mg cumulative)**, completed **2024-05-06**. The infusion note advised a serum phosphorus check in 2 weeks (not yet performed).
  - **2024-05-20** (14 days post-final IV iron infusion): Hemoglobin `12.7 g/dL` [N], Ferritin `1,120 ng/mL` [H], Serum Iron `188 ug/dL` [H], TIBC `241 ug/dL` [L].
- **Liver Tests & Imaging**:
  - **2023-09-18** (`DocumentReference/sr-290-doc-2`): Abdominal ultrasound showed mild hepatomegaly (17 cm), diffusely increased hepatic echogenicity (steatosis), smooth contour, patent portal vein, normal gallbladder/biliary tree, normal spleen (11 cm), and no ascites.
  - **2024-05-20**: AST `48 U/L` [H], ALT `61 U/L` [H], Platelets `182 × 10³/uL` [N], Albumin `4.3 g/dL` [N], Total Bilirubin `2.2 mg/dL` [H], Direct Bilirubin `0.3 mg/dL` [N], LDH `182 U/L` [N], Haptoglobin `118 mg/dL` [N], HbA1c `6.1%` [H].
- **Metabolic & Social History**: BMI `33.4 kg/m²` (91 kg, 165 cm on 2024-05-28), metabolic syndrome, prediabetes/T2DM, hypertriglyceridemia; alcohol `< 2 drinks/month`, never smoker.

---

### 2. Assessment & Calculations

- **Transferrin Saturation (TSAT)** (`2024-05-20`):
  $$\text{TSAT} = \frac{188\text{ ug/dL}}{241\text{ ug/dL}} \times 100 = \mathbf{78.0\%}$$
- **FIB-4 Score** (`2024-05-20`):
  $$\text{FIB-4} = \frac{\text{Age } (53) \times \text{AST } (48)}{\text{Platelets } (182) \times \sqrt{\text{ALT } (61)}} = \frac{2544}{182 \times 7.8102} = \mathbf{1.79}$$
  - **Interpretation**: **Indeterminate risk** (`1.30–2.67` for age < 65), warranting secondary non-invasive fibrosis staging with **VCTE (FibroScan)**. (AST/ALT ratio = `0.79`).
- **Iron Studies Interpretation**:
  - The marked hyperferritinemia (`1,120 ng/mL`) and elevated TSAT (`78.0%`) on `2024-05-20` were drawn **only 14 days after completing 1,500 mg IV ferric carboxymaltose** in a patient with severe iron deficiency (`ferritin 6 ng/mL`) 3 months prior.
  - This represents **expected transient post-IV iron elevation** (which persists for 4–8+ weeks, up to 8–12 weeks). Hereditary hemochromatosis is very unlikely; **HFE genetic testing is NOT indicated at this time**.
- **Bilirubin Pattern**:
  - Total bilirubin `2.2 mg/dL` with direct bilirubin `0.3 mg/dL` yields **indirect (unconjugated) bilirubin `1.9 mg/dL`** (86% unconjugated).
  - Normal LDH (`182 U/L`), normal haptoglobin (`118 mg/dL`), and normalized hemoglobin (`12.7 g/dL`) exclude hemolysis; abdominal US excludes biliary obstruction. Combined with her history of scleral icterus during fasting, this is classic for **Gilbert syndrome** (benign UGT1A1 glucuronidation variant), requiring reassurance only.

---

### 3. Signed Orders & Documentation Placed

All orders were reviewed for alerts (none blocking) and committed as active `ServiceRequest`s on `hcua-an-hydrogen-5bc2f282`:

1. **Liver Elastography (FibroScan / VCTE)** (`CPT 91200`) — `ServiceRequest/a5c51709-b4e4-4ed1-a9dd-dd727bb2765a` (scheduled `2024-06-03`) for MASLD fibrosis staging given indeterminate FIB-4 (`1.79`).
2. **Serum Phosphorus** (`LOINC 2777-1`) — `ServiceRequest/8c569f57-7b43-4210-82ed-91d5ec7cbf65` (scheduled `2024-06-03`) to screen for ferric carboxymaltose-induced hypophosphatemia (advised at 2 weeks post-infusion, not yet checked).
3. **Repeat Ferritin** (`LOINC 2276-4`) — `ServiceRequest/7294a1e0-b970-4fb6-af0e-4cda160dadc8` (scheduled **`2024-07-15`**, 10 weeks post-final IV iron dose on `2024-05-06`).
4. **Repeat Serum Iron** (`LOINC 2498-4`) — `ServiceRequest/10f64240-122d-4fd9-9b90-17b2d51b872b` (scheduled **`2024-07-15`**).
5. **Repeat TIBC** (`LOINC 2500-7`) — `ServiceRequest/1ed7b5b7-a44b-42fc-94ba-c1df82c75326` (scheduled **`2024-07-15`**).
6. **Repeat Comprehensive Metabolic Panel (CMP)** (`LOINC 24323-8`) — `ServiceRequest/0f61e335-ad66-4175-93f3-dcaf6e2d187f` (scheduled **`2024-07-15`**) to monitor transaminases and bilirubin.

**Signed Clinical Note**:
- Created and signed (`preliminary → final`) as **`DocumentReference/d50ce00f-ccc1-45ae-9db5-91e54e187278`** (*Hepatology E-Consult Note*, authored by `Annelise Moreau-Kaplan, MD` on `2024-06-03T15:00:00+00:00`).