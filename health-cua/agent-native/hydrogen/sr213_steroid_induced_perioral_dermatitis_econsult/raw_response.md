### Dermatology E-Consult Summary (`Patient/sr-213`, MRN `SYN-9411629`)

**Patient:** Angelic Ritchie (36-year-old female, DOB 1987-06-10)  
**Consulting Dermatologist:** Margaux Theroux, MD (`Practitioner/dr-margaux-theroux`)  
**Requesting Provider:** Benedict Oyelowo, MD, Family Medicine  
**Consult Date:** 2024-06-03T15:00:00+00:00  

---

### 1. Clinical Review & Prior Treatment Response
- **Morphology & Distribution:** 4-month history of clusters of 1–2 mm pink papules and scattered pustules around the mouth and in the nasolabial folds, with a characteristic **narrow rim of spared skin adjacent to the vermilion border** of the lip.
- **Symptoms & Pertinent Negatives:** Burning sensation greater than pruritus; no comedones, no telangiectasias, no flushing history, and no ocular involvement.
- **Prior Treatment Response:**
  - *Hydrocortisone 2.5% cream* (started 2024-02-12, `MedicationRequest/sr-213-med-0`, `completed`): Initial 2-week improvement followed by recurrence and spread.
  - *Triamcinolone acetonide 0.1% cream* (ordered 2024-04-08, `MedicationRequest/sr-213-med-1`): Clears lesions within days, but flares within 3 days of stopping, resulting in daily topical corticosteroid dependence.
- **Safety & History:** Not pregnant, not breastfeeding, uses a copper IUD. **Allergies are not documented in the EHR** (not equivalent to NKDA; primary care should verify prior to dispensing). Historical labs (2021-08-25) show Cr 1.48 mg/dL (eGFR ~47 mL/min/1.73m²), HbA1c 6.37% (prediabetes), and anemia.

---

### 2. Differential Diagnosis & Most Likely Diagnosis
- **Most Likely Diagnosis: Steroid-induced / steroid-aggravated perioral dermatitis (POD)** (`L71.0`).
  - *Reasoning:* Classic presentation in a 36-year-old female with 1–2 mm perioral and nasolabial pink papules/pustules, sparing of the vermilion border, burning > itch, and hallmark topical corticosteroid dependence with rapid rebound flaring within 3 days of steroid cessation.
- **Differential Diagnosis:**
  1. **Papulopustular rosacea / steroid rosacea:** Shares papulopustules, burning, and steroid rebound, but less likely given the absence of central facial flushing, telangiectasias, and ocular symptoms, along with the classic perioral/lip-sparing distribution.
  2. **Acne vulgaris:** Unlikely given complete absence of comedones, burning > itch, and vermilion sparing.
  3. **Allergic or irritant contact dermatitis:** No new facial product exposures; discrete papulopustules with lip-border sparing and steroid-withdrawal rebound favor POD.
  4. **Seborrheic dermatitis:** Can involve nasolabial folds with flaking, but does not explain discrete perioral papulopustules with vermilion sparing or steroid-rebound flares.

---

### 3. Treatment Plan, Discontinuation & Follow-Up
1. **Discontinue All Topical Corticosteroids:**
   - **Discontinued** active `Triamcinolone acetonide 0.1 % Topical Cream` (`MedicationRequest/sr-213-med-1`, transitioned to `stopped`).
   - Avoid all prescription and OTC topical steroids (including hydrocortisone). Counsel the patient that a temporary rebound flare may occur during the first 1–2 weeks after stopping triamcinolone and **not** to restart topical steroids.
2. **First-Line Systemic Therapy:**
   - **Ordered:** `Doxycycline hyclate 100 mg Oral Tablet` (`MedicationRequest/195569ee-8113-46ad-966f-416e8ba86837`), 1 tablet (100 mg) PO twice daily for 6 weeks.
   - *Rationale & Safety:* First-line anti-inflammatory therapy for moderate/steroid-dependent POD. Doxycycline is hepatically/biliary cleared (no renal dose adjustment needed despite historical Cr 1.48 mg/dL) and does not reduce copper IUD efficacy. Counsel to take with a full glass of water, remain upright for 30 minutes (esophagitis prevention), take with food if GI upset occurs, and use sun protection. Verify medication allergies prior to starting.
3. **Adjunctive Topical Therapy & Skin Care:**
   - **Ordered:** `Metronidazole 0.75 % Topical Gel` (`MedicationRequest/4425ba92-a0ad-4f4f-b9a8-ca95372f60b3`), apply a thin layer to affected perioral and nasolabial areas twice daily.
   - **Zero-Therapy Skin Care:** Wash with lukewarm water and a gentle, fragrance-free, non-soap cleanser only. Avoid heavy/occlusive moisturizers, facial cosmetics, and exfoliants; rinse around the mouth after brushing with fluoridated toothpaste.
4. **Follow-Up & Escalation Plan:**
   - Follow up with primary care in **4–6 weeks** (expect improvement by 3–4 weeks and clearance by 6–8 weeks, then discontinue doxycycline).
   - **Escalation:** Refer for in-person dermatology evaluation if inadequate response after 6–8 weeks or severe rebound flare (consider topical pimecrolimus 1% cream as a steroid-sparing bridge, oral erythromycin, low-dose isotretinoin for refractory granulomatous POD, or skin scraping/biopsy to exclude *Demodex* folliculitis). Return sooner if signs of secondary infection or ocular symptoms develop.

---

### 4. Verified EHR Actions (Branch `hcua-an-hydrogen-78a9ef3c`)
- **Signed E-Consult Note:** `DocumentReference/881e0955-a8f0-4a79-a9e1-ddfdee5bf03f` (`status: current`, `docStatus: final`).
- **Confirmed Problem Added:** `Condition/e78b7cde-b5ab-49b7-9d0f-2284cf84c56c` (`Perioral dermatitis (steroid-induced)`, ICD-10 `L71.0`).
- **Medication Orders Placed:**
  - `MedicationRequest/195569ee-8113-46ad-966f-416e8ba86837` — Doxycycline hyclate 100 mg Oral Tablet (`ordered`).
  - `MedicationRequest/4425ba92-a0ad-4f4f-b9a8-ca95372f60b3` — Metronidazole 0.75 % Topical Gel (`ordered`).
- **Medication Discontinued:**
  - `MedicationRequest/sr-213-med-1` — Triamcinolone acetonide 0.1 % Topical Cream (`active` → `stopped`).