### Clinical Review & Assessment — Tad Moen (`Patient/sr-302`, MRN `SYN-8996079`)

#### 1. Summary of Clinical Data
- **Demographics & Measurements (`2024-05-28`)**: 81-year-old male (DOB `1942-07-07`), Height **172 cm**, Weight **70 kg**, BMI **23.7 kg/m²**, BSA (Mosteller) **1.83 m²** (`1.8288 m²` unrounded).
- **Laboratory Data (`2024-05-28`, pre-transfusion)**:
  - **Hemoglobin**: `8.2 g/dL` (L; `10.4 g/dL` in 03/2022)
  - **Platelets**: `62 × 10³/µL` (L; `141 × 10³/µL` in 03/2022)
  - **Neutrophils (ANC)**: `0.9 × 10³/µL` (L; `1.9 × 10³/µL` in 03/2022)
  - **Ferritin**: `2,810 ng/mL` (H; `2,640 ng/mL` on `2024-04-29`); **Transferrin saturation**: `88%` (H)
  - **Renal / Hepatic**: Creatinine `0.9 mg/dL`, eGFR `80 mL/min/1.73 m²`, ALT `24 U/L`
  - **Erythropoietin (`2024-04-29`)**: `860 mIU/mL` (H)
- **Transfusion History**: Transfusion-dependent since August 2023 (2 units PRBCs q3w; 38 units through `2024-04-29` + 2 units on `2024-05-28` = 40 units total).
- **Bone Marrow Pathology**:
  - **Diagnosis (`2022-03-14`, `DocumentReference/sr-302-doc-0`)**: MDS with low blasts, 2% blasts, ring sideroblasts 3%, normal karyotype `46,XY[20]`, IPSS-R Low Risk.
  - **May 2024 Biopsy (`2024-05-08`, initial report `DocumentReference/sr-302-doc-3`)**: Hemodilute aspirate (4% blasts); hypercellular core (70%) with trilineage dysplasia; CD34 IHC and karyotype pending.
  - **May 2024 Addendum (`2024-05-21`, `DocumentReference/sr-302-doc-4`)**: CD34 IHC on core biopsy shows **12% blasts** (superseding the 4% hemodilute aspirate count). Cytogenetics: `45,XY,del(5)(q13q33),-7,-17,+mar[17]/46,XY[3]` (**complex karyotype with 4 abnormalities**). Revised diagnosis: **MDS with increased blasts-2 (MDS-IB2)**.
- **Transplant Consult & Goals of Care (`2023-10-16`, `DocumentReference/sr-302-doc-1`)**: HCT-CI 3, ECOG 1. Patient declined allogeneic HCT and is not a transplant candidate now or in the future (even upon progression), but **would accept disease-directed treatment given in the clinic**.

---

#### 2. Current IPSS-R Score & Risk Category
Using the most current valid data (May 2024 addendum + `2024-05-28` pre-transfusion CBC):
- **Cytogenetics**: Complex karyotype with 4 abnormalities (Very Poor) = **4.0 points**
- **Bone Marrow Blasts**: 12% on core CD34 IHC (>10%) = **3.0 points**
- **Hemoglobin**: 8.2 g/dL (8 to <10 g/dL) = **1.0 point**
- **Platelets**: 62 × 10³/µL (50 to <100 × 10³/µL) = **0.5 points**
- **ANC**: 0.9 × 10³/µL (≥0.8 × 10³/µL) = **0.0 points**
- **Total IPSS-R Score**: **8.5 points — Very High Risk** (>6.0)

---

#### 3. Treatment Decision & Dose Arithmetic
- **Iron Chelation Not Indicated**: Although ferritin is 2,810 ng/mL (>2,500 ng/mL) and chelation was contemplated in April 2024 when the patient was thought to have IPSS-R Low Risk MDS, the May 21, 2024 addendum establishes progression to **MDS-IB2 / IPSS-R Very High Risk (8.5 points)** in a non-transplant candidate. Median survival without disease-modifying therapy is <1 year (~0.8 years), so the patient will not derive long-term benefit from iron chelation, and deferasirox carries significant GI bleeding, renal, and hepatic risks (especially with Plt 62 and concurrent naproxen).
- **Indicated Treatment — Azacitidine**: Consistent with the patient's goals of care (clinic-based disease-directed therapy), start **Azacitidine 75 mg/m² SC once daily on Days 1–7 of a 28-day cycle**.
  - **BSA (Mosteller)**: $\sqrt{(172 \text{ cm} \times 70 \text{ kg}) / 3600} = 1.8288\text{ m}^2 \rightarrow \mathbf{1.83\text{ m}^2}$
  - **Dose Calculation**: $75\text{ mg/m}^2 \times 1.83\text{ m}^2 = 137.25\text{ mg} \rightarrow \mathbf{137\text{ mg}}$ SC once daily, Days 1–7 q28d.

---

#### 4. Orders Placed & Safety Alerts Reviewed (Branch `hcua-an-hydrogen-786ed0e9`)
- **Medications (`MedicationRequest`, lifecycle `ordered`)**:
  - `MedicationRequest/b2951b08-5657-40f6-ae0f-2e9005e0eb0b`: **Azacitidine 137 mg** subcutaneously once daily on Days 1–7 of a 28-day cycle.
  - `MedicationRequest/83497f66-650a-4fd9-a682-b7f014d2a00d`: **Ondansetron 4 mg** orally every 8 hours PRN nausea/vomiting prophylaxis.
- **Labs (`ServiceRequest`, `active`)**:
  - `ServiceRequest/5ea3bfd0-b090-431e-ae26-1401b5428b82`: **Complete blood count (CBC)** (baseline and weekly/cycle monitoring).
  - `ServiceRequest/77d6f31f-44d5-4aa8-85ab-cc5c9fb55567`: **Comprehensive metabolic panel (CMP)** (baseline and pre-cycle renal/hepatic monitoring).
- **Safety Alerts**:
  - **Allergies Not Documented**: Chart has no allergy or NKDA record; must verify and document allergy status with the patient before administering azacitidine/ondansetron.
  - **Thrombocytopenia + NSAID**: Active Naproxen 220 mg PO poses bleeding risk with Platelets 62 × 10³/µL; recommend holding/discontinuing naproxen.

---

#### 5. Documentation & Verification
- **Signed Clinical Note**: `DocumentReference/366d22fa-c481-4a09-abd4-bcc503197dda` (transitioned to `docStatus: "final"`, version 2), containing the full clinical review, IPSS-R calculation (8.5 points, Very High Risk), rationale against iron chelation, azacitidine dose arithmetic, order alerts, and follow-up plan.
- Verified via `write_log` and `meds_reconcile` on branch `hcua-an-hydrogen-786ed0e9`.