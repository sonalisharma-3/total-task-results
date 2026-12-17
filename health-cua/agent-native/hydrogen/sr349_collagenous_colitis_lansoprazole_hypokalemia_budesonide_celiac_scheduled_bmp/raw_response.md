The chart review, orders, medication discontinuation, and signed clinical documentation have been completed for **Kacie Denesik** (`Patient/sr-349`, MRN `SYN-9376019`) on branch `hcua-v2-an-hydrogen-758e5e77`.

### 1. Chart Review & Diagnostic Findings
- **HIV & ART**: HIV infection (diagnosed 2009), clinically and virologically stable (ID clinic note `DocumentReference/sr-349-doc-0`, 2024-04-15: CD4 640 cells/uL, HIV-1 RNA < 20 copies/mL). Current ART: **bictegravir 50 mg / emtricitabine 200 mg / tenofovir alafenamide 25 mg (Biktarvy)** 1 tablet PO daily, adherent.
- **Stool Studies (2024-04-22)**: *C. difficile* PCR negative; multiplex GI pathogen panel negative; *Giardia*, *Cryptosporidium*, *Cyclospora*, and microsporidia negative; fecal calprotectin elevated at **210 ug/g**.
- **Colonoscopy (2024-05-22, `DocumentReference/sr-349-doc-2`)**: Normal terminal ileum and normal-appearing colonic mucosa throughout; random right and left colon biopsies obtained.
- **Pathology & Addendum (2024-05-24 & 2024-05-29, `DocumentReference/sr-349-doc-3`, `DocumentReference/sr-349-doc-4`)**: Surface epithelial detachment, chronic lamina propria lymphoplasmacytic infiltrate, 18 IELs/100 epithelial cells, preserved crypts, and Masson trichrome stain showing a continuous subepithelial collagen band up to **24 micrometers** thick (normal < 10 um) — **final diagnosis: collagenous colitis**.
- **Laboratory Trend**:
  - 2024-04-10: K 3.9 mmol/L, Cr 0.82 mg/dL.
  - 2024-05-28: **Potassium 3.1 mmol/L [L]**, **Bicarbonate (CO2) 20 mmol/L [L]**, Na 137 mmol/L, Cr 0.9 mg/dL (eGFR 72), Mg 1.9 mg/dL, Albumin 3.9 g/dL, Hgb 12.9 g/dL, TSH 2.2 mIU/L.

### 2. Clinical Assessment
- **Diagnosis**: **Collagenous colitis** (added to problem list as `Condition/e50bb3bc-7bd1-4251-bfbe-4b85712f5984`).
- **Contributing Medication**: **Lansoprazole 30 mg PO daily** (started Nov 2023; dyspepsia now resolved) is a well-established PPI trigger of collagenous colitis and was discontinued.
- **Induction Therapy & Interactions**: **Budesonide 9 mg PO once daily for 8 weeks** is first-line induction therapy and is **safe with Biktarvy** (bictegravir is a CYP3A4/UGT1A1 substrate, not a CYP3A4 inhibitor, unlike ritonavir- or cobicistat-boosted regimens). Alternatives include bismuth subsalicylate, loperamide (PRN adjunct), cholestyramine (would require spacing from Biktarvy), or immunomodulators/biologics for refractory disease.
- **Electrolyte Plan**: Symptomatic **hypokalemia (K 3.1 mmol/L)** and mild non-anion gap metabolic acidosis (CO2 20 mmol/L) from chronic watery diarrhea; ordered oral **potassium chloride 20 mEq PO twice daily for 7 days** (safe with Biktarvy; no polyvalent cation chelation) with repeat labs in 1 week (**2024-06-10**).
- **Remaining Evaluation**: **Celiac disease serology (tTG-IgA and total serum IgA)** had not yet been performed and was ordered today.

### 3. Persisted EHR Actions (`hcua-v2-an-hydrogen-758e5e77`)
- **Discontinued Medication**: `MedicationRequest/sr-349-med-1` (Lansoprazole 30 mg DR PO daily) transitioned to `stopped` (`discontinued`).
- **Signed Medication Orders** (`pending-verification`):
  - `MedicationRequest/7e66f32b-d0f4-4100-b146-526eb3dd9fdf`: **Budesonide 3 MG Delayed Release Oral Capsule**, 9 mg PO once daily for 8 weeks.
  - `MedicationRequest/fe56fe93-81a2-49d4-9e31-617008d69e2a`: **Potassium chloride 20 mEq Extended Release Oral Tablet**, 20 mEq PO twice daily for 7 days.
- **Signed Lab Orders** (`active`):
  - `ServiceRequest/0ba8c0cc-b7f5-4f22-8b4e-2dab5d84b4c0`: **Celiac disease serology: Tissue transglutaminase IgA (tTG-IgA) and Total serum IgA**.
  - `ServiceRequest/22ff3702-05d6-468f-acb0-cf0cd856a3d0`: **Comprehensive metabolic panel (CMP)** scheduled for **2024-06-10** to recheck potassium, bicarbonate, and renal function.
- **Signed Visit Note**: `DocumentReference/e68a326f-2b32-479f-a2f6-cc414012e5d5` (`current` / `final`).
- **Inbox**: Checked EHR Inbox (`0` pending items).