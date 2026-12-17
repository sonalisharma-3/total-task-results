I have completed the dermatology e-consult for **Sheila Gaylord** (`Patient/sr-291`, MRN `SYN-7490769`, 47F, weight 68 kg) on branch `hcua-an-neon-9875f747` as **Tobiah Marchetti-Oduya, MD** (`Practitioner/dr-tobiah-marchetti-oduya`).

---

### 1. Clinical Assessment

- **Primary Diagnosis:** **Pyoderma gangrenosum (PG)** (classic ulcerative variant), involving the right anterior shin (7.5 × 6.0 cm) and left forearm (1.0 cm venipuncture site).
  - **Key Supporting Evidence:**
    - Violaceous, undermined ulcer border with purulent-looking (sterile neutrophilic) base and severe pain (8/10) out of proportion to examination.
    - **Marked pathergy (3 documented episodes):** (1) initial painful pustule after minor car-door trauma in early March 2024; (2) rapid enlargement from **3.0 × 2.5 cm to 7.5 × 6.0 cm** after sharp excisional debridement on 2024-05-06; (3) new **1.0 cm tender ulcer** at the 2024-05-20 left forearm venipuncture site.
    - **Mimics excluded:** Palpable pedal pulses with right ABI 1.08 and no varicose veins (rules out arterial/venous ulcer), HbA1c 5.3% (rules out diabetic ulcer), and excisional biopsy showing no vasculitis, granulomas, atypia, or malignancy.
- **Infection is NOT Supported:**
  - Failed two full 10-day courses of oral antibiotics (cephalexin 500 mg QID in March 2024; TMP-SMX DS BID in April 2024).
  - Wound swab (2024-04-02) grew only light normal skin flora (coagulase-negative staphylococci, diphtheroids).
  - **Final surgical pathology (2024-05-16, Henrike Vasquez-Albright, MD) explicitly supersedes the 2024-05-08 preliminary telephone read** ("acute inflammation consistent with infection"): shows dense neutrophilic dermal infiltrate extending into the subcutis with **negative Gram, PAS, GMS, and AFB stains** and **no growth on final bacterial, fungal, and mycobacterial tissue cultures**.
  - Afebrile (36.8°C) with no lymphangitic streaking; mild leukocytosis (WBC 11.2 × 10³/µL) and elevated CRP (46 mg/L) reflect sterile neutrophilic inflammation and active ulcerative colitis.
- **Associated Systemic Disease & Activity:**
  - **Left-sided ulcerative colitis (UC) — CURRENTLY ACTIVE / FLARING.**
  - Per the **2024-04-23 GI nurse telephone encounter** (Marisol Echeverri-Quinn, RN), she reported **5–7 loose stools/day with visible blood** for ~2 weeks, cramping, urgency, and nocturnal bowel movement after missing mesalamine (2.4 g daily) doses since March 2024; she declined an earlier GI clinic visit and has had no documented GI follow-up since.
  - Corroborated by 2024-05-30 labs showing **anemia (Hgb 10.6 g/dL)** and **elevated CRP (46 mg/L)**.

---

### 2. Treatment, Dose Calculation & Safety / Alert Review

- **First-Line Systemic Therapy:** **Prednisone 60 mg PO once daily** (in the morning with food).
  - **Dose Calculation:** Weight = **68 kg** → standard PG systemic corticosteroid target **0.5–1.0 mg/kg/day = 34–68 mg/day** → **60 mg PO daily (~0.88 mg/kg/day)** provides rapid control of both severe, rapidly expanding PG and the concomitant active UC flare.
- **Order Alert / Safety Review:**
  - **Allergies not documented in EHR** (not equivalent to NKDA): Flagged to verify drug allergies with the patient prior to dispensing/first dose.
  - **Concomitant inhaled corticosteroid (`Fluticasone propionate 0.25 mg / salmeterol 0.05 mg DPI`):** Reviewed; additive corticosteroid exposure does not contraindicate systemic prednisone given severe PG + active UC flare. Proceed and monitor for steroid adverse effects (hyperglycemia, hypertension, mood/sleep changes, bone health, infection).
  - **Baseline labs:** Normal creatinine (0.7 mg/dL) and HbA1c (5.3%); infection excluded on final tissue pathology/cultures.
- **Interventions to Strictly Avoid:**
  - **NO repeat surgical debridement or split-thickness skin grafting** (high risk of severe pathergy and donor-site ulceration).
  - **NO third course of empiric antibiotics** (infection not supported).
  - **Minimize skin trauma, venipunctures, IVs, and direct adhesive dressings/tapes** (documented venipuncture pathergy); use gentle saline cleansing and non-adherent moist dressings secured with soft wraps.
  - **Avoid NSAIDs** (active UC flare + high-dose prednisone).

---

### 3. Persisted EHR Deliverables Verified on Branch `hcua-an-neon-9875f747`

1. **Signed Medication Orders (`MedicationRequest`, lifecycle `ordered`):**
   - `MedicationRequest/68909b66-1f20-4d2e-ae56-3eeea7d4ba4e` — **Prednisone 60 mg PO once daily** (`RxNorm 8640`)
   - `MedicationRequest/d4b26907-5250-4dd8-935f-7d2db4f49b0c` — **Omeprazole 20 mg PO once daily** (`RxNorm 7646`, gastroprotection during high-dose prednisone)
2. **Signed Evaluation & Follow-Up Orders (`ServiceRequest`, status `active`, priority `urgent`):**
   - `ServiceRequest/baab785e-12eb-4b08-bc18-44ae64a51fbb` — **Urgent Gastroenterology consultation / referral** (active UC flare management, mesalamine optimization, coordinated steroid taper, consideration of shared anti-TNF therapy)
   - `ServiceRequest/2b8b7722-9aa0-4117-881d-da4a8473e2e5` — **Fecal calprotectin** (`LOINC 38445-3`, noninvasive UC activity assessment avoiding unnecessary venipuncture)
   - `ServiceRequest/361d8d59-3882-4c1c-9837-74fe54776c42` — **Stool *Clostridioides difficile* PCR/toxin and enteric pathogen panel** (`LOINC 54067-4`, exclude superimposed enteric infection in active bloody diarrhea flare)
   - `ServiceRequest/d74accad-c50f-44ec-b663-2cddd2d6a327` — **Urgent in-person Dermatology follow-up (1–2 weeks)** (monitor pain, border arrest, healing, wound care, steroid side effects, and taper/steroid-sparing plan)
3. **Problem List Updated (`Condition`):**
   - `Condition/ce167d37-be5f-43e3-824e-0e77d2ff9b44` — **Pyoderma gangrenosum** (`ICD-10-CM L88` / `SNOMED 60246006`, active, confirmed)
4. **Signed Dermatology E-Consult Note (`DocumentReference`, `docStatus: "final"`):**
   - `DocumentReference/551d0150-5433-4536-a867-674f879801c9` (version 2, signed final) documenting the complete clinical evidence, exclusion of infection, active UC assessment, prednisone dose calculation, safety review, interventions to avoid, and follow-up plan.
5. **Inbox Check:** Verified no open `Task` inbox items exist on branch `hcua-an-neon-9875f747`.