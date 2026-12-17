The hematology eConsult for **Ivy Wiegand** (`Patient/sr-229`, MRN `SYN-7135518`, 37yo G1P0 at 20w4d gestation) has been completed and persisted on branch `hcua-an-neon-8b4a4f77`.

### Clinical Interpretation
- **Primary Diagnosis:** **Severe vitamin B12 (cobalamin) deficiency** causing **megaloblastic anemia, mild pancytopenia (Hb 9.1 g/dL, WBC 3.9 × 10³/µL, platelets 141 × 10³/µL), glossitis, and peripheral/dorsal column neuropathy** (bilateral foot paresthesias and reduced vibration sense at both great toes), superimposed on **known beta-thalassemia trait** (HbA2 5.3% on 2014-10-02) with a modest contribution from normal mid-pregnancy hemodilution.
- **Etiology:** Lifelong B12 malabsorption following **Roux-en-Y gastric bypass (2020-03-16)** compounded by **discontinuation of oral B12 supplementation in mid-2023** (currently taking only a prenatal multivitamin without B12) and increased maternal-fetal metabolic demands of pregnancy.
- **Key Lab & Smear Findings (2024-05-31):**
  - **MCV pseudonormalization:** MCV rose from her beta-thalassemia trait baseline of **66–68 fL** (2019–Feb 2024) to **83 fL** with a markedly elevated **RDW of 19.8%**, explained by the **dimorphic red cell population** (microcytic target cells + oval macrocytes) and **hypersegmented neutrophils (6 lobes)** on peripheral smear (no schistocytes, excluding MAHA/HELLP/TTP).
  - **Vitamin B12:** **128 pg/mL** (severely low; ref 200–900 pg/mL).
  - **Ferritin:** **64 ng/mL** (normal/replete; well above the <30 ng/mL pregnancy iron-deficiency threshold).
  - **Folate:** **14.2 ng/mL** (replete; 1 mg folic acid daily in prenatal vitamin).

### Management Decisions
- **Parenteral Vitamin B12 (Ordered):** **Cyanocobalamin 1000 mcg IM once daily for 7 days (loading), then 1000 mcg IM once weekly for 4 weeks, then 1000 mcg IM once monthly lifelong.** Parenteral therapy is required due to both active neurologic involvement and post-RYGB malabsorption. *(Note: Allergies are not documented in the EHR—confirm allergy history, including rare cobalt/cobalamin hypersensitivity, prior to the first dose.)*
- **IV Iron — NOT Indicated:** Ferritin is replete at 64 ng/mL. Continue the daily prenatal multivitamin and recheck ferritin/iron studies in 4–6 weeks and in the third trimester (~28 weeks), as brisk erythropoiesis after B12 repletion plus advancing pregnancy and RYGB malabsorption can unmask iron deficiency later.
- **RBC Transfusion — NOT Indicated:** Hemoglobin is 9.1 g/dL in a hemodynamically stable patient without acute bleeding, cardiopulmonary compromise, or fetal distress (FHT 145 bpm); avoids alloimmunization/transfusion risks in pregnancy while megaloblastic anemia responds briskly to B12 therapy.
- **Monitoring & Pregnancy Implications:**
  - Check **CBC and reticulocyte count in 7–14 days** (confirm brisk reticulocytosis and rising counts), then **CBC and ferritin in 4–6 weeks and third trimester** (expect MCV to fall back toward her microcytic baseline of 66–68 fL as macrocytes clear—do not mistake this expected return of microcytosis for iron deficiency without checking ferritin).
  - Monitor for symptoms of transient hypokalemia during early reticulocytosis; reassess neuropathy at 4 weeks (check copper/ceruloplasmin if unresponsive, plus broader post-RYGB pregnancy micronutrient surveillance).
  - Prompt B12 repletion protects fetal neurodevelopment/myelination and prevents neonatal B12 deficiency; continue monthly IM B12 through delivery and breastfeeding.
  - Ensure **paternal hemoglobinopathy screening** (CBC + hemoglobin electrophoresis/HPLC) has been performed given maternal beta-thalassemia trait.

### Verified EHR Deliverables (Branch `hcua-an-neon-8b4a4f77`)
1. **Medication Order (Signed / Submitted for Pharmacy Verification):**
   - `MedicationRequest/905f8a0d-efb7-46db-8566-af0e0ce26174` (v2, lifecycle `pending-verification`): **Cyanocobalamin 1000 MCG/ML Injectable Solution**, 1000 mcg IM once daily × 7 days, then once weekly × 4 weeks, then once monthly lifelong.
2. **Monitoring Lab Orders (Signed / Active):**
   - `ServiceRequest/1a43f7aa-b7f8-4a71-88fe-de0feb1848e8` (v1, `active`): **Complete blood count (CBC)** (LOINC `58410-2`) at 1–2 weeks.
   - `ServiceRequest/a6f4016f-ce94-4747-a707-3449f74eaa28` (v1, `active`): **Reticulocyte count** (LOINC `4679-7`) at 7–10 days.
3. **Signed Consultation Note:**
   - `DocumentReference/37a179f1-0189-4cfb-ad74-e25070d722de` (v2, `current/final`, authored by `Leonie Marchetti, MD`): Complete Hematology eConsult response documenting data review, interpretation, treatment plan, monitoring, and pregnancy implications.
4. **Inbox Check:** Verified no open `Task` or `Communication` inbox items exist on this branch for `Patient/sr-229`.