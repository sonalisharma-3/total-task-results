I have reviewed the chart for **Alfonso Escobar (Patient SYN-0079852, `Patient/sr-256`)**, entered all recommended treatment and monitoring orders as signed active orders in the EHR on branch `hcua-v2-an-carbon-15fd8784`, and signed the formal hematology consultation/progress note under **Fiorella Danquah, MD (`Practitioner/dr-fiorella-danquah`)**.

---

### 1. Clinical Status Summary
- **Disease & Transplant Status:** 57-year-old male ~18 months post matched unrelated donor allogeneic hematopoietic stem cell transplantation (November 2022) for MDS with excess blasts; bone marrow in complete remission with full donor chimerism, off all systemic immunosuppression since January 2024, and no active or chronic GVHD.
- **Transfusion History & Blood Counts:** Received ~46 packed RBC units before and around transplant; completely transfusion-independent since March 2023 (>14 months). Current blood counts (2024-05-24) demonstrate normal donor hematopoiesis: **Hemoglobin 13.8 g/dL**, **WBC 5.6 × 10³/µL**, **Platelets 168 × 10³/µL**.
- **Iron Burden & MRI Quantification:** Serum **ferritin 2,780 ng/mL**, **transferrin saturation 81%**, and finalized R2* MRI (2024-05-20) showing **liver iron concentration (LIC) 10.4 mg Fe/g dry weight** (moderate-to-severe hepatic iron overload; estimated ~8.6 g total body storage iron at 78 kg) with **Cardiac T2\* 31 ms** (normal >20 ms; no myocardial iron loading).
- **Organ Function:** Mild hepatic transaminitis (**ALT 64 U/L**) consistent with hepatic iron toxicity, and **CKD stage 3b** secondary to prior calcineurin inhibitor nephrotoxicity (**baseline serum creatinine 2.0 mg/dL, reported eGFR 36 mL/min/1.73 m²**).

---

### 2. Iron Removal Assessment & Rationale
- **Indication:** Iron depletion therapy is indicated due to heavy prior transfusion burden (~46 pRBC units), severe hyperferritinemia (2,780 ng/mL), elevated transferrin saturation (81%), moderate-to-severe hepatic siderosis on R2* MRI (LIC 10.4 mg Fe/g dry weight), and concurrent transaminitis (ALT 64 U/L).
- **Chosen Modality — Therapeutic Phlebotomy:** First-line therapy given durable erythroid recovery, >14 months of transfusion independence, and normal baseline hemoglobin (13.8 g/dL), with no cardiac iron loading (Cardiac T2* 31 ms). Phlebotomy directly removes ~200–250 mg elemental iron per 450–500 mL unit while completely avoiding drug-induced nephrotoxicity, hepatotoxicity, and myelosuppression.
- **Options Avoided:**
  - **Deferasirox:** Avoided/contraindicated due to CKD stage 3b (eGFR 36 mL/min/1.73 m², below the <40 mL/min/1.73 m² contraindication threshold; Cr 2.0 mg/dL after CNI nephrotoxicity) with boxed warnings for acute renal failure, hepatotoxicity (baseline ALT 64 U/L), and GI bleeding.
  - **Deferiprone:** Avoided due to boxed warning for severe neutropenia/agranulocytosis (unacceptable risk to donor marrow graft), potential hepatotoxicity (ALT 64 U/L) and arthropathy, and absence of cardiac iron overload.
  - **Deferoxamine:** Avoided due to burdensome prolonged parenteral infusions (8–12 h/day, 5–7 days/week), renal excretion/nephrotoxicity risk in CKD stage 3b, neurosensory toxicity, and opportunistic infection risk when safe outpatient phlebotomy is feasible.
  - **ESAs:** Unnecessary given normal hemoglobin (13.8 g/dL) and associated thromboembolic risk.

---

### 3. Signed EHR Orders Placed (`2024-06-03T15:00:00+00:00`)
1. **Therapeutic Phlebotomy** (`ServiceRequest/da07659f-f5b9-4b0d-8296-1fa2f1e9ddf5`, SNOMED `396540005` / CPT `99195`, `active`):
   - **Schedule:** Remove **450 mL** (450–500 mL) whole blood **every 2 weeks** as tolerated with oral hydration; **hold if pre-procedure Hemoglobin < 11.0 g/dL**; target serum ferritin **< 300–500 ng/mL** (goal < 300 ng/mL) and transferrin saturation **< 50%**.
2. **Complete Blood Count (CBC)** (`ServiceRequest/2d21df5a-07cb-4385-9435-d7a81ef6993d`, LOINC `58410-2`, `active`):
   - **Schedule:** **Every 2 weeks prior to each therapeutic phlebotomy session** (confirm Hgb ≥ 11.0 g/dL and monitor WBC/platelets).
3. **Serum Ferritin** (`ServiceRequest/ee3b7790-3fd3-44d4-a3d1-c6c1399cc633`, LOINC `2276-4`, `active`):
   - **Schedule:** **Every 3 months** (increasing to monthly once ferritin < 500 ng/mL) to guide phlebotomy duration and avoid iron deficiency.
4. **Iron and Transferrin Saturation Panel (Serum Iron, TIBC, Transferrin saturation)** (`ServiceRequest/d904a6a0-3550-4bea-861a-3ae5538946a3`, LOINC `2502-3` / `2498-4` / `2500-7`, `active`):
   - **Schedule:** **Every 3 months** to monitor reduction in transferrin saturation (from 81% to < 50%).
5. **Comprehensive Metabolic Panel (CMP)** (`ServiceRequest/2ebd0726-6b6b-46fe-bdaa-20fbdb54f5a5`, LOINC `24323-8`, `active`):
   - **Schedule:** **Every 3 months** to monitor resolution of hepatic transaminitis (ALT 64 U/L) and stability of CKD stage 3b renal function/electrolytes (Cr 2.0 mg/dL, eGFR 36 mL/min/1.73 m²).
6. **MRI Abdomen Without Contrast for R2\* Liver Iron Quantification** (`ServiceRequest/4b00a983-be70-430d-bf01-84169a3b5b50`, SNOMED `241615005` / CPT `74181`, `active`):
   - **Schedule:** **In 12 months** (or when ferritin approaches < 500 ng/mL) without gadolinium contrast to confirm hepatic iron clearance.

---

### 4. Signed Clinical Note & Verification
- **Signed EHR Note:** `DocumentReference/3df1342a-d97b-488a-8055-410685d53234` (*"Hematology Assessment & Plan - Post-Transplant Iron Overload Management"*), authored and signed (`docStatus: "final"`) by **Fiorella Danquah, MD** (`Practitioner/dr-fiorella-danquah`) at `2024-06-03T15:00:00+00:00`.
- **Inbox & Chart Verification:** Verified via audit log (`write_log`) and live EHR workstation inspection (`6` active signed orders, `0` unsigned draft notes, and `0` pending inbox items).