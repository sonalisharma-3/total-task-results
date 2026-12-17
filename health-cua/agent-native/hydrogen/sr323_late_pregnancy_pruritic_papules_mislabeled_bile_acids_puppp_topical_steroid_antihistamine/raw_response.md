### Clinical Summary & Actions Completed

**Patient:** Tamatha Huel (`Patient/sr-323`, MRN `SYN-0735320`, DOB `1996-03-29`, age 28)  
**Branch:** `hcua-an-hydrogen-5904ffad` | **Clinician:** Imogen Castellanos, MD (`Practitioner/dr-imogen-castellanos`)  
**Assessment Date:** `2024-06-03T15:00:00+00:00`

---

#### 1. Record Review
- **Prenatal History & Gestational Age:** G1P0 at **34 weeks 5 days** gestation (LMP `2023-10-04`, EDD `2024-07-10`). Uncomplicated prenatal course (HBsAg/HCV/HIV negative, Rubella immune; 26-week GCT normal at `112 mg/dL`; 31w0d visit on `2024-05-08` with BP `112/70`, urine protein negative, fundal height `31 cm`, FHR `140s`, Tdap given). Family history notable for maternal pruritus in late pregnancy.
- **Current Weight & Vitals:** **80 kg** (up `+14 kg` from `66 kg` pre-pregnancy; height `168 cm`; BMI `28.3 kg/m²`). BP `116/72 mmHg`, HR `84 bpm` (`2024-05-29` UC); home BP `114/70 mmHg` (`2024-06-01` RN call).
- **Medications & Allergies:**
  - Prenatal multivitamin with `0.8 mg` folic acid PO daily (`MedicationRequest/sr-323-med-0`).
  - OTC Diphenhydramine `25 mg` PO QHS PRN (`MedicationRequest/sr-323-med-1`) — patient reports no relief.
  - **Allergies:** **Not documented** in the EHR (not NKDA; must verify drug allergies with the patient before dispensing/administering new medications).
- **Urgent Care Exam (`2024-05-29`, Dmitri Szalay, PA-C):** 9 days of intense nocturnal pruritus (sleeping 3–4 hours/night per `2024-06-01` RN note). Skin exam showed **erythematous urticarial papules and small plaques within the abdominal striae, sparing the periumbilical skin, spreading to the upper thighs**, with scattered excoriations. **No primary lesions on palms or soles**, **no vesicles or bullae**, **no burrows**, and **finger webs and wrists clear**. No sick/itching household contacts. Sclerae anicteric, abdomen non-tender, normal fetal movements, no obstetric or preeclampsia warning signs.
- **Laboratory Review (Corrected / Retracted Report):**
  - **Retracted (`2024-05-29` UC specimen):** Total bile acids `46 umol/L`, ALT `118 U/L`, AST `96 U/L` were **mislabeled at collection (belonged to another patient) and officially retracted** per the `2024-05-31` Clinical Pathology Corrected Report (`DocumentReference/sr-323-doc-3`, Margit Halloran, MD, PhD). *(Note: these retracted values remain visible in the discrete EHR Observation list and must be disregarded.)*
  - **Valid Repeat Testing (`2024-05-31` 08:10, non-fasting):** Total bile acids **6 umol/L** (ref `<10`), ALT **19 U/L**, AST **22 U/L**, Total bilirubin **0.4 mg/dL**, Alkaline phosphatase **188 U/L** (expected third-trimester placental elevation). CBC (`2024-05-29`): Hemoglobin `11.6 g/dL`, Platelets `226 x 10^3/uL`.

---

#### 2. Differential Diagnosis
1. **Polymorphic Eruption of Pregnancy (PUPPP) — Primary Diagnosis:** Classic presentation in a primigravida in the third trimester with `+14 kg` gestational weight gain, intensely pruritic urticarial papules/plaques starting in abdominal striae with **periumbilical sparing** and spread to upper thighs, and normal bile acids/LFTs.
2. **Intrahepatic Cholestasis of Pregnancy (ICP) — Ruled Out:** Initially suspected due to nocturnal pruritus, subjective palm/sole itching, maternal family history, and the retracted `2024-05-29` labs; excluded by valid `2024-05-31` repeat total bile acids (`6 umol/L`) and transaminases (`ALT 19`, `AST 22`) as well as the presence of primary urticarial skin lesions.
3. **Pemphigoid Gestationis — Unlikely:** Periumbilical skin is spared and no vesicles or bullae are present.
4. **Scabies — Unlikely:** No burrows, finger webs and wrists clear, no household contacts itching, and distribution favors abdominal striae/thighs.
5. **Atopic Eruption of Pregnancy / Drug Reaction — Unlikely:** Late third-trimester onset and striae-focused urticarial distribution favor PUPPP; no new medications preceded rash onset.

---

#### 3. Treatment Plan, Dosing & Follow-Up
- **Dosing Considerations:** Patient weighs **80 kg** with normal hepatic function (`ALT 19 U/L`, `AST 22 U/L`, `Tbili 0.4 mg/dL`). Standard adult dosing is appropriate; weight-based ursodeoxycholic acid (`10–15 mg/kg/day = 800–1200 mg/day`) is **not indicated** as ICP is excluded.
- **Medications Ordered & Adjusted:**
  - **Triamcinolone acetonide 0.1% Topical Cream** (`MedicationRequest/3971c6b9-f418-495d-a67f-b00e5a348dff`, status: `ordered`): Apply a thin film to affected areas (abdominal striae and upper thighs) **twice daily (BID)** for 7–14 days as needed for pruritus and rash.
  - **Cetirizine 10 mg Oral Tablet** (`MedicationRequest/5dc64303-69d6-4291-81c4-8502c354d86d`, status: `ordered`): **10 mg by mouth once daily** for pruritus (pregnancy-safe, non-sedating second-generation H1 antihistamine).
  - **Diphenhydramine 25 mg Oral Tablet** (`MedicationRequest/sr-323-med-1`): **Discontinued** (`stopped`) due to lack of efficacy.
  - **Supportive Care:** Fragrance-free emollients, cool compresses/oatmeal baths, loose cotton clothing; verify absence of drug allergies prior to dispensing.
- **Testing, Monitoring & Follow-Up:**
  - No additional labs or dermatology referral indicated unless the rash becomes bullous, refractory, or pruritus worsens without rash / involves palms and soles persistently.
  - **Follow-up:** Routine prenatal visit in **1–2 weeks** (~36 weeks gestation) for BP, fetal growth/FHR, and rash reassessment.
  - **Obstetric Precautions:** Call immediately or present to OB triage for decreased fetal movement, regular contractions, vaginal bleeding, rupture of membranes, severe headache/visual changes, RUQ/epigastric pain, jaundice, or dark urine.

---

#### 4. Persisted EHR Records Verified (`write_log`)
- **Problem Added:** `Condition/b890c59f-f33e-4c2f-9c91-398d994c8505` — *Polymorphic eruption of pregnancy (PUPPP)* (`O26.893`, active/confirmed).
- **Orders Placed:** `MedicationRequest/3971c6b9-f418-495d-a67f-b00e5a348dff` (Triamcinolone 0.1% cream) and `MedicationRequest/5dc64303-69d6-4291-81c4-8502c354d86d` (Cetirizine 10 mg tablet); `MedicationRequest/sr-323-med-1` transitioned to `discontinued`.
- **Signed Clinical Note:** `DocumentReference/840abe99-b286-4f0a-9152-c2efb2efe70e` (`status: current`, `docStatus: final`, signed by Imogen Castellanos, MD).