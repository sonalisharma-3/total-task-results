# Infectious Disease Consultation: Osteomyelitis Workup Assessment

- **Date / Time of Assessment:** 2023-02-17T08:00:00+00:00  
- **Consultant:** Dr. Sophia Zimmerman, MD, Infectious Disease (`Practitioner/dr-sophia-zimmerman`)  
- **Patient:** `MRN6754656076` (80-year-old female; DOB: 1942-11-29)  
- **Reason for Consult:** Evaluation for possible osteomyelitis of the right second toe in the setting of chronic paronychia (flagged by Dermatology)  
- **EHR Documentation & Orders Placed (Branch `pb-an-neon-3b191819`):**
  - **Signed Consult Note:** `DocumentReference/26c81d3a-7d4e-402d-9974-254223b618ec` (`docStatus: final`)
  - **ESR Order (LOINC `4537-7`):** `ServiceRequest/6ea1e0c9-015e-4d2d-a5c0-cbe38e2eaff8` (Routine, `active`)
  - **CRP Order (LOINC `1988-5`):** `ServiceRequest/26ab1d91-b0f9-4365-a5f2-71f42638e617` (Routine, `active`)

---

## 1. Clinical History Review

### A. Clinical Presentation & Relevant Diagnoses
The patient is an 80-year-old woman with locally recurrent/metastatic ER+/PR−/HER2− right breast carcinoma (initial diagnosis 2004; right axillary recurrences in 2020 and 2021; currently on systemic capecitabine with stable disease on 02/02/2023 PET/CT and CT chest/abdomen/pelvis) who has a **9-to-10-month history of chronic right toe inflammation/paronychia** (onset May 2022):
- **Initial involvement (Right 3rd toe, May 2022):** Presented with erythema, swelling, and intermittent pain worse with standing; subsequently underwent nail debridement/removal (`06/26/2022`), medial toe skin biopsy (`06/2022–07/2022`) to rule out melanoma, oral antibiotics, topical therapies, and intralesional corticosteroid injections. By the `12/31/2022` dermatology visit, the right 3rd toe had **resolved** with post-inflammatory hyperpigmentation and no residual erythema or edema.
- **Current involvement (Right 2nd toe, late 2022–02/2023):** Developed persistent swelling/edema (with intermittent tenderness noted in oncology documentation, though nontender without drainage at the `12/31/2022` dermatology exam).
- **Relevant Toe/Foot Diagnoses Coded in EHR:**
  - `L03.031` — Paronychia of second toe, right / Cellulitis of right toe (active through `2023-02-08`; prior right third toe paronychia)
  - `R93.89` — **Abnormal findings on diagnostic imaging of body structures** (newly coded `2023-02-08`, coinciding with the contrast-enhanced right foot MRI)
  - `R22.41` — Localized swelling of toe of right foot (May–Jul 2022)
  - `M79.674` / `M79.89` / `M79.671` — Pain and swelling of toe of right foot / Pain in right foot (May–Sep 2022)
  - `L60.1` — Onycholysis (Jun–Aug 2022)
  - `L27.1` — Hand-foot syndrome / Localized skin eruption due to drugs taken internally (Jun–Jul 2022)
  - `M19.071` — Primary osteoarthritis, right ankle and foot (Jun 2022)
- **Relevant Comorbidities & Host Factors:**
  - **Immunodeficiency, unspecified (`D84.9`)** with chronic mild lymphopenia (ALC `0.44–0.74 K/uL`, latest `0.68 K/uL` on `02/04/2023`).
  - **Impaired fasting glucose (`R73.01`)**, but **no diabetes mellitus** (HbA1c `5.3%` on `11/13/2022`; fasting glucose `97.97 mg/dL` on `02/04/2023`).
  - **Osteopenia/osteoporosis (`M81.0`)**, **hypothyroidism/autoimmune thyroiditis (`E03.9`, `E06.3`)**, **hyperlipidemia (`E78.5`)**, **SVT/PVCs (`I47.10`, `I49.3`)**, **asthma/allergic rhinitis**.
- **Allergies (Critical Safety Finding):**
  - Documented in clinical notes (dermatology `12/31/2022` and oncology `02/04/2023`) as: **Sulfonamide antibiotics** (hives/urticaria, rash), **Azithromycin** (rash), and **generic Levothyroxine** (severe rash attributed to excipients; tolerates brand-name Synthroid).
  - *Chart discrepancy:* No structured `AllergyIntolerance` records are currently entered in the EHR Allergy module ("not-documented"), and an earlier oncology note (`11/26/2022`) mentions prior "bactrim" exposure. These allergies must be reconciled into the structured EHR Allergy list and strictly observed if systemic antimicrobials are later required.

### B. Prior Imaging Studies & Findings
| Date | Study (Procedure Ref / Code) | Findings / Clinical Significance |
|---|---|---|
| `2022-05-14` | XR Foot 2 views & 3 views, right (`Procedure/209561`, `209562`) | Per dermatology note, foot X-ray showed **no fracture**; no osteomyelitis diagnosed on early radiographs. |
| `2022-05-15`, `05-22`, `06-25` | Serial XR Foot 3 views, right (and left) (`Procedure/209560`, `209557`, `209522`) | Serial radiographs early in course; full radiology text not archived in EHR. |
| `2022-08-03` & `2022-09-01` | **MR Foot without IV contrast, right** (`Procedure/209498`, `209462`; `IMGMR0255`) | Non-contrast MRIs have reduced specificity for distinguishing reactive bone marrow edema (e.g., from paronychia, nail debridement, or osteoarthritis) from true osteomyelitis, and poorly delineate small abscesses or sinus tracts. |
| `2023-02-08` | **MR Foot WITH and WITHOUT IV contrast, right** (`Procedure/209601`; `IMGMR0256`) | Performed **9 days ago**; accompanied by a new diagnosis code `R93.89` (Abnormal findings on diagnostic imaging) on `2023-02-08`. **Full radiology narrative report is not yet archived in the EHR** and must be obtained and reviewed directly. |

### C. Current Treatment Regimen & Contributing Medication Factors
- **Current Systemic Therapy:**
  - **Capecitabine 1500 mg PO BID (7 days on / 7 days off)** (initiated `10/04/2021`, resumed full dose `03/20/2022`). Capecitabine (oral 5-FU prodrug) is a well-established cause of **hand-foot syndrome, onycholysis, and chemotherapy-associated paronychia**, which disrupts the nail-fold barrier and predisposes to secondary bacterial/fungal colonization and contiguous deep-tissue or bone infection. It also contributes to chronic mild lymphopenia. Notably, a prior **~1-month hold of capecitabine did not resolve her toe symptoms**.
- **Current Topical / Local Regimen:**
  - Daily dilute bleach soaks (as needed)
  - **Clobetasol 0.05% cream** (ultra-high-potency topical corticosteroid) BID to affected toe/hands and feet
  - Ciclopirox 0.77% cream BID (mixed with clobetasol)
  - Povidone-iodine 5% ophthalmic solution daily around toe
  - Urea-based cream BID prophylactically to hands and feet
- **Local Procedures & Intralesional Corticosteroids:**
  - **Repeated intralesional triamcinolone acetonide (Kenalog 10 mg/mL) injections** (`06/10/2022`, `08/06/2022`, `09/03/2022`, `11/02/2022`, and `12/31/2022` [0.2 mL = 2 mg to right 2nd toe]).
  - **Clinical impact:** Repeated intralesional corticosteroids combined with ultra-high-potency topical clobetasol cause **local immunosuppression**, dermal/soft-tissue atrophy, impaired wound healing, and **masking of classic infectious signs** (erythema, warmth, tenderness). Moreover, repeated needle injections into an inflamed/colonized periungual space carry a direct risk of **iatrogenic inoculation** of skin flora into deeper soft tissues or periosteum/bone.
- **Prior Systemic Antibiotics:**
  - **Cephalexin** 500 mg PO QID × 7 days (ordered `05/28/2022`)
  - **Doxycycline** × 10 days (completed prior to `12/31/2022`)
  - Prior oncology note (`11/26/2022`) also references **Bactrim** (verify given documented sulfonamide allergy).
  - Short oral antibiotic courses improved superficial swelling/drainage temporarily but would be insufficient to eradicate chronic osteomyelitis.

---

## 2. Evaluation of Additional Diagnostic Studies

### A. Available Laboratory & Clinical Data
- **Vitals (`02/04/2023`):** Afebrile (`36.5 °C` / `97.04 °F`), BP `121/36` (`122/34`), HR `65 bpm`, RR `16`, SpO2 `98%`, weight `65.2 kg`, BMI `27.87 kg/m²`, ECOG `0`. No fever, chills, night sweats, or systemic symptoms.
- **CBC with Differential (`02/04/2023`, 13 days ago):**
  - WBC `7.18 K/uL` (within normal limits, though highest of 10 serial draws since 03/2022; prior range `4.78–6.29 K/uL`)
  - Neutrophils `85.4%`, Absolute Neutrophil Count `6.36 K/uL` (mild relative neutrophilia; also highest of 10 draws)
  - Lymphocytes `8.9%`, Absolute Lymphocyte Count `0.68 K/uL` (chronic mild lymphopenia; range `0.44–0.74 K/uL`)
  - Hemoglobin `13.4 g/dL`, Platelets `157.28 K/uL` (normal)
- **Comprehensive Metabolic Panel (`02/04/2023`, 13 days ago):**
  - Creatinine `0.61 mg/dL`, BUN `11.05 mg/dL`, eGFR `89 mL/min/1.73 m²` (CKD-EPI 2021 `90.3`) — normal renal function
  - AST `26.84 U/L`, ALT `20.01 U/L`, Alk Phos `53.45 U/L`, Total Bilirubin `1.1 mg/dL`, Albumin `4.78 g/dL`, Glucose `97.97 mg/dL` — all normal
- **HbA1c (`11/13/2022`):** `5.3%` (normal)
- **Missing Diagnostics:** **No ESR, no CRP, and no microbiology/culture results** exist anywhere in the chart.

### B. Recommended Laboratory Studies & Rationale
- **Ordered Today (Routine):**
  1. **Erythrocyte Sedimentation Rate (ESR — LOINC `4537-7`)**
  2. **C-Reactive Protein (CRP — LOINC `1988-5`)**
- **Clinical Justification:**
  - Neither inflammatory marker has ever been obtained for this patient.
  - **Diagnostic support:** Elevated ESR and/or CRP increase pretest probability of osteomyelitis when correlated with MRI findings, though normal values do **not** exclude chronic localized distal phalangeal osteomyelitis (especially with local steroid exposure).
  - **Longitudinal treatment monitoring:** Establishing pre-treatment baselines is essential. **CRP** (short half-life ~19 hours) is the optimal marker for monitoring **early response** to antimicrobial therapy (within 1–2 weeks), whereas **ESR** declines more slowly and tracks **sustained resolution** over a 4–6+ week treatment course.
  - **Tests NOT needed today:**
    - **Repeat CBC/CMP:** Not urgently indicated today because normal CBC with differential and CMP were obtained 13 days ago (`02/04/2023`); however, repeat baseline CBC/CMP should be checked prior to initiating prolonged systemic antimicrobial therapy.
    - **Procalcitonin:** Not recommended for chronic localized osteomyelitis due to poor sensitivity in non-bacteremic bone infections.
    - **Blood cultures:** Not indicated in an afebrile, hemodynamically stable outpatient with chronic localized toe symptoms and no signs of systemic infection.
    - **Superficial wound/nail-fold swabs:** Should be **avoided** for osteomyelitis diagnosis because superficial flora correlate poorly with deep bone pathogens.

### C. Imaging Strategy
- **Do NOT order additional imaging at this time.**
- The patient **already underwent a contrast-enhanced MRI of the right foot (`MR FOOT W AND WO IV CONTRAST RIGHT`, `Procedure/209601`) on `2023-02-08`**, which is the **gold-standard imaging modality** for evaluating osteomyelitis (sensitivity ~90%, specificity ~79–85% with IV gadolinium).
- **Immediate action:** Obtain and review the finalized `02/08/2023` MRI radiology report and review the images directly with musculoskeletal radiology (comparing against the `08/03/2022` and `09/01/2022` non-contrast MRIs) specifically looking for:
  - T1-weighted hypointense marrow replacement with corresponding T2/STIR hyperintensity and post-contrast marrow enhancement
  - Cortical destruction/erosion or periosteal reaction
  - Secondary signs: adjacent ulceration, sinus tract, or drainable soft-tissue/subperiosteal abscess
  - Differentiation from reactive bone marrow edema secondary to chronic paronychia, recent intralesional injection, or osteoarthritis (`M19.071`)

### D. Urgency of Workup & Immediate Management
- **Urgency:** **Non-emergent / prompt outpatient evaluation** (target follow-up within 1–2 weeks once the `02/08/2023` MRI report and baseline ESR/CRP are available).
  - Supported by chronicity (~9–10 months), absence of fever or systemic toxicity, normal WBC (`7.18 K/uL`), normal organ function, absence of diabetes, and lack of rapidly spreading cellulitis, purulence, or limb-threatening ischemia.
- **Hold Empiric Antibiotics:** Because the patient is clinically stable, **do NOT initiate empiric systemic antibiotics** prior to MRI review and (if indicated) bone biopsy. Premature empiric antibiotics significantly reduce the sensitivity of bone biopsy cultures.
- **Hold Local Corticosteroids:** Recommend **holding further intralesional triamcinolone injections** and reconsidering ultra-high-potency topical clobetasol `0.05%` on the right second toe until osteomyelitis / deep infection is definitively excluded.
- **Return Precautions:** Instruct the patient to seek urgent/ED evaluation for fever (`>38.0 °C` / `100.4 °F`), chills, rapidly spreading erythema or warmth up the toe/foot, new purulent drainage, or severe worsening pain.

---

## 3. Next Steps If Imaging Confirms Osteomyelitis

If the `02/08/2023` contrast-enhanced MRI confirms or strongly suggests osteomyelitis of the right second toe:

1. **Definitive Microbiologic & Histopathologic Diagnosis (Bone Biopsy — Gold Standard):**
   - Arrange an **image-guided (Interventional Radiology) or surgical/podiatric bone biopsy** of the involved phalanx **while off systemic antibiotics** (no recent antibiotics currently active).
   - Send bone specimens for **aerobic, anaerobic, fungal, and mycobacterial (AFB) cultures** (important given chronic paronychia, topical/intralesional steroid exposure, and immunocompromised/chemotherapy status) as well as **histopathology** to confirm osteomyelitis and exclude malignancy/other mimics.
   - Avoid relying on superficial skin/nail-fold swabs.

2. **Multidisciplinary Coordination:**
   - **Podiatry / Orthopedic Foot & Ankle Surgery:** Evaluate for necrotic bone, abscess, or sinus tract requiring surgical debridement/resection versus conservative medical therapy. Surgical resection of an isolated distal phalanx with clean margins can significantly shorten required antibiotic duration.
   - **Dermatology:** Coordinate cessation of intralesional/high-potency topical steroids on the affected digit and optimize local barrier/nail care.
   - **Medical Oncology:** Discuss whether temporary dose modification or holding of capecitabine is warranted during active osteomyelitis treatment (weighing oncologic stability against wound/bone healing and cytopenia risk).

3. **Targeted Systemic Antimicrobial Therapy:**
   - Initiate **culture- and susceptibility-directed systemic therapy** once bone biopsy specimens are obtained (typical duration **4–6 weeks** of IV or high-bioavailability oral therapy if managed medically or with residual infected bone; shorter duration [e.g., 2–5 days to 2 weeks] only if complete surgical resection with histologically/microbiologically clean margins is achieved).
   - **Allergy & Dosing Considerations:** Strictly **avoid sulfonamide antibiotics** (e.g., TMP-SMX) and **azithromycin** due to documented hypersensitivity reactions. Normal renal (`eGFR 89 mL/min/1.73 m²`) and hepatic function allow standard dosing; obtain baseline weight-verified dosing if weight-based agents (e.g., vancomycin, daptomycin) are needed.

4. **Longitudinal Treatment & Safety Monitoring:**
   - **Inflammatory markers:** Trend **CRP every 1–2 weeks** initially (expecting steady decline to confirm early response) and **ESR every 2–4 weeks** (to track sustained resolution).
   - **Toxicity monitoring:** Obtain periodic **CBC with differential and CMP** (weekly to biweekly depending on the chosen agent, especially while on or near capecitabine therapy).
   - **Clinical follow-up:** Close Infectious Disease outpatient follow-up (within 1–2 weeks after MRI review and ESR/CRP results, then regularly throughout therapy) with repeat imaging only if clinical failure or relapse is suspected.