# Infectious Disease Consultation — Osteomyelitis Workup Assessment

- **Date / Time of Assessment:** 2023-02-17T08:00:00+00:00  
- **Patient:** MRN6754656076 (80-year-old female, DOB 1942-11-29)  
- **Consulting Service:** Division of Infectious Diseases  
- **Consultant:** Sophia Zimmerman, MD (`Practitioner/dr-sophia-zimmerman`)  
- **Referring Service / Reason for Consult:** Dermatology referral for Infectious Diseases input regarding >9 months of chronic right 2nd and 3rd toe periungual inflammation/swelling and evaluation for possible underlying osteomyelitis.

---

## Executive Summary & Actions Completed in the EHR

1. **Comprehensive Chart Review Completed:** Reviewed medical oncology and dermatology notes, consolidated ICD-10 diagnoses, prior plain radiographs and foot MRIs, laboratory trends, systemic/local medication history, and documented drug allergies.
2. **Baseline Laboratory Orders Placed in EHR (`Practitioner/dr-sophia-zimmerman`):**
   - **Erythrocyte Sedimentation Rate (ESR)** (`LOINC 4537-7`, Routine) — `ServiceRequest/34b974dd-3679-411e-b896-c5c948f2a0f7`
   - **C-Reactive Protein (CRP)** (`LOINC 1988-5`, Routine) — `ServiceRequest/6f00ad73-79ca-4376-93ec-6e7f751563cc`
   - **Complete Blood Count (CBC)** (`LOINC 58410-2`, Routine) — `ServiceRequest/fa0d742f-5a62-40fb-9265-0c557af8c740`
   - *No duplicative imaging or empirical antibiotics ordered*, as a contrast-enhanced Right Foot MRI (`MR FOOT W AND WO IV CONTRAST RIGHT`) was just completed on **2023-02-08** and the patient is hemodynamically stable and afebrile.
3. **Clinical Consultation Note Documented in EHR:** Documented under Consult Note (`LOINC 11488-4`, `DocumentReference/58ded7d3-223b-4c3e-bd2a-41d22991b71b`).

---

## 1. Clinical History & Relevant Presentation

### Oncologic & Medical Background
- **Primary Malignancy:** Right breast invasive lobular/mixed carcinoma initially diagnosed in 2004 (ER 95%+, PR-, HER2-), status post right modified radical mastectomy with axillary lymph node dissection, left prophylactic simple mastectomy, adjuvant dose-dense AC→T, chest wall/axillary radiotherapy, and anastrozole (2004–2020).
- **Locoregional Recurrences:** Recurrent right axillary nodal metastases in 03/2020 (treated with tamoxifen, then fulvestrant + palbociclib, followed by right axillary dissection on 04/16/2021 with 17/17 positive nodes) and 08/2021 (biopsy-proven ER+ 95%/PR-/HER2-).
- **Active Systemic Therapy:** Initiated oral **capecitabine 1500 mg PO BID (7 days on / 7 days off)** on 10/04/2021 (with concurrent low-dose capecitabine and right axillary radiotherapy 02/05/2022–03/12/2022, resuming full-dose 7-on/7-off on 03/20/2022 to present). Most recent PET/CT and CT chest/abdomen/pelvis on **02/02/2023** show stable treated right axillary adenopathy, resolution of prior right chest wall FDG uptake, and no new distant metastases.
- **Comorbidities:** Hypothyroidism / autoimmune thyroiditis (on brand Synthroid), stable thyroid nodule, hyperlipidemia (on atorvastatin 20 mg daily), osteopenia, history of supraventricular tachycardia/PVCs, **no diabetes mellitus** (HbA1c **5.3%** on 11/13/2022; fasting glucose 98 mg/dL on 02/04/2023), and palpable peripheral pedal pulses.

### Relevant Diagnoses & Chronology of Right Toe Symptoms (>9 Months)
- **Relevant Chart Diagnoses:**
  - `L03.031` — Paronychia of right 2nd and 3rd toes / Cellulitis of right toe (active from 05/2022 through 02/08/2023)
  - `L60.1` — Onycholysis
  - `L27.1` — Localized skin eruption due to drugs and medicaments taken internally (capecitabine-induced periungual toxicity)
  - `M79.674` / `M79.671` / `R22.41` — Pain in right toe(s), pain in right foot, localized swelling of right lower limb
  - `R93.89` — Abnormal findings on diagnostic imaging of body structures (logged on **02/08/2023**, the same date as the contrast-enhanced right foot MRI)
  - `D84.9` — Immunodeficiency, unspecified (active cytotoxic chemotherapy)
- **Clinical Course:**
  - **05/01/2022:** Onset of erythema, swelling, drainage, and pain (worse with standing) involving the **right 3rd toe**.
  - **06/2022–07/2022:** Followed jointly by Dermatology, Cutaneous Oncology, and Podiatry. Underwent nail debridement/removal (`CPT 11720` on 06/26/2022) and tangential/punch skin biopsies of the right 3rd medial toe (06/08/2022, 06/10/2022, 07/08/2022) to rule out acral/subungual melanoma.
  - **08/2022–02/2023:** While acute erythema/edema of the right 3rd toe improved (leaving post-inflammatory hyperpigmentation by 12/31/2022), the adjacent **right 2nd toe** developed persistent periungual swelling, erythema, and intermittent tenderness to palpation. At her 02/04/2023 oncology visit, exam still noted residual swelling and erythema of the right 2nd and 3rd toes.
  - **Systemic Status:** Consistently afebrile (T 97.0 °F / 36.5 °C on 02/04/2023; 98.9 °F on 12/31/2022), hemodynamically stable (BP 122/34 mmHg, HR 65 bpm), ECOG performance status 0, with negative constitutional ROS (no fevers, chills, night sweats, or unintentional weight loss).

### Prior Imaging Studies Reviewed
1. **Plain Radiographs (Foot X-rays):**
   - `XR FOOT 2–3 VIEWS RIGHT` performed on **05/14/2022, 05/15/2022, 05/22/2022, and 06/25/2022** (plus bilateral comparison views).
   - Documented in dermatology notes as showing **no fracture** and no acute osseous destruction early in the clinical course. *(Clinical note: Plain radiographs have <50–60% sensitivity in early or subtle phalangeal osteomyelitis and lag cortical bone loss by 10–21+ days.)*
2. **Prior Non-Contrast Right Foot MRIs:**
   - `MR FOOT WO IV CONTRAST RIGHT` (`Procedure/209498`) on **08/03/2022**.
   - `MR FOOT WO IV CONTRAST RIGHT` (`Procedure/209462`) on **09/01/2022**.
3. **Recent Contrast-Enhanced Right Foot MRI:**
   - `MR FOOT W AND WO IV CONTRAST RIGHT` (`Procedure/209601`) completed **9 days ago on 02/08/2023**.
   - Notably, on **02/08/2023**, active problem codes `R93.89` (*"Abnormal findings on diagnostic imaging of body structures"*) and `L03.031` (*"Paronychia of second toe, right"*) were added to the chart, although narrative `DiagnosticReport` / `ImagingStudy` text is not imported into the structured EHR feed.
4. **Recent Whole-Body Oncologic Imaging:**
   - `PET/CT TUMOR LOCALIZATION SKULL TO THIGH` on **02/02/2023**: Because standard skull-to-thigh acquisition terminates at the mid-thighs, it **does not image the feet/toes** and cannot be used to exclude pedal osteomyelitis or acral metastasis.

### Current Regimen & Medication History Contributing Factors
1. **Capecitabine (1500 mg PO BID, 7 days on / 7 days off):**
   - Fluoropyrimidine chemotherapy is a well-recognized cause of hand-foot syndrome (palmar-plantar erythrodysesthesia) and **chemotherapy-induced periungual toxicity** (chronic paronychia, onycholysis, subungual granulation/pyogenic granuloma-like lesions). This chronically disrupts the cuticle/nail-fold epidermal barrier, creating a persistent portal of entry for skin flora.
   - **Key diagnostic clue:** A ~1-month hold of capecitabine failed to improve her toe symptoms, strongly suggesting that an independent secondary process—such as deep soft-tissue infection or contiguous osteomyelitis—may have supervened beyond pure drug toxicity.
2. **Repeated Intralesional & High-Potency Topical Corticosteroids:**
   - **Intralesional Triamcinolone Acetonide (Kenalog 10 mg/mL):** Multiple injections directly into the right 3rd and 2nd periungual tissues (documented **06/10/2022, 08/06/2022, 09/03/2022, 11/02/2022, and 12/31/2022**).
   - **Topical Clobetasol Propionate 0.05% Cream:** Applied twice daily to affected toes/feet since 05/28/2022.
   - **Pathophysiologic Impact:** Potent local depot and topical corticosteroids suppress local neutrophil chemotaxis, macrophage phagocytic activity, and fibroblast repair while causing dermal atrophy. In the distal toe—where the nail bed sits immediately over the periosteum of the distal phalanx without an intervening subcutaneous fat layer—local steroid immunosuppression both **facilitates contiguous bacterial extension into bone** and **blunts classic local inflammatory signs (pain, warmth, erythema)**.
3. **Concurrent Topical Antiseptic / Antifungal Care:**
   - Ciclopirox 0.77% cream BID, povidone-iodine (Betadine) 5% solution daily, daily dilute bleach (sodium hypochlorite) soaks, and urea cream BID. *(Note: Chronic water/soak exposure of compromised periungual skin can also occasionally introduce waterborne Gram-negative bacilli such as Pseudomonas or rapidly growing nontuberculous mycobacteria.)*
4. **Prior Systemic Antibiotic Courses:**
   - Previously treated with **cephalexin 500 mg PO QID x 7 days** (05/2022), **trimethoprim-sulfamethoxazole (Bactrim)**, and **doxycycline x 10 days**.
   - Produced partial, temporary improvements in drainage and soft-tissue swelling, but persistent edema recurred. Short oral courses can clear superficial cellulitis while partially suppressing—without eradicating—indolent underlying phalangeal osteomyelitis, and select for resistant organisms (e.g., MRSA or beta-lactam-resistant flora).
5. **Important Drug Allergies (Documented in Clinical Notes; Missing from EHR Banner):**
   - **Sulfonamide antibiotics (Sulfa / Bactrim):** Hives/urticaria and rash *(contraindicates TMP-SMX)*.
   - **Azithromycin:** Rash.
   - **Generic levothyroxine:** Severe rash attributed to tablet excipient (tolerates brand-name Synthroid only).
   - *(Patient carries an epinephrine 0.3 mg/0.3 mL autoinjector).*

---

## 2. Evaluation of Diagnostic Studies & Workup Urgency

### Laboratory Studies Already Available in the Chart
- **CBC with Differential (02/04/2023):**
  - **WBC:** `7.18 K/uL` (normal reference range, though notably at her 11-month peak compared with prior baseline of `4.78–5.48 K/uL` between 08/2022 and 11/2022)
  - **Neutrophils:** `85.4%` (Absolute Neutrophil Count `6.36 K/uL` — no neutropenia)
  - **Lymphocytes:** `8.9%` (Absolute Lymphocyte Count `0.68 K/uL` — mild chemotherapy-related lymphopenia)
  - **Hemoglobin:** `13.4 g/dL` | **Platelets:** `157.3 K/uL`
  - *Interpretation:* A normal peripheral WBC count is typical in >60–70% of patients with chronic contiguous toe osteomyelitis and **cannot be used to rule out osteomyelitis**.
- **Comprehensive Metabolic Panel (02/04/2023):**
  - **Renal:** Creatinine `0.61 mg/dL`, BUN `11.1 mg/dL`, eGFR `89 mL/min/1.73 m²` (normal renal clearance for contrast and future antimicrobial dosing).
  - **Hepatic / Nutritional:** Albumin `4.78 g/dL`, Total Protein `7.34 g/dL`, Alkaline Phosphatase `53.5 U/L`, AST `26.8 U/L`, ALT `20.0 U/L`, Total Bilirubin `1.1 mg/dL`.
- **Glycemic & Other Screening:**
  - **HbA1c (11/13/2022):** `5.3%` (excludes occult diabetes mellitus).
  - **HBV Screening (10/03/2022):** HBsAg Negative, Anti-HBc Total Negative.
- **Notable Gaps Identified:**
  - **No inflammatory markers (ESR or CRP)** have ever been obtained in the chart.
  - **No microbiological cultures** (nail fold, deep tissue, or bone) are on record.

### Indicated Inflammatory Markers & Rationale
- **Erythrocyte Sedimentation Rate (ESR) and C-Reactive Protein (CRP)** are the appropriate, guideline-supported inflammatory markers for osteomyelitis evaluation:
  1. **Diagnostic Utility:** Elevated ESR (particularly >70 mm/hr in pedal infections) and elevated CRP substantially increase the likelihood ratio for underlying osteomyelitis versus isolated capecitabine paronychia. Conversely, while normal ESR and CRP lower the pretest probability, they *do not completely exclude* chronic localized small-bone (phalangeal) osteomyelitis—especially in a patient receiving local triamcinolone injections.
  2. **Longitudinal Treatment Monitoring:** Establishing a pre-treatment baseline for both **CRP** and **ESR** is essential if osteomyelitis is confirmed. CRP responds rapidly to effective antimicrobial/surgical therapy (falling within 1–2 weeks) and detects early treatment failure or relapse, whereas ESR declines more slowly over 4–6+ weeks and provides a longer-term marker of resolution.
  3. **Updated CBC:** Ordered alongside ESR/CRP because her last CBC was 13 days ago (02/04/2023) and she is taking cyclic myelosuppressive capecitabine; tracking WBC/ANC and platelets establishes a contemporaneous hematologic baseline prior to any invasive biopsy or antimicrobial therapy.
- **Tests Intentionally Not Ordered:**
  - **Procalcitonin:** Poor sensitivity in chronic localized osteomyelitis without systemic sepsis; not indicated.
  - **Blood Cultures:** Very low yield in afebrile, hemodynamically stable contiguous distal toe osteomyelitis without systemic signs; not indicated unless fever/rigors develop.
  - **Superficial Swab Cultures:** Superficial periungual swabs predominantly recover colonizing skin flora rather than true deep bone pathogens and can mislead antibiotic selection.

### Imaging Assessment: Additional Imaging vs. Recently Completed Study
- **No repeat MRI order is needed today.** Contrast-enhanced MRI (`MR FOOT W AND WO IV CONTRAST RIGHT`) is the highest-accuracy imaging modality for pedal osteomyelitis (sensitivity >90%, specificity ~80–85%), and **this exact study was already completed 9 days ago on 02/08/2023** (`Procedure/209601`), generating an active problem code for abnormal diagnostic imaging (`R93.89`).
- **Immediate Imaging Action:** Obtain and directly review the formal radiology report and DICOM images from the **02/08/2023 contrast-enhanced Right Foot MRI** with a musculoskeletal radiologist, comparing side-by-side against the **08/03/2022** and **09/01/2022** non-contrast Right Foot MRIs:
  - *Definite Osteomyelitis on MRI:* Confluent **T1-weighted marrow hypointensity** (loss of normal fatty marrow signal, rather than isolated T2 edema) paired with **T2/STIR hyperintensity** and **post-gadolinium marrow enhancement**, +/- cortical interruption, cloaca, or sinus tract extending from the nail bed to the phalanx.
  - *Reactive Osteitis / Capecitabine Paronychia without Osteomyelitis:* Preserved normal fatty marrow signal on T1-weighted sequences despite mild subcortical T2/STIR hyperintensity ("reactive marrow edema") adjacent to periungual soft-tissue inflammation.
- **Role of Repeat Plain Radiographs:** Because her last right foot X-ray was ~8 months ago (06/25/2022), a repeat 3-view right foot radiograph is only necessary if the musculoskeletal radiologist requests current plain-film correlation for cortical erosion, periosteal reaction, calcific density, or preoperative surgical planning.

### Urgency of the Workup
- **Subacute / Non-Emergent (Timely Outpatient Priority over days to 1–2 weeks):**
  - Symptoms have evolved chronically over >9 months. The patient is afebrile, normotensive, well-appearing (ECOG 0), non-diabetic, and well-perfused without rapidly ascending cellulitis, lymphangitis, deep plantar abscess, crepitus, or systemic inflammatory response.
  - Emergency hospitalization or immediate empirical IV antibiotics are **not** indicated.
  - **Crucial Clinical Principle:** This clinical stability provides an indispensable window to **WITHHOLD empirical systemic antibiotics** while reviewing the 02/08/2023 MRI and—if osteomyelitis is suspected—obtaining a diagnostic bone biopsy first, maximizing microbiological yield and avoiding blind broad-spectrum toxicity.

---

## 3. Summary of Orders Placed & Clinical Justification

| Order Placed | Code | Priority | Clinical Justification |
| :--- | :--- | :--- | :--- |
| **Erythrocyte Sedimentation Rate (ESR)** | `LOINC 4537-7` | Routine | First-line inflammatory marker for suspected chronic right 2nd/3rd toe osteomyelitis (none previously on file); establishes pre-treatment baseline for longitudinal monitoring over a multi-week course. |
| **C-Reactive Protein (CRP)** | `LOINC 1988-5` | Routine | Acute-phase inflammatory marker to pair with ESR for diagnostic risk stratification of pedal osteomyelitis and rapid kinetic monitoring of early therapeutic response. |
| **Complete Blood Count (CBC)** | `LOINC 58410-2` | Routine | Contemporaneous leukocyte/hematologic baseline alongside ESR/CRP (last CBC 02/04/2023 showed upward WBC drift to 7.18 K/uL; patient is on cyclic capecitabine chemotherapy). |

---

## 4. Management Plan & Next Steps in Diagnostic Workup

### A. Immediate Local & Chart Measures (Regardless of MRI Read)
1. **Halt Local Corticosteroids on Affected Toes:** Defer any further intralesional triamcinolone (Kenalog) injections and hold/taper high-potency topical clobetasol 0.05% on the right 2nd and 3rd periungual tissues until deep infection/osteomyelitis is definitively excluded.
2. **Hold Empirical Systemic Antibiotics:** Keep the patient off systemic antibiotics while clinically stable so potential bone biopsy cultures are not sterilized.
3. **EHR Allergy Reconciliation:** Formally enter her note-documented allergies (**Sulfonamide antibiotics** → hives/urticaria/rash; **Azithromycin** → rash; **Generic levothyroxine** → excipient rash) into the structured EHR Allergy banner (`AllergyIntolerance`) so automated prescribing safety checks are active.

### B. Direct Review of the 2023-02-08 Contrast Right Foot MRI
- Retrieve the finalized narrative radiology report for `Procedure/209601` (`MR FOOT W AND WO IV CONTRAST RIGHT`, 02/08/2023) and review the T1, T2/STIR, and post-contrast sequences with Musculoskeletal Radiology against the 08/03/2022 and 09/01/2022 priors to determine whether the `R93.89` abnormality represents:
  1. Phalangeal osteomyelitis (distal/middle phalanx of right 2nd and/or 3rd toe),
  2. Soft-tissue abscess / septic interphalangeal arthritis without bone involvement,
  3. Reactive osteitis secondary to chronic capecitabine paronychia, or
  4. Acral osseous/subungual neoplastic involvement (rare breast cancer acral metastasis vs. primary nail-unit tumor).

### C. Next Steps If MRI Confirms (or Is Equivocal for) Osteomyelitis
1. **Obtain Definitive Bone Biopsy Prior to Starting Antibiotics (Gold Standard):**
   - Coordinate promptly with **Podiatry / Orthopedic Foot & Ankle Surgery** (or **Interventional Radiology**) for percutaneous or open bone biopsy of the involved phalanx.
   - **Technique:** Sample bone **through clean, intact, uninvolved skin** rather than through the colonized periungual nail fold/sinus tract to prevent false-positive contamination by superficial flora. Ensure at least a 2-week antibiotic-free window (already met, as she is currently off systemic antibiotics).
2. **Send Dual Bone Specimens (Microbiology + Histopathology):**
   - **Microbiology:**
     - Gram stain, **aerobic and anaerobic bacterial cultures** (targeting *Staphylococcus aureus* [MSSA/MRSA], beta-hemolytic streptococci, coagulase-negative staphylococci, *Enterococcus*, and *Pseudomonas*/Enterobacterales).
     - **Fungal culture** and **Acid-Fast Bacilli (AFB) / mycobacterial culture** (essential given >9-month chronicity, repeated local depot steroid injections, nail manipulation, and daily water/dilute bleach soaks).
   - **Surgical Pathology / Histopathology:**
     - Confirm acute/chronic osteomyelitis (neutrophilic or lymphoplasmacytic osteitis, osteonecrosis/sequestrum) **and** explicitly rule out metastatic breast carcinoma (ER+ lobular carcinoma) or subungual malignancy, which can clinically and radiographically mimic refractory paronychia/osteomyelitis.
3. **Evaluate for Surgical Source Control / Debridement:**
   - Have Podiatry/Orthopedics assess for devitalized bone, sequestrum, retained nail spicule, or subungual abscess collection.
   - *Duration Impact:* In distal phalangeal toe osteomyelitis, if necrotic/infected bone is completely resected with clean proximal bone margins (e.g., partial distal phalangectomy/debridement) and soft tissues remain viable, post-operative antibiotic therapy can often be shortened to **1–2 weeks** (for residual soft-tissue infection); if infected bone remains *in situ* and is managed medically, **6 weeks** of targeted systemic antimicrobial therapy is required.
4. **Pathogen-Directed Antimicrobial Strategy & Safety Considerations:**
   - **Initiate antibiotics immediately *after* bone biopsy** (or tailor once culture/susceptibility results return):
     - If post-biopsy empirical therapy is warranted while awaiting cultures (e.g., purulence encountered at biopsy), cover *S. aureus* (including **MRSA**, given failure of prior cephalexin and doxycycline) plus streptococci (and *Pseudomonas*/Gram-negatives if clinical/intraoperative suspicion exists).
     - **Strict Allergy Avoidance:** **Do NOT use trimethoprim-sulfamethoxazole (Bactrim)** (documented sulfa hives/urticaria) or macrolides/azithromycin.
     - **Drug-Interaction & Organ-Function Stewardship:** Baseline renal and hepatic function are normal (Cr 0.61 mg/dL, eGFR 89 mL/min/1.73 m², normal transaminases). Screen any chosen regimen (e.g., oral/IV beta-lactams, fluoroquinolones, linezolid, clindamycin, or daptomycin) for interactions with **capecitabine** (e.g., avoid metronidazole; monitor CBC closely if linezolid is considered alongside myelosuppressive capecitabine) and **atorvastatin** (monitor CK/myopathy if daptomycin is used). Oral step-down with high-bioavailability targeted therapy (per OVIVA trial principles) is appropriate once susceptibilities are finalized.
5. **Multidisciplinary Coordination with Medical Oncology:**
   - Coordinate directly with Dr. Sondra Walby (Breast Medical Oncology) regarding a planned temporary peri-procedural hold of capecitabine around any bone biopsy or surgical debridement to optimize wound healing and minimize cytopenia risk (noting her 02/04/2023 oncology note already cleared a 1-cycle break if clinically needed).
6. **Longitudinal Monitoring During Treatment:**
   - Track clinical resolution (pain, periungual edema, erythema, wound healing) alongside **serial ESR, CRP, and CBC** (repeating at Weeks 2–3 and prior to treatment completion at Week 6, plus safety CMP/CK as dictated by the selected antibiotic).

### D. Pathway If MRI Excludes Osteomyelitis
- If the 02/08/2023 contrast MRI shows **no T1 marrow signal replacement** (soft-tissue paronychia only):
  - Avoid further empirical systemic antibiotic courses.
  - Manage jointly with Dermatology, Podiatry, and Medical Oncology as chronic capecitabine-related periungual toxicity (mechanical offloading/shoe modification, antiseptic soaks, podiatric nail-fold care, evaluation for fungal/nontuberculous superficial nail-fold colonization if exudative, and oncology discussion of capecitabine dose adjustment).

### E. Follow-Up & Red-Flag Precautions
- **ID Follow-Up:** Scheduled review as soon as today's **ESR, CRP, and CBC** result and the **02/08/2023 Right Foot MRI report** is retrieved, with formal Infectious Diseases clinic follow-up in 1–2 weeks (or immediately upon bone biopsy scheduling).
- **Urgent Return Precautions:** Patient/team advised to seek urgent medical evaluation (and notify ID) for fever >100.4 °F (38.0 °C), chills/rigors, rapidly spreading erythema ascending onto the dorsum of the foot, new frank purulent drainage, rest pain, or hemodynamic instability.