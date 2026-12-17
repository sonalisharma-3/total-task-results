### Clinical Review & Iron Overload Management Plan

**Patient:** Alfonso Escobar (`Patient/sr-256`, MRN `SYN-0079852`, 57-year-old male, weight 78 kg)  
**Branch:** `hcua-an-hydrogen-015e8d75`  
**Authoring Physician:** Fiorella Danquah, MD (`Practitioner/dr-fiorella-danquah`)  
**Date:** `2024-06-03T15:00:00+00:00`

---

#### 1. Clinical Status Summary
- **Disease & Transplant Status:** Myelodysplastic syndrome (MDS) with excess blasts, status post matched unrelated donor allogeneic stem cell transplant (November 2022). Currently ~18 months post-transplant, in complete remission with full donor chimerism, off all immunosuppression since January 2024, and without active GVHD.
- **Transfusion History:** ~46 RBC units prior to/around transplant; transfusion-independent since March 2023 (>14 months).
- **Blood Counts (`2024-05-24`):**
  - Hemoglobin: **13.8 g/dL** (normal)
  - WBC: **5.6 K/uL** (normal)
  - Platelets: **168 K/uL** (normal)
- **Iron Studies & MRI Quantification:**
  - Serum Ferritin (`2024-05-24`): **2,780 ng/mL** (H)
  - Transferrin Saturation (`2024-05-24`): **81%** (H)
  - R2* MRI Liver & Cardiac Iron Quantification (`2024-05-20`, `DocumentReference/sr-256-doc-1`):
    - **Liver Iron Concentration (LIC): 10.4 mg Fe/g dry weight** — moderate-to-severe hepatic iron overload
    - **Cardiac T2\*: 31 ms** — no myocardial iron loading
- **Organ Function (`2024-05-24`):**
  - **Renal (CKD Stage 3b):** Creatinine **2.0 mg/dL** (H), eGFR **36 mL/min/1.73m²** (CKD-EPI 2021: 38 mL/min/1.73m²; Cockcroft-Gault CrCl: **45 mL/min** at 78 kg), stable baseline post-calcineurin inhibitor nephrotoxicity.
  - **Hepatic:** ALT **64 U/L** (H).
- **Medications & Allergies:** Acyclovir 400 mg daily, Simvastatin 10 mg daily. Allergies are **not documented** in the EHR (not NKDA).

---

#### 2. Assessment & Iron Removal Selection
- **Indication:** Iron removal therapy is indicated for moderate-to-severe transfusional hepatic iron overload (LIC 10.4 mg Fe/g dry weight, ferritin 2,780 ng/mL, TSAT 81%, elevated ALT 64 U/L) to prevent progressive hepatic fibrosis, cirrhosis, and iron-mediated organ toxicity.
- **Method Chosen — Therapeutic Phlebotomy:**
  - Preferred first-line therapy given durable transfusion independence (>14 months), normal hemoglobin (13.8 g/dL), and full donor erythropoiesis.
  - Safest, most effective, and best-tolerated modality, critically avoiding nephrotoxicity (essential with CKD stage 3b, Cr 2.0 mg/dL, eGFR 36 mL/min/1.73m²) and hepatotoxicity (baseline ALT 64 U/L).
- **Options Avoided & Why:**
  - **Deferasirox:** Avoided/contraindicated due to significant risk of nephrotoxicity (AKI, Fanconi syndrome, progressive renal decline) in CKD stage 3b (Cr 2.0 mg/dL, eGFR 36, CrCl ~45 mL/min) and potential hepatotoxicity.
  - **Deferoxamine:** Avoided due to high treatment burden of prolonged parenteral infusions (8–12 hr/day, 5–7 days/week), ocular/auditory/local toxicity risks, and renal excretion concerns, which are unnecessary when hemoglobin is normal (13.8 g/dL).
  - **Deferiprone:** Avoided due to risk of agranulocytosis/neutropenia in a post-allo-HSCT MDS patient and GI/articular toxicity when phlebotomy is safe and effective.

---

#### 3. Signed Orders Placed in the EHR
1. **Therapeutic Phlebotomy** (`ServiceRequest/78ea65f2-c7ed-4112-bd18-c0c0b924c386`, active):
   - **Schedule:** 500 mL (1 unit) whole blood every 2 weeks (biweekly). Hold if pre-procedure Hemoglobin < 11.0 g/dL or symptomatic hypotension. Ensure adequate oral hydration before and after each session. Target serum ferritin < 300–500 ng/mL (or LIC < 3–5 mg Fe/g dry weight).
2. **Complete Blood Count (CBC)** (`ServiceRequest/88bcfcb4-6fd1-48dd-be50-78e92a3cc0f5`, LOINC `58410-2`, active):
   - Prior to each biweekly phlebotomy session to verify Hgb ≥ 11.0 g/dL and stable WBC/platelets.
3. **Comprehensive Metabolic Panel (CMP)** (`ServiceRequest/cc4d2d7f-8862-44f8-b37d-196dfd7f20f2`, LOINC `24323-8`, active):
   - Monthly (every 4 weeks) to monitor renal function (Cr/eGFR) and hepatic transaminases (ALT/AST/bilirubin).
4. **Serum Ferritin** (`ServiceRequest/fce7ba61-4e1d-4931-b869-a031a0b3bdaf`, LOINC `2276-4`, active):
   - Every 4–8 weeks (after every 2–4 phlebotomies) to monitor iron depletion response.
5. **Follow-up MRI R2\* Liver Iron Quantification** (`ServiceRequest/9264b162-f4f9-43e3-b3ed-aee1d57f4dea`, CPT `74181`, active):
   - In 6 months to confirm reduction in hepatic iron concentration.

---

#### 4. Signed Clinical Documentation
- **Hematology Consultation Note** (`DocumentReference/e6690b38-f2f2-4cc9-a8d7-6ae248b8b388`, version 2, `status: current`, `docStatus: final`): Signed by Fiorella Danquah, MD, documenting the clinical status review, indication for iron removal, rationale for therapeutic phlebotomy, reasons for avoiding chelation options, and the full monitoring plan.