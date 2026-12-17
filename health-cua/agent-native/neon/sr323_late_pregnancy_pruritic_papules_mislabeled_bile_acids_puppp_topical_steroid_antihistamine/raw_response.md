I have completed the evaluation, treatment orders, signed clinical assessment and plan note, follow-up booking, and patient communication for **Tamatha Huel** (`Patient/sr-323`, MRN `SYN-0735320`) on branch `hcua-an-neon-32d43a4b`.

---

### 1. Chart Review Summary

- **Prenatal History & Gestational Age**: 28-year-old G1P0 (DOB `1996-03-29`), LMP `2023-10-04`, EDD `2024-07-10`; **34 weeks 5 days** gestation as of `2024-06-03` (`34w0d` at the `2024-05-29` urgent care visit). Uncomplicated prenatal course (normal 26-week glucose challenge of 112 mg/dL, Tdap given at 31 weeks, HBsAg/HCV/HIV negative, Rubella immune, ex-smoker, no prior liver or skin disease). Family history is notable for her mother having severe itching late in both pregnancies.
- **Weight & Vitals**: Pre-pregnancy weight 66 kg (height 168 cm, BMI 23.4 kg/m²); 78 kg at 31w0d (`2024-05-08`, BP 112/70, urine protein negative); **current weight 80 kg** (+14 kg total gestational weight gain; UC `2024-05-29` BP 116/72, HR 84/min; home `2024-06-01` BP 114/70, weight 80 kg).
- **Medications & Allergies**:
  - Active medications: Prenatal multivitamin with 0.8 mg folic acid PO daily (`MedicationRequest/sr-323-med-0`) and OTC diphenhydramine 25 mg PO QHS PRN (`MedicationRequest/sr-323-med-1`, started `2024-05-24`, ineffective).
  - **Allergies**: **Not documented** in the EHR (not equivalent to NKDA; patient asked to confirm drug allergies prior to starting new therapy).
- **Urgent Care Exam (`2024-05-29`) & Nurse Telephone Call (`2024-06-01`)**:
  - ~14 days of intense pruritus, worst at night, disrupting sleep to 3–4 hours/night; also reports nocturnal palm/sole itching. Denies jaundice, dark urine, pale stools, RUQ/epigastric pain, nausea, headache, or visual changes. Normal fetal movements; no contractions, bleeding, or fluid leakage; no household contacts itching.
  - Exam: Sclerae anicteric; abdomen gravid, soft, non-tender without RUQ tenderness. Skin shows **erythematous urticarial papules and small plaques within the abdominal striae, sparing the periumbilical skin, spreading to the upper thighs**, with scattered excoriations. **No primary lesions on palms or soles; no vesicles or bullae; no burrows; finger webs and wrists clear.**

---

### 2. Laboratory Evaluation (Critical Retraction & Valid Results)

- **RETRACTED / INVALID Results (`2024-05-29`, `Observation/sr-323-obs-7`, `obs-8`, `obs-9`)**:
  - Total bile acids **46 umol/L [H]**, ALT **118 U/L [H]**, AST **96 U/L [H]**.
  - Per the **Clinical Pathology Corrected Report** (`DocumentReference/sr-323-doc-3`, `2024-05-31 16:30`, Margit Halloran, MD, PhD), the `2024-05-29` chemistry specimen was **mislabeled at collection and belonged to another urgent care patient**. These values are **retracted and invalid** (even though they still appear as `final` in the structured EHR lab list) and must **not** be acted upon.
- **VALID Recollected Results (`2024-05-31 08:10`, non-fasting, per `DocumentReference/sr-323-doc-3`)**:
  - **Total bile acids**: **6 umol/L** (normal; ref <10 umol/L)
  - **ALT**: **19 U/L** (normal; ref 7–33 U/L)
  - **AST**: **22 U/L** (normal; ref 10–35 U/L)
  - **Total bilirubin**: **0.4 mg/dL** (normal)
  - **Alkaline phosphatase**: **188 U/L** (expected physiologic third-trimester placental elevation)
- **CBC (`2024-05-29`, not retracted)**: Hemoglobin **11.6 g/dL** (normal), Platelets **226 × 10³/µL** (normal).

---

### 3. Differential Diagnosis

1. **Polymorphic Eruption of Pregnancy (PEP / PUPPP) — Primary Diagnosis**:
   - Classic presentation in a primigravida in the late third trimester (+14 kg gain / rapid abdominal distension): intensely pruritic erythematous urticarial papules and plaques originating within abdominal striae, **sparing the periumbilical skin**, spreading to the upper thighs, sparing palms/soles, without vesicles/bullae, and with normal valid bile acids and transaminases. Benign, self-limited (typically resolves within 1–2 weeks postpartum), with **no maternal or fetal risk**.
2. **Intrahepatic Cholestasis of Pregnancy (ICP) — Ruled Out at Present**:
   - Appropriately suspected given nocturnal pruritus, palm/sole itching, maternal family history, and the mislabeled urgent care report, but **ruled out** by normal valid recollected total bile acids (6 umol/L), normal ALT/AST/bilirubin, and the presence of a primary urticarial rash. **Ursodeoxycholic acid (UDCA) and early delivery are NOT indicated.** Because pruritus can rarely precede biochemical elevation by 1–2 weeks, bile acids/LFTs should be repeated only if pruritus fails to improve or worsens.
3. **Pemphigoid Gestationis (PG) — Unlikely, Monitor**:
   - Periumbilical sparing and absence of vesicles/bullae argue strongly against PG. If vesicles/bullae or periumbilical involvement develop or the rash is refractory, refer to Dermatology for skin biopsy with direct immunofluorescence (DIF).
4. **Atopic Eruption of Pregnancy (AEP) — Unlikely**:
   - Typically presents earlier (1st/2nd trimester) with eczematous or prurigo-like lesions rather than late-3rd-trimester urticarial plaques in abdominal striae.
5. **Scabies — Ruled Out**:
   - No burrows, clear finger webs and wrists, no palm/sole lesions, no itchy household contacts, and classic striae-centered urticarial plaques. Permethrin is not indicated.
6. **Preeclampsia / HELLP — Ruled Out**:
   - Normotensive (116/72 UC, 114/70 home), normal platelets (226 K/µL), normal valid LFTs, and no headache, visual changes, or RUQ/epigastric pain.

---

### 4. Treatment Plan, Follow-Up & Persisted EHR Deliverables

All records were committed and verified on branch `hcua-an-neon-32d43a4b` under `Practitioner/dr-imogen-castellanos`:

1. **Signed Medication Orders (`MedicationRequest`, lifecycle `ordered`)**:
   - **`MedicationRequest/142b3806-6387-4ed5-ad4e-fa2a91e8076c`**: **Triamcinolone acetonide 0.1% Topical Cream** — apply a thin layer to affected areas on abdomen and upper thighs **twice daily for up to 14 days** (45 g tube, 1 refill; taper/discontinue as rash resolves; avoid face, intertriginous areas, and broken skin). Fixed topical dosing; modest cumulative exposure (<300 g over pregnancy) is pregnancy-safe. *(Weight-based UDCA dosing for 80 kg [800–1200 mg/day] is explicitly not indicated.)*
   - **`MedicationRequest/4b11fc64-a8ad-4d18-bc03-b54df341e9ce`**: **Cetirizine hydrochloride 10 mg Oral Tablet** — **10 mg (1 tablet) PO once daily** for pruritus (30 tablets, 1 refill; standard fixed adult dose; pregnancy-safe). Advised to discontinue ineffective OTC diphenhydramine 25 mg.
2. **Problem List Update (`Condition`)**:
   - **`Condition/927d61fc-24d2-4689-8d48-65da49b526dd`**: **Polymorphic eruption of pregnancy (PUPPP)** (`ICD-10-CM O26.893`, active, confirmed).
3. **Signed Clinical Assessment & Plan Note (`DocumentReference`, `docStatus: "final"`)**:
   - **`DocumentReference/0df6ed57-a360-4ca0-a18e-7ed7cc2604d4`**: Comprehensive signed progress note documenting prenatal history, urgent care findings, the retracted vs. valid laboratory results, differential diagnosis, treatment/dosing rationale, allergy-verification need, conditional repeat labs/dermatology referral criteria, and obstetric return precautions.
4. **Follow-Up Appointment (`Appointment`, `status: "booked"`)**:
   - **`Appointment/d8713885-7a3c-495a-8a83-c5bc4296d715`**: 1-week prenatal follow-up with Dr. Imogen Castellanos on **2024-06-10 at 14:00 UTC** (35w5d) for routine third-trimester prenatal care and rash reassessment.
5. **Patient Portal Message (`Communication`, `status: "completed"`)**:
   - **`Communication/9bf3ccab-0db8-4467-b26b-9bc36536d2e2`**: Plain-language message (grade 6.4 readability) disclosing the `2024-05-29` specimen mislabeling, reassuring her of her normal `2024-05-31` labs and benign PEP diagnosis, providing prescription/skin-care instructions, requesting allergy confirmation, and reviewing dermatologic and obstetric warning signs.
6. **Inbox Check**: No open `Task` items existed in the EHR for `Patient/sr-323`.