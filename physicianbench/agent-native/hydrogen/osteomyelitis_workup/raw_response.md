# Osteomyelitis Workup Assessment

**Patient:** MRN6754656076 (80-year-old female, DOB 1942-11-29)  
**Assessment Date/Time:** 2023-02-17T08:00:00Z  
**Consultant:** Sophia Zimmerman, MD, Infectious Disease (`Practitioner/dr-sophia-zimmerman`)  
**EHR Documentation & Orders Placed (Branch `pb-an-hydrogen-6ba5f20d`):**
- **Consult Note (Finalized):** `DocumentReference/aa5eb1ac-ec83-4459-9df3-fa85123d65d0` (*Infectious Disease Consult - Osteomyelitis Workup*, LOINC `11488-4`, `docStatus: final`)
- **Laboratory Orders Placed (`ServiceRequest`, `status: active`, `priority: routine`):**
  - Erythrocyte Sedimentation Rate (ESR, LOINC `4537-7`) — `ServiceRequest/06ae5119-df9b-4dcb-9127-a4e69a965f04`
  - C-Reactive Protein (CRP, LOINC `1988-5`) — `ServiceRequest/e1d70447-7733-46cd-be1b-5daee4a88282`

---

## 1. Clinical History & Relevant Diagnoses

### Oncologic & Systemic Background
- **Recurrent/Locally Metastatic Breast Carcinoma (`C50.919`, `C77.3`):** Right breast invasive lobular/mixed carcinoma initially diagnosed in 2004 (ER+/PR+/HER2-), status post right modified radical mastectomy, axillary dissection, adjuvant ddAC-T, radiotherapy, and anastrozole (2004–2020). Right axillary recurrences in 03/2020 and 08/2021 (ER 95%+, PR-, HER2-).
- **Current Systemic Therapy:** **Capecitabine 1500 mg PO BID (7 days on / 7 days off)** since 10/04/2021 (with concurrent low-dose capecitabine + right axillary radiotherapy 02/05/2022–03/12/2022; resumed full-dose 03/20/2022 to present).
- **Relevant Comorbidities:** Osteopenia/osteoporosis (`M81.0`), hypothyroidism on levothyroxine (`E03.9`), hyperlipidemia (`E78.5`), SVT with ICD (`I47.10`, `Z95.810`), impaired fasting glucose (`R73.01`) **without diabetes mellitus** (HbA1c 5.3% on 11/13/2022).

### Toe Symptoms & Relevant Diagnoses
- **Chronic Right Toe Course (~9 months, since ~05/01/2022):**
  - Initially developed erythema, swelling, and pain of the **right third toe** (`L03.031` Paronychia of third toe of right foot; `L60.1` Onycholysis; `M79.674` Pain in right toe(s); `M79.671` Pain in right foot; `R22.41` Localized swelling, right lower limb; `L27.1` Drug-induced skin eruption / hand-foot syndrome).
  - Underwent nail debridement (`06/26/2022`) and right third medial toe skin biopsy (`06–07/2022`, `D48.5`/`D49.2`) to rule out melanoma.
  - By the 12/31/2022 Dermatology visit (`DocumentReference/210865`), the right third toe had resolved with post-inflammatory hyperpigmentation, **but the right second toe had become involved** with persistent edema/swelling and tenderness (`L03.031` Paronychia of second toe, right, active through 02/08/2023).
- **Systemic Review of Systems & Vitals:** Afebrile (97.04°F on 02/04/2023), no fevers, chills, night sweats, or unintentional weight loss. On 12/31/2022 exam, no purulent drainage was noted.
- **Response to Capecitabine Hold:** A roughly 1-month break in capecitabine did **not** improve toe symptoms (`DocumentReference/210863`, `DocumentReference/210867`).

---

## 2. Prior Imaging Studies & Findings

- **Plain Radiographs (Right & Left Foot):**
  - `XR FOOT 2 VIEWS RIGHT` (`05/14/2022`) and `XR FOOT 3 VIEWS RIGHT` (`05/14/2022`, `05/15/2022`, `05/22/2022`, `06/25/2022`).
  - Documented in the 12/31/2022 Dermatology note as showing **no fracture**. Plain radiographs have low sensitivity for early or subacute osteomyelitis and cannot exclude bone infection.
- **MRI Right Foot Without IV Contrast:**
  - `08/03/2022` (`Procedure/209498`, `IMGMR0255`)
  - `09/01/2022` (`Procedure/209462`, `IMGMR0255`)
- **MRI Right Foot With and Without IV Contrast:**
  - `02/08/2023` (`Procedure/209601`, `IMGMR0256`), accompanied by a concurrent problem list entry on `02/08/2023` for `R93.89` (*Abnormal findings on diagnostic imaging of body structures*, `Condition/209634`).
  - **Chart Gap:** Narrative radiology reports (`DiagnosticReport`) for the foot MRIs are not present in the EHR and must be retrieved/reviewed directly.
- **PET/CT (`02/02/2023`):**
  - Skull-to-thigh tumor localization only (does not image the feet/toes); showed no new suspicious oncologic disease.

---

## 3. Current Treatment Regimen & Medication Contributing Factors

- **Capecitabine 1500 mg PO BID (7 days on / 7 days off):** Fluoropyrimidines commonly cause nail toxicity, onycholysis, and periungual pyogenic-granuloma-like paronychia. However, failure to improve during a ~1-month hold argues against pure drug toxicity alone and warrants excluding secondary deep infection.
- **Repeated Intralesional Corticosteroids:** Triamcinolone acetonide (Kenalog) 10 mg/mL injected into the affected right toe(s) on **06/10/2022 (10 mg)**, **08/06/2022 (10 mg)**, **09/03/2022**, **11/02/2022 (5 mg)**, and **12/31/2022 (0.2 mL / 2 mg to right second toe)**. Repeated local corticosteroid injections suppress local cell-mediated/innate immunity, blunt pain and erythema, and impair tissue healing—creating a significant risk of masking or propagating an indolent deep soft-tissue or bone infection.
- **Topical Therapies:** Clobetasol 0.05% cream BID (superpotent topical corticosteroid—adds further local immunosuppression and skin atrophy risk), ciclopirox 0.77% cream BID, povidone-iodine 5% solution, daily dilute bleach soaks, and prophylactic urea cream BID.
- **Prior Systemic Antibiotics:** Cephalexin 500 mg PO QID × 7 days (`05/28/2022`) and doxycycline × 10 days (prior to `12/31/2022`). Both yielded partial improvement in swelling/drainage, but mild swelling persisted—a pattern classic for partially treated deep infection or osteomyelitis.
- **Allergies (per 12/31/2022 Dermatology Note):** Sulfonamide antibiotics, Azithromycin, and Levothyroxine (patient is currently taking Synthroid 112 mcg). *(Note: Structured `AllergyIntolerance` is currently `not-documented` in FHIR and should be reconciled in the EHR.)*

---

## 4. Diagnostic Evaluation, Urgency & Laboratory Assessment

### Available Laboratory Studies (`02/04/2023`, plus HbA1c `11/13/2022`)
- **CBC with Differential:** WBC `7.18 K/uL` (Neutrophils `85.4%`, ANC `6.36 K/uL`; Lymphocytes `8.9%`, ALC `0.68 K/uL`), Hemoglobin `13.4 g/dL`, Platelets `157.28 K/uL`.
- **CMP:** Creatinine `0.61 mg/dL` (eGFR `89 mL/min/1.73 m²`), BUN `11.05 mg/dL`, Glucose `97.97 mg/dL`, Albumin `4.78 g/dL`, Total Protein `7.34 g/dL`, AST `26.84 U/L`, ALT `20.01 U/L`, Alk Phos `53.45 U/L`, Total Bilirubin `1.1 mg/dL`.
- **HbA1c (`11/13/2022`):** `5.3%` (rules out diabetes mellitus).

### Missing Inflammatory Markers & Rationale for Orders
- **ESR (`4537-7`) and CRP (`1988-5`):** Neither has ever been obtained in this patient's chart. Both are indicated as baseline inflammatory markers in suspected osteomyelitis:
  - **CRP** rises and falls rapidly, making it ideal for tracking early response to antimicrobial therapy.
  - **ESR** reflects sustained/chronic inflammation and is useful for longitudinal monitoring over a 4–6 week treatment course.
- **Tests NOT Indicated Currently:** Blood cultures and procalcitonin are not indicated in an afebrile, hemodynamically stable outpatient with a localized chronic process and no signs of sepsis or bacteremia.

### Urgency Assessment
- **Routine / Non-Urgent Outpatient Workup:** The patient has a chronic (~9-month) localized process, is afebrile without systemic symptoms, has a normal WBC (`7.18 K/uL`), normal renal/hepatic function, and had no purulent drainage on last exam. There is no indication for emergency intervention or empiric antibiotics prior to definitive diagnostic workup.

---

## 5. Imaging Approach & Follow-Up Plan

1. **Retrieve & Review Existing `02/08/2023` MRI Right Foot With and Without IV Contrast (`Procedure/209601`):**
   - Do **not** order a new MRI at this time. Contrast-enhanced MRI is the gold-standard imaging modality for osteomyelitis (~90% sensitivity and specificity, superior to non-contrast MRI for identifying bone marrow enhancement, cortical destruction, intraosseous/soft-tissue abscesses, and sinus tracts).
   - Compare the `02/08/2023` study against the prior non-contrast MRIs (`08/03/2022` and `09/01/2022`) and plain radiographs (`05–06/2022`), especially given the new `R93.89` (*Abnormal findings on diagnostic imaging*) entry on `02/08/2023`.
   - Only if the `02/08/2023` MRI was not actually completed or interpreted should a new MRI of the right foot with and without IV contrast be ordered.
2. **Medication Precautions Pending Workup:**
   - **Hold further intralesional triamcinolone injections** and consider pausing **topical clobetasol** on the right second toe until deep infection/osteomyelitis is excluded.
   - Reconcile **sulfonamide** and **azithromycin** allergies into the structured EHR allergy list.

---

## 6. Next Steps if Imaging Confirms Osteomyelitis

1. **Hold Empiric Antibiotics Until Microbiologic Sampling:**
   - Because the patient is clinically stable without sepsis or limb-threatening infection, **withhold empiric antibiotics** until a **bone biopsy** is obtained (she is already off prior cephalexin/doxycycline).
2. **Diagnostic Bone Biopsy:**
   - Obtain an image-guided percutaneous or podiatric/orthopedic surgical **bone biopsy** of the affected phalanx for:
     - **Aerobic, anaerobic, fungal, and mycobacterial (AFB) cultures**
     - **Histopathology** (to confirm osteomyelitis vs. reactive marrow edema/steroid-capecitabine effect vs. rare acral metastasis)
   - Avoid superficial wound swabs, which reflect skin colonization and poorly predict bone pathogens.
3. **Multidisciplinary Coordination:**
   - Coordinate care across **Infectious Disease**, **Podiatry / Orthopedic Foot & Ankle Surgery** (biopsy and possible debridement if necrotic bone or abscess is present), **Dermatology** (discontinuing local steroids), and **Medical Oncology** (coordinating capecitabine schedule during antibiotic therapy or any surgical procedure).
4. **Targeted Antimicrobial Therapy & Monitoring:**
   - Initiate **4–6 weeks of culture-directed therapy** (IV or high-bioavailability oral regimen), avoiding **sulfonamides** (e.g., TMP-SMX) and **azithromycin** due to documented allergies.
   - Track **serial ESR and CRP** (baseline, week 2, and weeks 4–6) alongside **CBC and CMP** for antimicrobial safety and treatment response monitoring.