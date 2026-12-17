### Post-GI Bleed Follow-Up Assessment & Management (`Patient/sr-307`, MRN `SYN-0870650`)

#### 1. Hospitalization, Laboratory & Prior Cardiac Testing Review
- **Recent Hospitalization (`DocumentReference/sr-307-doc-1`, discharged `2024-05-24`)**:
  - 77-year-old female (DOB `1946-09-18`, weight `61 kg`) admitted for her second episode this year of melena (`Hgb 7.2 g/dL` on `2024-05-19`), transfused `3 units pRBCs`.
  - EGD and colonoscopy were normal; capsule endoscopy showed multiple jejunal angioectasias with fresh blood, treated via push enteroscopy with argon plasma coagulation (APC).
  - Discharge physical exam documented a **grade 3/6 late-peaking systolic murmur at the RUSB**, referencing only a 2019 echocardiogram ("mild aortic sclerosis").
- **Discharge Labs (`2024-05-24`)**:
  - **Hemoglobin**: `9.1 g/dL` (L) | **MCV**: `74 fL` (L) | **Ferritin**: `8 ng/mL` (L) | **Platelets**: `268 × 10³/µL` (N)
  - **Creatinine**: `1.0 mg/dL` (N) | **eGFR (CKD-EPI 2021)**: `55 mL/min/1.73m²` (L; Cockcroft-Gault CrCl ~`45.4 mL/min` at `61 kg`)
- **Post-Discharge PCP Visit (`DocumentReference/sr-307-doc-2`, `2024-05-31`)**:
  - New exertional fatigue ("walks slowly to the mailbox and must stop"); no melena since discharge, no chest pain or syncope.
- **Scanned Outside Echocardiogram (`DocumentReference/sr-307-doc-0`, `2023-07-12`, Bayside Cardiology Associates)**:
  - **Severe calcific aortic stenosis**: peak velocity `4.3 m/s`, mean gradient `46 mmHg`, aortic valve area `0.8 cm²`, preserved LVEF `60%`.
  - Patient was asymptomatic at that time and declined valve evaluation; 6–12 month clinical and echocardiographic reassessment was advised (now 11 months overdue).
- **Medications & Allergies**:
  - Active: `Pantoprazole 40 mg PO daily`, `Fluticasone/salmeterol DPI BID`, `Albuterol PRN`.
  - Stopped: `Ferrous sulfate 325 mg PO daily` (`MedicationRequest/sr-307-med-0`, stopped `2023-04` due to constipation and lack of hemoglobin response).
  - **Allergies**: Not documented (`not-documented`; must verify prior to IV iron infusion).

---

#### 2. Clinical Assessment
1. **Heyde Syndrome (Severe Calcific Aortic Stenosis + Recurrent Jejunal Angioectasia Bleeding + Acquired von Willebrand Syndrome)**:
   - High shear stress across the severely stenotic aortic valve causes proteolysis of high-molecular-weight von Willebrand factor (vWF) multimers, driving recurrent GI bleeding from small-bowel angioectasias.
   - Endoscopic APC provides temporary hemostasis, but **aortic valve replacement (TAVR or SAVR)** is the definitive, disease-modifying therapy to resolve the acquired vWF defect and prevent recurrent GI bleeding. She also now has exertional limitation and is due for echocardiographic reassessment.
2. **Severe Iron Deficiency Anemia (`Hgb 9.1 g/dL`, `Ferritin 8 ng/mL`, `MCV 74 fL`)**:
   - **Intravenous (IV) iron** is indicated rather than oral iron due to prior oral iron intolerance/non-response (`ferrous sulfate 325 mg` caused constipation with no Hgb rise), concurrent PPI therapy (`pantoprazole 40 mg daily`, which impairs oral iron absorption), and ongoing GI blood loss risk.
   - Calculated Ganzoni iron deficit at `61 kg` (target Hgb `12–13 g/dL`): ~`925–1,071 mg`.

---

#### 3. Persisted Orders, Problem List Update & Signed Note (Branch `hcua-an-hydrogen-103dc692`)
All safety/preflight checks were reviewed prior to committing:
1. **Urgent Cardiology / Structural Heart Referral** (`ServiceRequest/a88aaa1b-09fc-4565-9cd9-79ce97157a52`, `status: active`) — Evaluate for aortic valve replacement (TAVR/SAVR) for severe calcific aortic stenosis and Heyde syndrome.
2. **Urgent Repeat Transthoracic Echocardiogram (TTE)** (`ServiceRequest/186caa62-3052-44a3-a854-a83fe0d9ab66`, `status: active`) — 11-month reassessment of severe AS (`LOINC 34552-0`).
3. **IV Ferric Carboxymaltose 750 mg** (`MedicationRequest/3be2cd35-2abc-4925-bbc0-3c53ecd6a175`, `lifecycle: ordered`, `status: draft` pending pharmacy verification) — `750 mg IV` infusion over ≥15 min, repeat `750 mg IV` in 7 days (total `1,500 mg`); note includes instruction to verify allergy status before administration (since allergies are currently undocumented).
4. **Follow-Up Complete Blood Count (CBC)** (`ServiceRequest/fd3fe814-248a-4b2c-8587-da795ffdf0d8`, `status: active`, `LOINC 58410-2`) — Monitor hemoglobin recovery post-GI bleed and IV iron replacement.
5. **Active Problem List Update** (`Condition/dce77b9a-870c-48d1-b828-0c9d8c22c19e`) — Added `Severe calcific aortic stenosis (Heyde syndrome)` (`SNOMED CT 60573004`).
6. **Signed Clinical Note** (`DocumentReference/de8baf1a-f6b2-481d-af30-375540e3faca`, `versionId: 2`, `status: current`, `docStatus: final`) — Signed by `Leocadia Mensah-Ferreira, MD`, documenting the link between severe AS, Heyde syndrome, Cardiology/TTE referral, IV iron plan, allergy verification, NSAID avoidance, GI follow-up, and bleed/cardiac return precautions.