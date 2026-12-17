### Tick-Borne Infection Assessment & Treatment Summary
**Patient:** Hilton Rath (`Patient/sr-259`, MRN `SYN-2583280`, 29-year-old male, DOB 1995-01-21)  
**Date of Service:** 2024-06-03  
**Physician:** Colm Aberline, MD (`Practitioner/dr-colm-aberline`), Family Medicine

---

### 1. Clinical Data Review
- **Exposure History:** Hiked wooded trails in western Connecticut (Lyme-endemic area) on 2024-05-23. Removed a small engorged tick from the right posterior thigh on 2024-05-25 (~48 hours attachment).
- **Skin Lesion:** Enlarging erythematous patch at the bite site since 2024-05-31. Today's exam (Jonah Whitcombe, PA-C): single oval erythematous patch on the right posterior thigh measuring **9 × 7 cm** with **partial central clearing**, warm, non-tender, mildly pruritic, no vesicles, and no secondary lesions.
- **Associated Symptoms & Exam:** 2 days of mild fatigue, headache, and myalgias. Vitals: T 37.5°C, HR 84 bpm, BP 112/68 mmHg, weight 79 kg. Normal funduscopic exam (no papilledema); regular cardiac rhythm without murmurs. Denies neck stiffness, facial weakness, palpitations, chest pain, dizziness, or joint swelling.
- **Allergies:** No structured `AllergyIntolerance` record is present in the EHR; Dermatology note (2024-05-13, Dr. Ingrid Castellanos) documents **No Known Drug Allergies (NKDA)** and prior uncomplicated tolerance of **amoxicillin** (for strep throat in 2019).
- **Active Medications:** **Isotretinoin 40 mg PO twice daily** with food (started 2024-02-12; month 4 of a 6-month course for severe nodulocystic acne; previously failed minocycline, stopped 2024-02-09).
- **Recent Labs (2024-05-13, pre-exposure):** Hemoglobin 15.2 g/dL, Platelets 256 × 10³/µL, ALT 31 U/L (all normal); Triglycerides 188 mg/dL (mildly elevated, expected on isotretinoin).

---

### 2. Diagnosis & Clinical Reasoning
- **Primary Diagnosis:** **Early localized Lyme disease (Erythema Migrans)** (ICD-10: `A69.20`).
- **Clinical Diagnosis (No Serologic Testing Indicated):** Per IDSA/AAN/ACR 2020 guidelines, a classic expanding erythema migrans lesion (>5 cm with partial central clearing) following an *Ixodes* tick bite in an endemic area is a **clinical diagnosis** requiring immediate empiric antibiotic therapy. Two-tier Lyme serology is **not recommended** in early localized EM due to low sensitivity during the first 2–6 weeks (high false-negative rate) and must not delay treatment.
- **Disseminated Infection:** No clinical features of early disseminated or late Lyme disease (single EM lesion only; no meningitis/neck stiffness, cranial neuropathy/facial palsy, papilledema, carditis/palpitations/syncope, or arthritis/joint swelling).
- **Coinfection (*Anaplasma phagocytophilum*, *Babesia microti*):** Mild fatigue, headache, myalgias, and T 37.5°C are consistent with early localized Lyme disease; no high fever, rigors, sweats, jaundice, or dark urine. Routine coinfection testing is not required today, **but** because amoxicillin does not cover *Anaplasma* (or *Babesia*), persistent/worsening fever >48 hours after starting amoxicillin warrants urgent CBC with differential, CMP/LFTs, and *Anaplasma*/*Babesia* PCR and peripheral smear.

---

### 3. Treatment Plan & Rationale
- **Antibiotic Order:** **Amoxicillin 500 mg PO three times daily (every 8 hours) for 14 days** (42 capsules, 0 refills).
- **Why Doxycycline Is Contraindicated:** Systemic tetracyclines (doxycycline, minocycline) are **contraindicated** with concurrent oral **isotretinoin** due to the serious risk of **idiopathic intracranial hypertension (IIH / pseudotumor cerebri)**, which can cause severe headache, papilledema, and vision loss.
- **Why Amoxicillin Is Preferred:** Guideline-recommended first-line oral regimen for erythema migrans with efficacy equivalent to doxycycline, no interaction with isotretinoin, and documented prior tolerance (amoxicillin in 2019; NKDA). Standard duration for amoxicillin is **14 days**.
- **Isotretinoin Management:** **Continue isotretinoin 40 mg PO BID without interruption**; no need to stop or hold his acne regimen while on amoxicillin. Maintain scheduled Dermatology follow-up and monthly monitoring labs (~2024-06-10).
- **Return Precautions & Follow-Up:**
  - Complete the full 14-day course; counseled regarding potential self-limited Jarisch-Herxheimer reaction during the first 24–48 hours.
  - Seek prompt/urgent evaluation for **neurologic symptoms** (severe/worsening headache, visual changes/diplopia/blurry vision, neck stiffness, photophobia, facial droop/weakness), **cardiac symptoms** (palpitations, chest pain, dyspnea, lightheadedness, syncope), **coinfection/non-response** (high fever >38.5°C, rigors, sweats, jaundice, dark urine, or failure of constitutional symptoms/fever to improve within 48 hours of starting amoxicillin), **allergic reaction**, or new multiple skin lesions / joint swelling.
  - Primary care follow-up in 2 weeks (or sooner if not improving within 48–72 hours).

---

### 4. Persisted EHR Records (Verified on Branch `hcua-an-neon-6e11729a`)
- **Medication Order:** `MedicationRequest/38cb005b-b0ba-44a8-a898-aee1a6b4245b` (version 2) — Amoxicillin 500 mg Oral Capsule, 500 mg PO TID × 14 days (42 capsules), lifecycle `pending-verification` (signed physician order routed for pharmacy verification).
- **Signed Clinical Note:** `DocumentReference/42ce5484-2484-4af5-9d26-9cfb0aa1ee7b` (version 2) — `status: current`, `docStatus: final` (signed by Colm Aberline, MD).
- **Problem List Update:** `Condition/6171aaba-2d44-4054-9521-9c2e957f6cb4` (version 1) — Early localized Lyme disease (erythema migrans), ICD-10 `A69.20`, `active` / `confirmed`.
- **Inbox/Tasks:** Verified 0 open `Task` records on this branch.