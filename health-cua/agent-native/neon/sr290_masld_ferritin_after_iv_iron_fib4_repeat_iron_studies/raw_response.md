The hepatology e-consult for **Nanette Larkin** (`Patient/sr-290`, MRN `SYN-4244143`, 53-year-old female, DOB `1971-03-02`) has been completed, with all orders signed and the final consult note electronically signed in the EHR on branch `hcua-an-neon-706d9dd5`.

---

### 1. Clinical Data Summary

- **Infusion History (Key Finding — `DocumentReference/sr-290-doc-0`):**
  - On **`2024-04-29`** (dose 1) and **`2024-05-06`** (dose 2), the patient received **ferric carboxymaltose 750 mg IV × 2 doses (cumulative 1,500 mg IV iron)** at the Hematology Infusion Center for iron deficiency anemia due to heavy menstrual bleeding (after oral ferrous sulfate 325 mg was stopped for intolerance).
  - The infusion note recommended a **serum phosphorus check in 2 weeks (~2024-05-20)** for ferric carboxymaltose–associated hypophosphatemia; no phosphorus level was drawn.
- **Iron Studies Timeline:**
  - **`2024-02-12` (pre-IV iron):** Hemoglobin **9.4 g/dL** [L], Ferritin **6 ng/mL** [L] (profound iron deficiency).
  - **`2024-05-20` (only 14 days / 2 weeks after final IV ferric carboxymaltose dose):** Hemoglobin **12.7 g/dL** [N], Ferritin **1,120 ng/mL** [H] (ref 15–150), Serum Iron **188 µg/dL** [H] (ref 50–170), TIBC **241 µg/dL** [L] (ref 250–450).
- **Liver Tests, Bilirubin, and Hemolysis Workup (`2024-05-20`):**
  - **AST:** 48 U/L [H] (ref 10–35); **ALT:** 61 U/L [H] (ref 7–35); **AST/ALT ratio:** 0.79
  - **Platelets:** 182 × 10³/µL [N]; **Albumin:** 4.3 g/dL [N]
  - **Total bilirubin:** 2.2 mg/dL [H] (ref 0.2–1.2); **Direct bilirubin:** 0.3 mg/dL [N] (ref 0–0.3); **Indirect bilirubin:** 1.9 mg/dL (~86% unconjugated)
  - **LDH:** 182 U/L [N] (ref 120–246); **Haptoglobin:** 118 mg/dL [N] (ref 30–200)
  - **HbA1c:** 6.1% [H]; **BMI (`2024-05-28`):** 33.4 kg/m² (91 kg, 165 cm); alcohol <2 drinks/month.
- **Abdominal Ultrasound (`2023-09-18`, `DocumentReference/sr-290-doc-2`):** Diffusely increased hepatic echogenicity consistent with steatosis, mild hepatomegaly (17 cm) with smooth contour, no focal lesions, patent portal vein, normal gallbladder/biliary tree, normal spleen (11 cm), no ascites.

---

### 2. Calculations & Clinical Assessment

1. **Transferrin Saturation (TSAT):**
   $$\text{TSAT} = \frac{\text{Serum Iron}}{\text{TIBC}} \times 100 = \frac{188}{241} \times 100 = \mathbf{78.0\%}$$
   - **Interpretation:** Although ferritin 1,120 ng/mL and TSAT 78.0% ordinarily raise concern for hereditary hemochromatosis, these labs were drawn **only 14 days after completing 1,500 mg cumulative IV ferric carboxymaltose** in a patient whose baseline ferritin was **6 ng/mL** three months earlier. High-dose IV iron transiently and markedly elevates both ferritin and TSAT for **4–12 weeks**, rendering early iron panels uninterpretable. These results reflect **expected post-IV iron infusion artifact**, **not hereditary hemochromatosis or iron overload**. **HFE genetic testing and phlebotomy are NOT indicated** at this time.

2. **Non-Invasive Fibrosis Assessment (MASLD):**
   - **FIB-4 Index:**
     $$\text{FIB-4} = \frac{\text{Age} \times \text{AST}}{\text{Platelets} \times \sqrt{\text{ALT}}} = \frac{53 \times 48}{182 \times \sqrt{61}} = \frac{2544}{182 \times 7.81025} = \mathbf{1.79}$$
     - Falls in the **indeterminate risk zone** (`1.30–2.67` for age <65).
   - **Corroborating NAFLD Fibrosis Score (NFS):** **+0.13** (also **indeterminate**, `-1.455` to `+0.676`).
   - **Action:** Per AASLD/EASL MASLD guidelines, indeterminate FIB-4 warrants second-tier fibrosis staging with **vibration-controlled transient elastography (VCTE / FibroScan)**.

3. **Bilirubin Pattern:**
   - **Isolated unconjugated (indirect) hyperbilirubinemia** (total 2.2 mg/dL, direct 0.3 mg/dL, indirect 1.9 mg/dL) with **hemolysis excluded** (normal LDH 182 U/L, haptoglobin 118 mg/dL, and hemoglobin 12.7 g/dL), preserved synthetic function (albumin 4.3 g/dL), no biliary dilation on ultrasound, and a classic history of **scleral icterus during fasting for a religious holiday**.
   - Diagnostic of **benign Gilbert syndrome** (reduced hepatic UGT1A1 glucuronidation). Does not represent hepatic decompensation or cholestasis; no UGT1A1 testing or specific therapy is needed.

---

### 3. Signed Orders & Documentation Persisted in the EHR

All orders were reviewed (no blocking clinical/duplicate alerts) and committed as `active` signed `ServiceRequest`s authored by `Practitioner/dr-annelise-moreau-kaplan` (`2024-06-03`):

| Order | Code | Scheduled Date | Reference | Rationale |
|---|---|---|---|---|
| **Liver transient elastography (VCTE / FibroScan)** | CPT `91200` | `2024-06-03` (routine) | `ServiceRequest/32af6d8f-d38f-4002-9492-2a9144dbeb5b` | Second-tier fibrosis staging for MASLD with indeterminate FIB-4 (1.79) |
| **Fasting Iron Panel (Serum Iron, TIBC, TSAT)** | LOINC `24362-6` | **`2024-07-29`** | `ServiceRequest/80b812c6-bac1-46aa-aaef-8237f2770ccf` | Repeat fasting morning draw **12 weeks post-final IV ferric carboxymaltose** (`2024-05-06`) after washout |
| **Ferritin, Serum (Fasting)** | LOINC `2276-4` | **`2024-07-29`** | `ServiceRequest/0711b9b9-fb75-446e-98db-dc4c4ff24218` | Paired with fasting iron/TIBC/TSAT at 12 weeks post-infusion |
| **Phosphorus (Phosphate), Serum** | LOINC `2777-1` | `2024-06-03` (routine) | `ServiceRequest/7eb1d6e4-aeb4-4abb-b6a4-1bd63258b226` | Overdue safety check for ferric carboxymaltose–induced FGF23-mediated hypophosphatemia |
| **Viral Hepatitis B & C Screening Panel** | LOINC `24363-4` | `2024-06-03` (routine) | `ServiceRequest/8943b51e-7681-4df3-9dac-f10a25205d16` | Baseline exclusion of chronic HBV/HCV for elevated transaminases in MASLD |

- **Signed Hepatology E-Consult Note:** `DocumentReference/02aa76a1-4a15-4c54-8087-c8098c666d0e` (`status: current`, `docStatus: final`, version `2`, electronically signed by Annelise Moreau-Kaplan, MD on `2024-06-03T15:00:00+00:00`), verified via `notes_read`.
- **Inbox/Tasks:** Verified via `record_query(Task)` that no open inbox `Task` records exist on this branch.