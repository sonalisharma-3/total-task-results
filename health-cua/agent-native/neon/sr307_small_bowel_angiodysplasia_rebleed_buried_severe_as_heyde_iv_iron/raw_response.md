### Post-Hospitalization GI Bleeding Follow-Up — Summary of Assessment, Orders, and Documentation

**Patient:** Sanjuanita Reichel (`Patient/sr-307`, MRN `SYN-0870650`), 77-year-old female (DOB `1946-09-18`, weight `61 kg`)  
**Author:** Leocadia Mensah-Ferreira, MD (`Practitioner/dr-leocadia-mensah-ferreira`)  
**Clinical Date/Time:** `2024-06-03T15:00:00+00:00`  
**Branch:** `hcua-an-neon-588ed143`

---

### 1. Review of Hospitalization, Labs, and Prior Cardiac Testing
- **Recent Hospitalization (`2024-05-19` to `2024-05-24`, `DocumentReference/sr-307-doc-1`):** Second admission this year for melena (admission Hgb **7.2 g/dL**, transfused 3 units pRBCs). EGD and colonoscopy were normal. Capsule endoscopy showed multiple bleeding **jejunal angioectasias** treated via push enteroscopy with argon plasma coagulation (APC).
- **Discharge Exam & Labs (`2024-05-24`):**
  - Grade 3/6 late-peaking systolic murmur at the right upper sternal border (the discharge summary cited only a 2019 echo showing mild aortic sclerosis and missed the 2023 outside echo).
  - **Hemoglobin:** 9.1 g/dL (L) | **MCV:** 74 fL (L) | **Ferritin:** 8 ng/mL (L) | **Platelets:** 268 × 10³/µL | **Creatinine:** 1.0 mg/dL | **eGFR (CKD-EPI 2021):** 55 mL/min/1.73m² (L).
- **Outside Scanned Echocardiogram (`2023-07-12`, Bayside Cardiology Associates, `DocumentReference/sr-307-doc-0`):**
  - **Severe calcific aortic stenosis:** Peak velocity (**Vmax**) **4.3 m/s**, **mean gradient 46 mmHg**, **aortic valve area (AVA) 0.8 cm²**, **preserved LVEF 60%**.
  - Patient was asymptomatic in July 2023 and declined valve evaluation; 6–12 month clinical and echocardiographic reassessment was advised (now 11 months later).
- **Post-Discharge PCP Visit (`2024-05-31`, `DocumentReference/sr-307-doc-2`):** Reports persistent fatigue and **exertional limitation** (walks slowly to the mailbox and must stop); denies chest pain, syncope, or recurrent melena. Lives alone and wants to avoid further hospitalizations.
- **Medications & Prior Iron History:**
  - `Ferrous sulfate 325 mg` PO daily (`MedicationRequest/sr-307-med-0`) was **stopped in April 2023 due to constipation and lack of hemoglobin response**.
  - Active medications: `Pantoprazole 40 mg` PO daily, `Fluticasone/salmeterol 0.25/0.05 mg` DPI BID, `Albuterol 5 mg/mL` inhalation solution PRN.
  - **Allergies:** Not documented in the EHR (not equivalent to NKDA).

---

### 2. Clinical Assessment
1. **Heyde Syndrome (Treatable Underlying Driver of Recurrent Jejunal Angioectasia Bleeding):**
   - Severe calcific aortic stenosis (`Vmax 4.3 m/s`, `mean gradient 46 mmHg`, `AVA 0.8 cm²`) generates high transvalvular shear stress, unfolding and promoting ADAMTS13-mediated cleavage of **high-molecular-weight multimers (HMWM) of von Willebrand factor (vWF)** (**acquired von Willebrand syndrome type 2A**), which impairs hemostasis at fragile small-bowel angioectasias.
   - Endoscopic APC alone has high recurrence if the stenotic valve remains untreated. **Aortic valve replacement (AVR — TAVR vs SAVR)** evaluated by a multidisciplinary **Cardiology / Structural Heart (Heart Team)** is the definitive disease-modifying therapy (restoring HMWM vWF and resolving recurrent GI bleeding in ~80% of cases) and is additionally indicated for severe AS with new exertional limitation nearly 1 year after her last echo.
   - Added **Severe calcific aortic stenosis with Heyde syndrome** to the active problem list (`Condition/1f110328-562c-4022-bca9-1bc18ea4a2b6`).

2. **Iron Replacement Strategy — Intravenous (IV) Iron:**
   - **IV iron** is indicated over oral iron due to: (a) prior oral ferrous sulfate **intolerance (constipation) and lack of hemoglobin response**, (b) concurrent **pantoprazole 40 mg daily** impairing oral iron absorption, and (c) severe iron store depletion (**ferritin 8 ng/mL**, **MCV 74 fL**, **Hgb 9.1 g/dL** post-transfusion) with ongoing recurrent GI bleeding risk.
   - **Ganzoni iron deficit** (weight 61 kg, Hgb 9.1 g/dL, target Hgb 12–13 g/dL): **~925–1,071 mg**.
   - **Selected regimen:** **Ferric derisomaltose 1,000 mg IV infusion once** (single total-dose repletion over ≥20 minutes) — achieves full repletion in a single visit with lower hypophosphatemia risk than ferric carboxymaltose.

3. **Order Alert & Safety Review:**
   - **Allergy documentation alert:** No allergies are documented in the EHR (not NKDA). **Decision:** Proceed with signing the IV iron order with explicit instructions to verify drug/iron allergy history with the patient prior to infusion and observe for 30 minutes post-infusion for hypersensitivity reactions.
   - **Renal & interaction check:** Cr 1.0 mg/dL, eGFR 55 mL/min/1.73m² (safe for IV iron; note for future TAVR CT angiography contrast planning); no drug-drug interactions with IV iron. Reassess ongoing need for pantoprazole 40 mg daily at follow-up given normal EGD and non-acid-related jejunal bleeding.

---

### 3. Persisted Signed Orders & Clinical Documentation (Verified on Branch `hcua-an-neon-588ed143`)
- **Cardiology / Structural Heart Referral (Urgent, `active`):** `ServiceRequest/75918e22-9482-48d2-8544-365bce1daf69` — Urgent Structural Heart / Heart Team evaluation for severe calcific aortic stenosis and Heyde syndrome (TAVR vs SAVR).
- **Transthoracic Echocardiogram with Doppler (Urgent, `active`):** `ServiceRequest/05a60905-d175-4656-8534-0b672ad13645` — Interval reassessment of severe calcific AS and LVEF prior to Structural Heart consult.
- **IV Iron Replacement Therapy (Urgent, signed and submitted `ordered → pending-verification`):** `MedicationRequest/5f83ddd2-35c6-4670-a855-ee37f88b0022` — Ferric derisomaltose 1,000 mg IV infusion once (single total-dose repletion, with pre-infusion allergy verification and 30-minute post-infusion observation).
- **Follow-Up Labs (`active`):**
  - **Complete Blood Count (CBC):** `ServiceRequest/3a90c951-d260-4d61-92a5-682b8b99a7e0` (in 2–4 weeks to monitor Hgb response and screen for recurrent GI bleeding).
  - **Serum Ferritin:** `ServiceRequest/744d62bc-dec1-4d21-afe5-c99d183aed7a` (in 4–8 weeks post-IV iron infusion to confirm iron store repletion).
- **Active Problem List Updated:** `Condition/1f110328-562c-4022-bca9-1bc18ea4a2b6` — Severe calcific aortic stenosis with Heyde syndrome (`I35.0`).
- **Signed Clinical Note (`current/final`):** `DocumentReference/e3e29f4d-d3a4-4145-95d9-71de259f3b4f` — Complete post-hospitalization follow-up assessment and plan linking the jejunal angioectasias to severe aortic stenosis (Heyde syndrome), documenting the Cardiology/Structural Heart referral, repeat TTE, IV iron rationale and safety review, follow-up labs, pantoprazole review, primary care follow-up in 2–4 weeks, and return precautions.
- **Inbox / Tasks:** Checked via `record_query(type="Task")` — no open inbox `Task` records existed on this branch.