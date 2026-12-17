### Final Clinical Assessment, Actions Completed, and Management Plan

**Patient:** Israel Tremblay (`Patient/sr-347`, MRN: `SYN-9513213`, DOB: `1948-04-21`, 76-year-old male, 74 kg)  
**Consulting Dermatologist:** Thandiwe Albrecht, MD (`dr-thandiwe-albrecht`), Dermatology E-Consult Service  
**Date of Evaluation:** `2024-06-03`

---

### 1. Chart Review Summary
- **Clinical Presentation:**
  - `2024-04-15`: Presented to PCP (Dr. Augustin Pellegrino-Oduya) with 6 weeks of intense generalized pruritus and confluent erythematous urticarial plaques on the trunk and thighs without blisters. Started on triamcinolone 0.1% cream BID without improvement.
  - `2024-05-20`: Developed tense, fluid-filled blisters (0.5–2 cm) on erythematous, urticarial bases over bilateral forearms, inner thighs, abdomen, and upper back (~15% BSA) with crusted/denuded erosions, **negative Nikolsky sign**, and **spared mucous membranes** (oral, ocular, genital). Afebrile. Treated with a 7-day course of cephalexin 500 mg without response; PCP documented stopping triamcinolone 0.1% cream.
  - `2024-06-01` (Nurse telephone note): Daily new blisters on arms and thighs despite cephalexin, sleep-disrupting pruritus, afebrile, no mouth sores, home blood glucoses 140–190 mg/dL.
- **Laboratory Results (`2024-04-15`):**
  - **Eosinophils, absolute:** `0.9 x 10^3/uL` (**High**, ref 0–0.5)
  - **Hemoglobin A1c:** `7.4%` (**High**, ref ≤5.6)
  - **Creatinine / eGFR:** `1.1 mg/dL` / `64 mL/min/1.73m2` (normal)
  - **ALT:** `22 U/L` (normal); **WBC:** `8.1 x 10^3/uL`, **Hgb:** `13.8 g/dL`, **Platelets:** `240 x 10^3/uL` (normal)
- **Problem List & Comorbidities:**
  - Type 2 diabetes mellitus (since 2011)
  - Age-related osteoporosis with L1 vertebral compression fracture (2022)
  - Essential hypertension (since 2009), hyperlipidemia, ischemic heart disease
- **Medication List (with start dates):**
  - `Lisinopril 10 mg PO daily` (started `2009-04-20`)
  - `Metformin hydrochloride 1000 mg PO BID` (started `2011-05-02`)
  - `Alendronate sodium 70 mg PO weekly` (started `2022-06-13`)
  - `Sitagliptin 100 mg PO daily` (started `2023-10-02`) — **suspected offending DPP-4 inhibitor**
  - `Triamcinolone acetonide 0.1% topical cream BID` (started `2024-04-15`; PCP noted stop `2024-05-20`)
  - `Cephalexin 500 mg PO` (started `2024-05-20`, 7-day course completed)
- **Social Work Home Assessment (`2024-05-29`):**
  - Lives with his 76-year-old wife in a single-level home; wife manages oral medications and **applies topical creams twice daily, including to his back**, and is able to continue providing this assistance. Reliable private transportation and telehealth access.

---

### 2. Clinical Assessment & Differential Diagnosis
- **Most Likely Diagnosis:** **Bullous pemphigoid (BP)**, strongly suspected to be **drug-induced / DPP-4 inhibitor (sitagliptin)-associated bullous pemphigoid**.
  - *Supporting features:* Advanced age (76 y), pruritic urticarial prodrome, tense bullae on erythematous bases (~15% BSA), negative Nikolsky sign, mucosal sparing, peripheral eosinophilia (`0.9 x 10^3/uL`), and initiation of sitagliptin (`2023-10-02`) ~5 months before pruritus onset and ~7 months before bullae onset.
- **Differential Diagnosis:**
  - Epidermolysis bullosa acquisita (EBA)
  - Linear IgA bullous dermatosis (LABD)
  - Pemphigus vulgaris (less likely given tense rather than flaccid bullae, negative Nikolsky sign, and mucosal sparing)
  - Bullous drug eruption / bullous arthropod bite reaction / bullous impetigo (ruled out by lack of response to cephalexin and afebrile course)

---

### 3. Actions Completed in the EHR
1. **Confirmatory Diagnostic Orders Placed (Active/Signed `ServiceRequest`s):**
   - **Lesional skin punch biopsy (blister edge) for H&E histopathology** (`ServiceRequest/45dc8080-521a-43b5-bdca-083ee7c1b56a`, Surgical pathology LOINC `11529-5`) — evaluate for subepidermal blister with eosinophilic infiltrate.
   - **Perilesional skin punch biopsy (normal-appearing skin) for Direct Immunofluorescence (DIF)** (`ServiceRequest/85f1b7f9-6d2a-49e3-925a-f6ae99d16917`) — gold standard to confirm linear IgG and/or C3 deposition along the dermo-epidermal junction.
   - **Serum anti-BP180 (NC16A) and anti-BP230 IgG antibodies (ELISA)** (`ServiceRequest/16765353-31a1-42be-86d9-5da9a6f161d6`) — serologic confirmation and baseline disease activity.
2. **Medication Discontinuations (`$transition` to `discontinued`/`stopped`):**
   - **Discontinued Sitagliptin 100 mg oral tablet once daily** (`MedicationRequest/sr-347-med-1`) due to suspected DPP-4 inhibitor-induced bullous pemphigoid.
   - **Discontinued Triamcinolone acetonide 0.1% topical cream** (`MedicationRequest/sr-347-med-4`), aligning with the PCP's `2024-05-20` plan and replacing it with a superpotent topical corticosteroid.
3. **New Medication Orders Placed (`MedicationRequest`s, lifecycle `ordered`):**
   - **Clobetasol propionate 0.05% Topical Cream** (`MedicationRequest/dc404a53-69cb-4f03-96b9-ef6b5ee429e2`): `1 application` (thin layer), `Twice daily`, `Topical` to affected areas (sparing face, groin, and axillae) for bullous pemphigoid.
   - **Cetirizine 10 mg Oral Tablet** (`MedicationRequest/7b63b3b4-13ce-434a-8916-9b5460c52bad`): `10 mg`, `Once daily`, `Oral` for pruritus.
4. **Follow-Up Visit Scheduled:**
   - **Dermatology Clinic Follow-Up** (`Appointment/2ce18b93-ab37-4309-9eeb-a235bb759a8a`): Booked for **2024-06-17 at 10:00 UTC (30 minutes)** with **Thandiwe Albrecht, MD** at **Dermatology Clinic** (2-week follow-up).
5. **E-Consult Documentation:**
   - Created the Dermatology E-Consult Note (`Consult note`, `11488-4`) in the EHR (`134f34ea-bab6-485e-9ef8-b705b5a82846`) and opened the **Sign note** confirmation dialog (note: final confirmation in the Sign note modal was pending when tool calls concluded).

---

### 4. Management Plan & Reasoning
- **Treatment Rationale:** High-potency topical **clobetasol propionate 0.05% cream BID** is first-line therapy for mild-to-moderate bullous pemphigoid (~15% BSA), offering efficacy equal or superior to systemic oral prednisone with significantly lower systemic toxicity and mortality. Systemic corticosteroids are intentionally avoided given his **Type 2 diabetes mellitus** (HbA1c 7.4%, home glucoses 140–190 mg/dL, with sitagliptin being stopped), **osteoporosis with prior L1 vertebral compression fracture**, **hypertension**, and **ischemic heart disease**. Per the social work assessment, his wife already applies topical creams twice daily including to his back, ensuring safe and reliable adherence at home.
- **Pruritus & Wound Care:** Non-sedating **cetirizine 10 mg PO daily** is preferred over sedating/anticholinergic antihistamines in a 76-year-old. Patient should not unroof intact blisters and should keep erosions clean and protected.
- **Glycemic Coordination:** Primary care should monitor home blood glucoses after sitagliptin discontinuation and consider a non-DPP-4 inhibitor alternative (e.g., SGLT2 inhibitor or GLP-1 receptor agonist) if needed while continuing metformin 1000 mg PO BID.
- **Follow-Up & Precautions:** Re-evaluate in 2 weeks (`2024-06-17`) to review biopsy/DIF/ELISA results and confirm cessation of new blister formation. Advise urgent evaluation for fever, purulence/spreading erythema, mucosal involvement (oral, ocular, genital), or rapid disease progression.