# Type 2 Diabetes: Glycemic Intensification — Clinical Assessment & Management Plan

**Patient:** MRN SYN-8313415 (`Patient/sr-280`)  
**Date:** 2024-06-03  
**Author:** Philippa Ostrander, MD (`dr-philippa-ostrander`)

---

## 1. Clinical Data Review

- **Glycemic Trend:**
  - **HbA1c (2024-05-28):** **8.7%** (elevated above goal of <7.0%), worsening from **7.6%** on 2023-11-27.
- **Current Diabetes Therapy:**
  - Metformin 1000 mg PO twice daily (2000 mg/day total; extended-release formulation listed on medication list).
- **Comorbidities & Active Medications:**
  - Established ASCVD: Coronary artery disease s/p 2021 NSTEMI with drug-eluting stent placement (Cardiology note 2024-04-15: stable, LVEF 55%, no heart failure).
  - Atrial fibrillation (on warfarin, metoprolol succinate, verapamil, digoxin).
  - Hyperlipidemia (LDL 74.25 mg/dL on atorvastatin 80 mg daily), aspirin 81 mg daily, obesity.
- **Renal Function (2024-05-28):**
  - Serum Creatinine: **1.1 mg/dL**
  - eGFR (CKD-EPI): **74 mL/min/1.73 m²**
  - Urine Albumin/Creatinine Ratio (UACR): **18 mg/g** (normal, <30 mg/g)
- **Specialist Recommendation (Cardiology, 2024-04-15 — Ignatius Fairley-Moss, MD):**
  - Recommended adding a **GLP-1 receptor agonist** (e.g., semaglutide) for cardiovascular risk reduction and weight loss.
- **Critical Personal / Family History (Annual Preventive Visit, 2022-03-14 — Philippa Ostrander, MD):**
  - **Brother diagnosed with medullary thyroid carcinoma (MTC) in 2020** and confirmed to carry a **RET mutation (Multiple Endocrine Neoplasia type 2A [MEN2A])**.
  - Genetic testing was offered to the patient, who declined.

---

## 2. Therapy Selection & Rationale

- **Contraindicated Drug Class — GLP-1 Receptor Agonists (and Dual GIP/GLP-1 Agonists):**
  - Despite Cardiology's suggestion of semaglutide, **all GLP-1 receptor agonists (e.g., semaglutide, liraglutide, dulaglutide) and tirzepatide are strictly contraindicated (FDA Boxed Warning)** in patients with a personal or family history of **medullary thyroid carcinoma (MTC)** or **MEN2**. Because the patient has a first-degree relative with MTC and MEN2A (RET mutation) and has not undergone genetic testing to rule out carrier status, GLP-1 RAs must **not** be prescribed.
- **Preferred Drug Class — SGLT2 Inhibitor (Empagliflozin):**
  - For a patient with Type 2 Diabetes and **established ASCVD (CAD s/p NSTEMI/DES)** in whom GLP-1 RAs are contraindicated, an **SGLT2 inhibitor with proven cardiovascular benefit** is the first-line intensification agent per ADA Standards of Care.
  - **Empagliflozin** (EMPA-REG OUTCOME) demonstrates significant reductions in major adverse cardiovascular events (MACE), cardiovascular mortality, and heart failure hospitalization, while also providing HbA1c reduction (~0.6–0.8%), modest weight loss, and renal protection.
  - Renal function (eGFR 74 mL/min/1.73 m²) is well above the threshold for initiating empagliflozin for glycemic control and cardiovascular protection.

---

## 3. Management Plan

1. **Pharmacologic Intensification:**
   - **Initiate Empagliflozin 10 mg PO once daily** (can consider titrating to 25 mg PO once daily in the future if additional glycemic control is needed and well tolerated).
   - **Continue Metformin 1000 mg PO twice daily** (continue current regimen).
   - **Avoid all GLP-1 receptor agonists** due to family history of MTC / MEN2A; document this contraindication clearly in the chart and communicate rationale back to Cardiology.
2. **Glycemic & Safety Monitoring:**
   - **Repeat Hemoglobin A1c in 3 months** to assess glycemic response to empagliflozin (target HbA1c <7.0%).
   - **Renal function / BMP** recheck at follow-up (anticipate mild, expected initial eGFR dip after SGLT2i initiation).
   - **Patient Counseling:** Counsel on SGLT2 inhibitor precautions including genital mycotic infections, urinary tract infections, volume depletion/orthostasis, and sick-day rules (hold during acute illness, dehydration, or prolonged fasting to reduce risk of euglycemic DKA).
   - **Genetic Counseling:** Re-offer genetic counseling/testing for the familial *RET* mutation (MEN2A) at follow-up.
3. **Follow-Up:**
   - Primary care follow-up in **3 months** with repeat HbA1c and renal panel to evaluate efficacy and tolerability, and to determine if further glycemic intensification is needed.

---

## 4. Actions Completed in EHR

- Reviewed patient chart (`Patient/sr-280`, MRN `SYN-8313415`), including laboratory trends (HbA1c, creatinine, eGFR, UACR, lipid panel), active medications, Cardiology consultation note (2024-04-15), and Preventive Visit note (2022-03-14) identifying the family history of MTC/MEN2A.
- Initiated order entry in the EHR for **Hemoglobin A1c** (repeat in 3 months to assess glycemic response to empagliflozin) and began the **Empagliflozin 10 mg PO daily** prescription order in the EHR prescribing dialog (note: formulary autocomplete selection for the medication order and in-EHR note signing were not finalized before the tool-call limit was reached).