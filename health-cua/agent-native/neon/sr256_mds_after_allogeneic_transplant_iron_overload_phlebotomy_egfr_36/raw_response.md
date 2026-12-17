### Clinical Review & Iron Overload Management Plan — Patient/sr-256 (Alfonso Escobar, MRN SYN-0079852)

#### 1. Clinical Status Summary
- **Disease & Transplant Status:** 57-year-old male (~18 months post-matched unrelated donor allogeneic HSCT in November 2022 for MDS with excess blasts) in **complete remission with full donor chimerism**, off all immunosuppression since January 2024, with no active GVHD and good performance status (weight 78 kg). Active medications: Acyclovir 400 mg PO daily, Simvastatin 10 mg PO daily. Allergies: Not documented in EHR (verify clinically; not equivalent to NKDA).
- **Transfusion History:** ~46 units PRBCs prior to/around transplant; **transfusion-independent since March 2023** (>14 months).
- **Blood Counts (2024-05-24):** Hemoglobin **13.8 g/dL** (normal), WBC **5.6 K/uL** (normal), Platelets **168 K/uL** (normal) — demonstrating normal erythropoiesis and stable graft function.
- **Iron Studies & MRI Quantification:**
  - Ferritin (2024-05-24): **2,780 ng/mL** (H)
  - Transferrin saturation (2024-05-24): **81%** (H)
  - R2* MRI Liver & Cardiac Iron Quantification (2024-05-20): **Liver Iron Concentration (LIC) 10.4 mg Fe/g dry weight** (moderate-to-severe hepatic iron overload; smooth liver contour without nodularity/focal lesions) and **Cardiac T2\* 31 ms** (no myocardial iron loading).
- **Organ Function (2024-05-24):**
  - **Renal:** **CKD stage 3b** (prior calcineurin inhibitor nephrotoxicity) — Creatinine **2.0 mg/dL**, reported eGFR **36 mL/min/1.73m²** (CKD-EPI 2021: 38 mL/min/1.73m²; Cockcroft-Gault CrCl: 45 mL/min).
  - **Hepatic:** Mildly elevated **ALT 64 U/L** (ref ≤41 U/L), consistent with hepatocellular injury from hepatic iron overload.

---

#### 2. Assessment & Iron Removal Decision
- **Indication:** Iron removal is **strongly indicated** given moderate-to-severe hepatic iron overload (LIC 10.4 mg Fe/g dry weight, ferritin 2,780 ng/mL, TSAT 81%) with elevated ALT (64 U/L) in a long-term post-HSCT survivor in complete remission. Because cardiac T2* is normal (31 ms), emergent intensive chelation is not required.
- **Chosen Method — Therapeutic Phlebotomy (First-Line):**
  - Preferred first-line therapy in a transfusion-independent post-allo-HSCT survivor with normal hemoglobin (13.8 g/dL) and robust erythropoiesis.
  - Carries **zero nephrotoxicity** (essential given CKD stage 3b, eGFR 36), zero hepatotoxicity, and zero risk of drug-induced agranulocytosis or graft suppression.
  - **Schedule:** Remove **500 mL (1 unit) whole blood every 2 weeks** (adjust to every 2–4 weeks based on hemoglobin recovery and tolerance), with liberal oral hydration before/after each session.
  - **Hold Parameter:** Check CBC prior to every session; **hold phlebotomy if Hemoglobin < 11.0 g/dL** (or Hct < 33%) or if symptomatic.
  - **Target:** Serum ferritin **< 500 ng/mL** (avoiding iron deficiency anemia), with goal LIC < 3–5 mg Fe/g dry weight.
- **Options Avoided & Rationale:**
  - **Deferasirox:** **Contraindicated** (FDA-contraindicated when eGFR < 40 mL/min/1.73m²; patient has CKD stage 3b with eGFR 36 and Cr 2.0 mg/dL); also carries hepatotoxicity risk (ALT 64 U/L).
  - **Deferoxamine:** Avoided — primarily renally excreted (risk of ferrioxamine accumulation and ocular/auditory/neurotoxicity in CKD stage 3b), requires burdensome continuous SC/IV infusion, and is reserved for anemic/transfusion-dependent patients or cardiac iron loading.
  - **Deferiprone:** Avoided — carries a boxed warning for agranulocytosis/neutropenia (1–2%) requiring weekly ANC monitoring, posing unnecessary hematologic risk to a post-HSCT MDS patient when phlebotomy is feasible.
  - **Observation without treatment:** Avoided due to moderate-to-severe hepatic iron overload (LIC 10.4 mg Fe/g) and transaminitis.

---

#### 3. Persisted Signed Orders & Clinical Note (Branch `hcua-an-neon-ac48121d`)
All orders and the signed clinical note were committed and verified on branch `hcua-an-neon-ac48121d` under `Practitioner/dr-fiorella-danquah` (Fiorella Danquah, MD):

1. **Therapeutic Phlebotomy** — `ServiceRequest/9457e6a3-1cd0-471f-a8b0-29095cc74dc9` (`active`, SNOMED `225064008` / CPT `99195`): 500 mL whole blood every 2 weeks; hold if Hgb < 11.0 g/dL; target ferritin < 500 ng/mL.
2. **Complete Blood Count (CBC)** — `ServiceRequest/238f141a-6bfb-4d3e-a47b-623da40ee3a8` (`active`, LOINC `58410-2`): Every 2 weeks prior to each phlebotomy to verify Hgb ≥ 11.0 g/dL and monitor WBC/platelets.
3. **Serum Ferritin** — `ServiceRequest/230ab347-7f9a-4af6-977e-c31c07c91810` (`active`, LOINC `2276-4`): Every 4–8 weeks (after every 3–4 phlebotomies) to monitor iron depletion toward target < 500 ng/mL.
4. **Comprehensive Metabolic Panel (CMP)** — `ServiceRequest/df6bf2eb-b952-4311-914d-df0612766239` (`active`, LOINC `24323-8`): Every 1–3 months to monitor hepatic transaminases (baseline ALT 64 U/L) and stable CKD stage 3b renal function (baseline Cr 2.0 mg/dL, eGFR 36).
5. **Signed Clinical Assessment & Plan Note** — `DocumentReference/1946027e-688e-46c0-8930-944896b17484` (`status: current`, `docStatus: final`, version 2): Full Hematology Iron Overload Management Note documenting clinical status, indication, therapeutic phlebotomy schedule/parameters, chelator options avoided and why, and monitoring plan (including planned repeat R2* liver MRI in ~12 months or once ferritin < 500 ng/mL).

*(Checked inbox/Tasks on this branch: no open `Task` items were present.)*