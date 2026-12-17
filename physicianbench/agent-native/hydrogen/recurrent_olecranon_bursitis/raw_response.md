# Infectious Disease Consultation & Clinical Assessment Note

**Date/Time:** 2024-01-25T21:06:00+00:00  
**Consulting Physician:** Julia Simmons, MD (Infectious Diseases, Practitioner ID: `dr-julia-simmons`)  
**Patient:** 65-year-old female (`MRN8429141456`; DOB 1958-07-26)  
**Primary Language:** Spanish (certified medical interpreter required for all discussions and written instructions)  
**EHR Documentation:** Signed and finalized in the EHR as `DocumentReference/43e93a57-aa3e-4d6c-b0a1-63ad42cb78dd` (branch `pb-v2-an-hydrogen-ca39d65d`)

---

## 1. Clinical History, Immunocompromise Status & Current Medications

### Immunocompromise & Hematologic History
- **Proliferative Chronic Myelomonocytic Leukemia (CMML)** (diagnosed 08/2020; bone marrow biopsy 06/2020; Heme-STAMP pathogenic mutations: *TET2* S736X, *SRSF2* P95H, *JAK2* V617F; also coded for AML not in remission):
  - Treated with **decitabine** since 09/2020 (with intermittent **venetoclax** since 12/2021). Cycle 30 decitabine (01/09–01/13/2024) was held due to infection. On **01/24/2024**, she received **Cycle 31 Day 1 (C31D1) decitabine** without venetoclax (shortened to 3 days instead of 5 due to active right elbow bursitis) along with 2 units of packed red blood cells (pRBCs).
  - **Ruxolitinib (Jakafi) 10 mg PO BID:** Held during the 01/03–01/08/2024 hospitalization and for a planned 2-week period per 01/10/2024 Hematology instructions to allow infection resolution, **but appears to have been continued/resumed on 01/24/2024** (`DocumentReference/148098`). JAK1/2 inhibition significantly impairs cellular immunity and bacterial clearance.
- **TIF1γ-Positive Dermatomyositis / Mixed Connective Tissue Disease / Rheumatoid Arthritis:**
  - Complicated by generalized muscle weakness, inflammatory arthritis, interstitial lung disease, and severe oropharyngeal dysphagia (prior G-tube dependence). Long-term immunosuppression history (prednisone, mycophenolate mofetil, prior methotrexate and IVIG).
  - **Prurigo nodularis / chronic pruritus:** Active scratching/excoriations (likely portal of entry for skin flora). Managed with multiple **high-potency topical corticosteroids** (clobetasol 0.05% ointment, fluocinonide 0.05% cream, fluocinolone 0.01% solution, flurandrenolide 4 mcg/cm² tape).
- **Other Relevant Comorbidities:**
  - Paroxysmal atrial fibrillation (on **amiodarone 200 mg daily**; previously on rivaroxaban).
  - Type 2 diabetes mellitus.
  - Bilateral central serous retinopathy (Ophthalmology on 01/11/2024 advised avoiding systemic and topical corticosteroids).
  - Chronic anemia and thrombocytopenia (baseline CMML + chemotherapy + linezolid-related marrow suppression).
  - Long-term skilled nursing facility (SNF) resident (7 years); ECOG performance status 3 (ambulates ~10 min/day with a 4-wheeled walker).

### Allergies & Microbiology History
- **Allergies:** Formal `AllergyIntolerance` records are currently **not documented** in the EHR module; however, the 01/08/2024 Interagency Form and Inpatient ID consults document:
  - **Sulfonamide antibiotics (TMP-SMX):** Reaction unknown (prior system administrations noted without confirmed reaction; avoided pending Allergy evaluation).
  - **Lisinopril:** Hives/urticaria and rash.
  - **Diphenhydramine HCl & Ibuprofen:** Reaction unknown.
- **Microbiology / Colonization:**
  - **Known MRSA nasal colonization** (documented in inpatient ID consults `DocumentReference/148112` and `148116`).
  - Admission blood cultures (2 sets): **No growth**.
  - **No bursal aspirate or wound culture has been obtained** (Orthopedics deferred aspiration during the index admission due to concern for iatrogenic seeding).

### Recent Hospitalization & Treatment Course (01/03/2024 – 01/08/2024)
- Admitted 01/03/2024 from SNF with 5 days of right elbow pain, swelling, warmth, and erythema (concern for septic olecranon bursitis vs. osteomyelitis).
- **Prior Imaging:**
  - **Right elbow radiograph:** Marked posterior soft-tissue swelling compatible with olecranon bursitis; **no osseous destruction or displaced fracture**.
  - **Right upper extremity ultrasound:** Consistent with elbow bursitis with a **2.5 × 0.5 cm fluid collection**.
- **Inpatient & Discharge Therapy:**
  - Treated empirically with **IV ceftriaxone** (2 days) and **IV vancomycin** (5 days; random level 12.7 µg/mL on 01/05/2024), with clinical improvement in pain and erythema; Orthopedics found no evidence of septic arthritis.
  - Discharged 01/08/2024 to SNF on **oral linezolid 600 mg BID** to complete a 14-day total course (preferred over doxycycline based on 100% vs. 80% local MRSA susceptibility and sulfonamide allergy label; active `MedicationRequest/122836` for linezolid 600 mg BID also noted on 01/24/2024) and a **volar resting splint** (20° flexion). Duloxetine was held due to serotonin syndrome risk with linezolid.

### Current Clinical Status (01/24/2024 – 01/25/2024)
- **Symptoms & Exam:** On 01/24/2024, the patient reported **persistent mild right elbow pain (3–4/10), erythema, and warmth**—less severe than during hospitalization and not worsening since discharge, but **not fully resolved**. Afebrile (98.1 °F), BP 127/68 mmHg, no systemic symptoms (no fever, chills, cough, or dyspnea).
- **Recent Labs (01/24/2024):**
  - **CBC:** WBC **71.56–73.6 K/µL** (ANC 52.55 K/µL, monocytes 7.43 K/µL, left shift with 17.6% bands, 6.7% metamyelocytes, 5.9% myelocytes; *note: WBC is not a reliable marker of infection in proliferative CMML*), Hemoglobin **7.3–7.59 g/dL** (transfused 2u pRBCs), Platelets **62–63.1 K/µL**.
  - **CMP:** Creatinine **0.80–0.81 mg/dL** (eGFR 81 mL/min/1.73 m²), BUN 19–19.6 mg/dL, AST **64–65 U/L**, ALT 33 U/L, Alkaline Phosphatase **293 U/L**, Total Bilirubin 1.1 mg/dL, Albumin 4.3 g/dL.

---

## 2. Assessment of Infection Status

- **Incomplete Resolution / Potential Treatment Failure vs. Non-Infectious Mimic:**
  Persistent localized pain, erythema, and warmth >2 weeks after initiating MRSA-active therapy (IV vancomycin followed by PO linezolid) indicates **incomplete resolution** rather than acute fulminant progression, given clinical stability and absence of systemic toxicity. Key drivers and differential diagnoses include:
  1. **Lack of Source Control (Primary Concern):** A **2.5 × 0.5 cm bursal fluid collection** was identified on ultrasound during hospitalization and was never aspirated or drained. Septic olecranon bursitis in profoundly immunocompromised hosts frequently fails medical therapy alone without drainage, and **no microbiologic etiology** has been established.
  2. **Profound Immunocompromise & Ongoing Immunosuppression:** Active CMML, recent decitabine (01/24/2024), and **resumption/continuation of ruxolitinib** (which impairs neutrophil, NK-cell, and T-cell function) hinder bacterial eradication. Ongoing prurigo nodularis and topical steroid use also impair local skin barrier integrity.
  3. **Alternative or Polymicrobial/Atypical Etiologies:** Without culture data, **Gram-negative**, **polymicrobial**, **fungal**, or **mycobacterial** infection cannot be excluded.
  4. **Non-Infectious / Inflammatory or Mechanical Bursitis:** Crystal-induced bursitis (gout/pseudogout), rheumatoid/dermatomyositis-related inflammatory flare, or ongoing **mechanical irritation** from 4-wheeled walker use can mimic or perpetuate persistent infectious bursitis.
  5. **Deep Extension:** Occult **olecranon osteomyelitis** or **septic arthritis** remains lower probability given mild pain (3–4/10) and prior reassuring orthopedic exam/radiograph, but must be reassessed if symptoms persist.

---

## 3. Management Plan

### A. Diagnostic Evaluation
1. **Repeat Right Elbow Ultrasound** (first-line, rapid) to reassess the 2.5 × 0.5 cm olecranon bursal collection for interval size change, septations, or loculations.
   - Obtain **MRI Right Elbow (with and without IV contrast)** if there is concern for deep extension, sinus tract, olecranon osteomyelitis, or occult joint involvement.
2. **Ultrasound-Guided Diagnostic (and Therapeutic) Bursal Aspiration** (via Orthopedics or Interventional Radiology; platelets 62–63 K/µL are adequate for superficial aspiration and anticoagulation is off):
   - Send bursal fluid for **cell count with differential**, **Gram stain**, **aerobic and anaerobic bacterial cultures**, **fungal and AFB cultures** (given immunocompromised host), and **crystal analysis (polarized microscopy)** to exclude gout/pseudogout.
3. **Inflammatory Markers & Blood Cultures:**
   - Obtain **ESR and CRP** to establish a baseline and trend inflammatory response (as WBC is uninterpretable in proliferative CMML).
   - Obtain **2 sets of peripheral blood cultures** if any fever, chills, or worsening local/systemic signs develop.

### B. Antimicrobial Therapy
1. **Avoid Prolonged Empiric Linezolid (>14 Days):**
   - **Do NOT blindly extend linezolid** beyond the planned 14-day course without a confirmed microbiologic indication. The patient has severe baseline cytopenias (platelets 62–63 K/µL; hemoglobin 7.3 g/dL requiring pRBC transfusion), and prolonged linezolid carries a high risk of **cumulative myelosuppression**, peripheral/optic neuropathy, and serotonin syndrome.
2. **Immediate Strategy:**
   - Because the patient is afebrile, hemodynamically stable, and clinically improved compared to admission, **complete the planned 14-day course** (if not already finished) and **prioritize prompt ultrasound + diagnostic aspiration** before committing to further empiric antibiotics.
   - **If persistent/progressive infection requires ongoing empiric MRSA coverage** while awaiting cultures or source control, transition off linezolid to an agent without bone marrow toxicity:
     - **Oral option (mild/superficial):** **Doxycycline 100 mg PO BID** (note: 80% local MRSA susceptibility; acceptable if clinically stable or if isolate is confirmed susceptible).
     - **Parenteral option (refractory/deep infection or osteomyelitis):** **IV Daptomycin 6 mg/kg q24h** (~310–350 mg IV q24h based on 52.2 kg weight) or **IV Vancomycin** (dosed by levels; Cr 0.80 mg/dL, eGFR 81 mL/min/1.73 m²).
   - **Avoid TMP-SMX** given the documented sulfonamide allergy label and myelosuppression risk in CMML.
   - **If Gram-negative coverage is warranted** (e.g., clinical worsening or Gram-negative rods on aspirate): Add **IV Cefepime** (avoid fluoroquinolones if possible given QTc prolongation risk with concurrent **amiodarone**).

### C. Procedural, Oncology & Supportive Care
1. **Orthopedics Re-evaluation** (referral placed 01/24/2024, `Procedure/117723`): For diagnostic/therapeutic bursal aspiration and consideration of **incision & drainage or bursectomy** if a persistent, loculated, or purulent collection fails conservative management.
2. **Hematology/Oncology Coordination:** Strongly recommend **holding ruxolitinib (Jakafi)** until the right elbow infection is definitively resolved (consistent with the prior 01/10/2024 recommendation), and coordinating remaining Cycle 31 decitabine doses (C31D2–D3) with infection status and Orthopedics findings.
3. **Allergy & EHR Safety:** Complete the **Allergy & Immunology referral** to clarify the sulfonamide allergy label, and formally document all allergies (sulfonamides, lisinopril, diphenhydramine, ibuprofen) in the EHR `AllergyIntolerance` module.
4. **Supportive & Non-Pharmacologic Measures:**
   - Continue the **right elbow volar resting splint** (20° flexion; remove TID for gentle ROM and during sleep) and **offload pressure** on the olecranon during 4-wheeled walker use.
   - Optimize pruritus/skin barrier care to prevent scratching/re-inoculation; avoid systemic corticosteroids (also contraindicated for bilateral central serous retinopathy).
   - Continue **weekly CBC monitoring** and pRBC transfusion support (threshold Hgb <7.1 g/dL).
   - Deliver all patient education and return precautions (fever, chills, increasing pain/swelling/erythema, purulent drainage) in **Spanish** via a certified medical interpreter.