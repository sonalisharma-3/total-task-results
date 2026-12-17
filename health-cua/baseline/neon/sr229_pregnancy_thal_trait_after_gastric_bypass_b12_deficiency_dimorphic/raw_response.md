### Clinical Assessment & eConsult Response — Hematology

**Patient:** Ivy Wiegand (MRN: SYN-7135518 | DOB: 1987-04-06)  
**Date:** 2024-06-03  
**Consultant:** Dr. Leonie Marchetti, Hematology  
**Reason for eConsult:** Pregnant patient (G1P0, 20w4d) with known beta-thalassemia trait and new fall in hemoglobin; obstetrics asks whether IV iron or RBC transfusion is indicated.

---

### 1. Clinical Data Review
- **History:**
  - Known **beta-thalassemia trait** (HbA2 5.3% on 2014-10-02).
  - **Roux-en-Y gastric bypass** (~4 years ago); discontinued daily B12 and bariatric multivitamin in mid-2023. Currently taking only a prenatal multivitamin (27 mg iron, 1 mg folic acid) daily, plus PRN fluticasone and albuterol inhalers.
  - **Pregnancy:** G1P0 at 20 weeks 4 days gestation; anatomy ultrasound normal.
  - **Symptoms & Exam (2024-05-31):** 6 weeks of progressive fatigue, sore tongue (mild glossitis), and bilateral foot paresthesias; neurologic exam demonstrates **reduced vibration sense at both great toes**.
- **Laboratory Trend:**
  - **2019-11-12 (Baseline):** Hb 11.8 g/dL, MCV 66 fL
  - **2024-02-20 (Early Pregnancy):** Hb 11.2 g/dL, MCV 68 fL
  - **2024-05-31 (Current):**
    - **Hb:** 9.1 g/dL (Low; drop of >2 g/dL from baseline)
    - **MCV:** 83 fL (Rose from 66–68 fL into the normal range — **pseudonormalization**)
    - **RDW:** 19.8% (Markedly elevated)
    - **WBC:** 3.9 × 10³/µL (Mild leukopenia)
    - **Platelets:** 141 × 10³/µL (Mild thrombocytopenia)
    - **Ferritin:** 64 ng/mL (Normal — adequate iron stores)
    - **Vitamin B12:** 128 pg/mL (Severely low)
    - **Folate:** 14.2 ng/mL (Normal)
- **Peripheral Blood Smear (2024-05-31):**
  - Dimorphic red cell population showing both microcytic target cells/basophilic stippling (consistent with beta-thalassemia trait) and **macro-ovalocytes**, along with **hypersegmented neutrophils (>5 lobes)** and mild leukopenia/thrombocytopenia.

---

### 2. Etiology & Interpretation
The new fall in hemoglobin, mild pancytopenia, glossitis, and neurologic findings are caused by **severe Vitamin B12 (cobalamin) deficiency causing megaloblastic anemia and early subacute combined degeneration**, superimposed on her underlying **beta-thalassemia trait**.

- **Why the MCV rose (pseudonormalization):** The macrocytic/megaloblastic red cell changes of B12 deficiency are partially masked by the microcytosis of beta-thalassemia trait, shifting her MCV from her baseline of 66–68 fL up to a "normal" 83 fL while driving a markedly elevated RDW (19.8%) and dimorphic smear.
- **Underlying drivers:** Permanent impairment of oral B12 absorption following **Roux-en-Y gastric bypass** (loss of gastric acid/pepsin cleavage and intrinsic factor-mediated ileal uptake), discontinuation of B12 supplementation in mid-2023, and increased maternal-fetal B12 demand in pregnancy.

---

### 3. Management Plan

#### A. Recommended Treatment — Parenteral Vitamin B12
- **Medication:** **Cyanocobalamin 1000 mcg intramuscular (IM)**
- **Dosing & Schedule:**
  - **Loading phase:** 1000 mcg IM daily for 7 days (or every other day for 2 weeks), followed by 1000 mcg IM weekly for 4 weeks.
  - **Maintenance phase:** 1000 mcg IM monthly **lifelong** (given permanent malabsorption post-Roux-en-Y gastric bypass).
- **Rationale:** Parenteral (IM) therapy is strongly indicated over oral therapy due to (1) active **neurologic involvement** (bilateral foot paresthesias and impaired vibration sense), (2) **Roux-en-Y gastric bypass** causing unreliable oral absorption, and (3) **pregnancy**, requiring rapid repletion to protect both maternal neurologic function and fetal neurodevelopment.

#### B. IV Iron & RBC Transfusion
- **IV Iron: NOT indicated.** Serum ferritin is 64 ng/mL, demonstrating adequate iron stores. Continue her current prenatal multivitamin (27 mg iron, 1 mg folic acid) daily, and avoid unnecessary IV iron loading in a patient with beta-thalassemia trait unless true iron deficiency develops later in pregnancy.
- **RBC Transfusion: NOT indicated.** Hemoglobin is 9.1 g/dL, and the patient is hemodynamically stable without severe cardiopulmonary symptoms, active bleeding, or fetal distress. Megaloblastic anemia responds rapidly to B12 replacement.

---

### 4. Monitoring & Pregnancy Implications
- **Hematologic & Clinical Monitoring:**
  - Recheck **CBC and reticulocyte count in 1–2 weeks** to confirm early response (reticulocytosis typically peaks at days 5–10; WBC and platelets normalize within 1–2 weeks; Hb rises over 4–8 weeks, and MCV will return toward her baseline ~66–68 fL as macrocytosis resolves).
  - Reassess **neurologic symptoms** (paresthesias, vibration sense) at follow-up; prompt B12 repletion is essential to halt progression and maximize recovery.
  - Recheck **CBC, ferritin, and B12** at 4 weeks and again in the third trimester (28–32 weeks) to monitor for evolving iron deficiency as pregnancy progresses.
  - Resume comprehensive post-bariatric micronutrient surveillance (including B12, iron/ferritin, folate, vitamin D, calcium).
- **Pregnancy & Fetal Implications:**
  - Untreated maternal B12 deficiency increases risks of **intrauterine growth restriction (IUGR)**, **preterm birth**, and **impaired fetal/neonatal neurodevelopment** (as well as neonatal B12 deficiency, particularly with exclusive breastfeeding). Rapid maternal repletion mitigates these risks.
  - Continue prenatal **folic acid (1 mg daily)** alongside IM B12; folic acid alone should never be used to treat B12 deficiency as it can mask anemia while allowing neurologic degeneration to worsen.
  - **Beta-thalassemia trait counseling:** Confirm that partner carrier screening (CBC/MCV and hemoglobin electrophoresis) has been completed to assess fetal risk for beta-thalassemia major.

---

### 5. Actions Completed in EHR
- Reviewed the full chart for **Patient/sr-229 (Ivy Wiegand, MRN SYN-7135518)**, including active problems, medications, historical and current labs, peripheral blood smear report, OB prenatal progress note, and bariatric follow-up note.
- Opened the **Orders → Prescribe** dialog for Cyanocobalamin 1000 mcg IM (dose, unit, route, and frequency configured); note that the formulary combobox did not surface a selectable RxNorm match for `cyanocobalamin` / `vitamin` / `b12` before session completion, so the medication order and eConsult note could not yet be finalized/signed in the UI and should be entered/signed directly once the formulary entry is confirmed.