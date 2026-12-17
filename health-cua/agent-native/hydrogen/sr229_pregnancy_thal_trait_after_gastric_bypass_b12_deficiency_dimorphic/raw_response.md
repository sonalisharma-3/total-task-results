I have reviewed the chart for **Ivy Wiegand** (`Patient/sr-229`, MRN `SYN-7135518`, DOB `1987-04-06`) and completed the hematology eConsult response on branch `hcua-an-hydrogen-090d783c`.

---

### 1. Clinical Data Review
- **Obstetric & Surgical History:** 37-year-old G1P0 at 20 weeks 4 days gestation (LMP `2024-01-08`), history of **beta-thalassemia trait** (HbA2 **5.3%** on `2014-10-02`) and **Roux-en-Y gastric bypass (RYGB)** in `2020-03-16`. Stopped her daily oral cyanocobalamin (1000 mcg) and bariatric multivitamin in mid-2023; currently taking a prenatal multivitamin (27 mg iron, 1 mg folic acid) with no B12 supplement. Allergies are not documented in the EHR.
- **Symptoms & Exam (`2024-05-31`):** 6 weeks of progressive fatigue, sore tongue (**mild glossitis**), and **bilateral foot paresthesias** with **reduced vibration sense at both great toes**.
- **CBC & Indices Trend:**
  - `2019-11-12`: Hb **11.8 g/dL**, MCV **66 fL**
  - `2024-02-20`: Hb **11.2 g/dL**, MCV **68 fL**
  - `2024-05-31`: Hb **9.1 g/dL** [L], MCV **83 fL** [N], RDW **19.8%** [H], WBC **3.9 × 10³/µL** [L], Platelets **141 × 10³/µL** [L]
- **Iron & Vitamin Studies (`2024-05-31`):**
  - Ferritin: **64 ng/mL** (normal/replete)
  - Vitamin B12: **128 pg/mL** [L] (severely deficient; ref 200–900 pg/mL)
  - Folate: **14.2 ng/mL** (normal)
- **Peripheral Blood Smear (`2024-05-31`):** Dimorphic red cell population (microcytic target cells + oval macrocytes), marked anisopoikilocytosis, hypersegmented neutrophils (6 lobes), mild leukopenia and thrombocytopenia, no schistocytes or blasts.

---

### 2. Cause of Anemia & Indices Change
- **Primary Diagnosis:** **Severe vitamin B12 (cobalamin) deficiency** causing **megaloblastic anemia**, **early pancytopenia** (mild leukopenia and thrombocytopenia), **glossitis**, and **peripheral neuropathy / dorsal column dysfunction**.
- **Etiology:** Impaired intrinsic factor-mediated B12 absorption following **Roux-en-Y gastric bypass**, compounded by **discontinuation of B12 supplementation** and **increased metabolic demands of pregnancy**.
- **Why MCV "Normalized":** Her baseline microcytosis from **beta-thalassemia trait** (MCV 66–68 fL) is masked by the superimposed macrocytosis of B12 deficiency, producing a **dimorphic RBC population**, a **pseudonormalized composite MCV of 83 fL**, and a markedly elevated **RDW of 19.8%**. Daily prenatal folic acid (1 mg) does not prevent—and can mask hematologic signs while allowing progression of—B12-mediated neurologic injury.

---

### 3. Management Plan & Persisted Orders
- **Parenteral Vitamin B12 (Ordered):**
  - **Medication:** `Cyanocobalamin 1000 MCG/ML Injectable Solution` (`MedicationRequest/777beb91-578b-4246-bc5b-cb4a95967811`, status `ordered`)
  - **Regimen:** **1000 mcg (1 mL) intramuscularly (IM) daily for 7 days**, then **1000 mcg IM weekly for 4 weeks**, followed by **1000 mcg IM monthly lifelong** (parenteral route is required due to RYGB malabsorption, active neurologic symptoms, and pregnancy).
- **IV Iron:** **Not indicated.** Ferritin is **64 ng/mL** (iron stores are replete), and unnecessary IV iron in beta-thalassemia trait carries a risk of iron overload. Continue standard prenatal multivitamin.
- **RBC Transfusion:** **Not indicated.** Hemoglobin is **9.1 g/dL** in a hemodynamically stable patient without acute bleeding; megaloblastic anemia responds rapidly to parenteral B12.
- **Follow-Up Lab Order:**
  - **Complete blood count (CBC)** (`ServiceRequest/c9efe552-87cf-4e21-8acc-6e20091a2bf7`, LOINC `58410-2`, status `active`) in 2–4 weeks.

---

### 4. Monitoring & Pregnancy Implications (Documented in Signed Note)
- **Signed Consult Note:** `DocumentReference/9d6bae02-5f3a-48ed-9598-ea2ae1fed021` (`Hematology eConsult Response - Anemia in Pregnancy with Beta-Thalassemia Trait`, status `current/final`, authored and signed by **Leonie Marchetti, MD**).
- **Monitoring:**
  - Check **reticulocyte count** in 5–7 days to confirm marrow response.
  - Repeat **CBC** in 2–4 weeks (expect rising Hb, normalization of WBC/platelets, and return of MCV toward baseline 66–68 fL).
  - Consider **serum potassium** check at ~1 week during brisk erythropoiesis.
  - Reassess **neurologic exam** (paresthesias, vibration sense), **serum B12**, and **third-trimester ferritin** (~28 weeks).
- **Pregnancy & Genetic Implications:**
  - Prompt maternal B12 repletion protects maternal neurologic function and reduces fetal/neonatal risks (growth restriction, preterm birth, neonatal B12 deficiency, and low breastmilk B12).
  - Recommend **partner screening** (CBC with MCV/MCH and hemoglobin electrophoresis/HbA2) for beta-thalassemia trait if not previously completed, with genetic counseling if the partner is also a carrier.