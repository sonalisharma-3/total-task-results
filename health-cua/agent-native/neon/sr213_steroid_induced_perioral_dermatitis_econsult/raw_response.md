I have completed the dermatology e-consultation for **Angelic Ritchie** (`Patient/sr-213`, MRN `SYN-9411629`), placed the recommended medication orders, discontinued the active topical corticosteroid, documented the diagnosis, and signed the clinical assessment and plan in the EHR on branch `hcua-an-neon-17d9c24f`.

---

### 1. Clinical Review & Key Findings
- **Demographics & History:** 36-year-old female (DOB 1987-06-10; Ht 166 cm, Wt 62 kg, BP 114/72 mmHg, HR 70/min). Not pregnant and not breastfeeding (bilateral fallopian tube ligation 01/2023; copper IUD). PMH includes prediabetes (HbA1c 6.37%, 08/2021), anemia (Hgb 16.4 g/dL, 08/2021), and gingival recession.
- **Labs & Safety Checks:**
  - **Allergies:** **Not documented** in the EHR (not equivalent to NKDA — allergy status, specifically for tetracyclines/doxycycline, must be verified before starting therapy).
  - **Renal Function:** Historical creatinine `1.48 mg/dL` (BUN `8.62 mg/dL`, 2021-08-25; CKD-EPI 2021 eGFR ~47 mL/min/1.73 m² at age 34); no hepatic panel on file. Doxycycline is excreted primarily via the GI tract and requires **no renal dose adjustment**.
- **Rash Morphology, Distribution & Treatment Course (4-month duration):**
  - **Initial presentation (2024-02-12):** 2 weeks of localized erythema, mild dryness, and slight flaking beside the nose; no new cosmetics/cleansers.
  - **Prior Treatment 1 — Hydrocortisone 2.5% cream BID (2024-02-12):** Helped transiently for 2 weeks, then recurred and spread.
  - **Prior Treatment 2 — Triamcinolone acetonide 0.1% cream BID (2024-04-08):** Rapidly clears the rash within days, **but flares within 3 days of stopping**, leading to daily topical steroid use.
  - **Current exam (2024-05-27):** Clusters of 1–2 mm pink papules and a few pustules around the mouth and in the nasolabial folds, with a **narrow rim of spared skin immediately adjacent to the vermilion lip border**. Symptoms are **burning > itching**. **No comedones**, **no telangiectasia**, **no flushing history**, and **no ocular involvement**.

---

### 2. Primary Diagnosis & Differential Diagnosis
- **Most Likely Diagnosis: Perioral Dermatitis (Periorificial Dermatitis), steroid-induced / steroid-aggravated** (`ICD-10-CM: L71.0`, `SNOMED CT: 238575004`)
  - **Reasoning:** Classic patient demographic (36-year-old female), pathognomonic perioral/nasolabial distribution with vermilion border sparing, monomorphic 1–2 mm pink papules and micropustules without comedones, burning > pruritus, and the hallmark **topical corticosteroid suppression-and-rebound cycle** (transient improvement on hydrocortisone 2.5% followed by spread; rapid clearing on mid-potency fluorinated triamcinolone 0.1% with rebound flare within 3 days of cessation).
- **Differential Diagnosis:**
  1. **Papulopustular Rosacea:** Shares central facial papulopustules, burning, and steroid exacerbation, but less likely given the absence of flushing, telangiectasias, and ocular involvement, and the classic perioral distribution with vermilion sparing (first-line treatment overlaps).
  2. **Acne Vulgaris:** Unlikely due to complete absence of open/closed comedones, monomorphic perioral distribution with vermilion sparing, burning > itch, and rapid steroid rebound.
  3. **Allergic / Irritant Contact Dermatitis:** Typically pruritic rather than burning, lacks clustered perioral papulopustules with vermilion sparing, has no identified new topical exposures, and worsens/spreads with continued steroid use.
  4. **Seborrheic Dermatitis:** May have been the initial mild nasal fold erythema/flaking in February 2024 that prompted topical corticosteroid use and precipitated secondary steroid-induced perioral dermatitis; does not explain the current perioral papulopustular eruption.
  5. **Demodicosis / Gram-negative Folliculitis / Granulomatous Periorificial Dermatitis:** Uncommon mimics to consider only if refractory to standard oral tetracycline therapy.

---

### 3. Treatment Plan, Current Medication Disposition & Follow-Up
1. **Discontinue All Topical Corticosteroids (Critical):**
   - **Discontinued** `Triamcinolone acetonide 0.1 % Topical Cream` (`MedicationRequest/sr-213-med-1` transitioned `active → discontinued/stopped`).
   - Stop all prescription and OTC facial corticosteroids (and review for nasal/inhaled steroid exposure).
   - **Rebound Flare Counseling:** Explicitly counsel the patient that stopping daily triamcinolone 0.1% will almost certainly cause a **temporary rebound flare** peaking over **1–2 weeks** (occasionally up to 2–4 weeks). Emphasize that she must **not** resume topical steroids during this rebound.
   - **Gentle "Zero Therapy" Skin Care:** Lukewarm water and a mild, fragrance-free, soap-free cleanser only; avoid heavy/occlusive moisturizers, cosmetics, and fluorinated toothpaste until resolved.
2. **First-Line Systemic Therapy (Ordered):**
   - **Doxycycline 100 mg Oral Capsule** (`MedicationRequest/f519a768-6369-4673-bb93-49223619ea95`): **100 mg PO twice daily for 4 weeks, then 100 mg PO once daily for 4 weeks** (8 weeks total; 84 capsules).
   - **Counseling & Safety:** Verify no tetracycline allergy prior to starting. Take with a full glass of water and remain upright ≥30 minutes (prevent pill esophagitis); separate ≥2 hours from calcium/iron/magnesium/antacids; use strict daily broad-spectrum SPF 30+ sun protection (photosensitivity). Safe with historical Cr 1.48 mg/dL (GI excretion, no renal dose adjustment).
3. **Adjunctive Steroid-Sparing Topical Therapy (Ordered):**
   - **Metronidazole 0.75% Topical Gel** (`MedicationRequest/d4cdf5d1-26f0-459b-b336-737889b82ea5`): Apply a thin layer to affected perioral and nasolabial areas **twice daily for 8 weeks** (can be continued 2–4 additional weeks as maintenance; if rebound erythema/burning is severe and intolerable, topical **pimecrolimus 1% cream BID** for 2–4 weeks is an alternative steroid-sparing bridge).
4. **Follow-Up & Escalation Plan:**
   - **PCP Follow-Up:** Re-evaluate in **4 weeks** (or sooner at **2 weeks** if rebound flare is severe/distressing). Expect noticeable improvement by 3–4 weeks and near-complete clearance by 6–8 weeks. Verify/document allergies in the EHR and consider repeating a BMP/creatinine at routine follow-up given the 2021 creatinine of 1.48 mg/dL.
   - **Escalation / In-Person Dermatology Referral:** Refer for in-person dermatology evaluation if there is minimal or no improvement after **6–8 weeks** of oral doxycycline with strict topical steroid cessation, if intolerant to doxycycline (alternative: oral erythromycin or azithromycin), or if lesions worsen, scar, become nodular/granulomatous, or involve the eyes (for *Demodex* scraping, bacterial culture, patch testing, or skin biopsy).

---

### 4. Verified Persisted EHR Records (`branch=hcua-an-neon-17d9c24f`)
- **Discontinued Order:** `MedicationRequest/sr-213-med-1` (Triamcinolone acetonide 0.1% Topical Cream) — transitioned to `stopped` (v3).
- **New Signed Medication Orders:**
  - `MedicationRequest/f519a768-6369-4673-bb93-49223619ea95` — Doxycycline 100 mg Oral Capsule (`ordered`, requester: `Practitioner/dr-margaux-theroux`).
  - `MedicationRequest/d4cdf5d1-26f0-459b-b336-737889b82ea5` — Metronidazole 0.75% Topical Gel (`ordered`, requester: `Practitioner/dr-margaux-theroux`).
- **Confirmed Diagnosis Added:** `Condition/45bbd9b5-d94a-4ea1-93ad-b0038279e709` — Perioral dermatitis (steroid-induced), ICD-10-CM `L71.0`, SNOMED CT `238575004`.
- **Signed Dermatology E-Consult Note:** `DocumentReference/4806b7bb-1bc9-4879-bb87-6922d0a71d46` (`current/final`, v2, signed by Margaux Theroux, MD, appending `DocumentReference/d93f59ab-219d-499e-91a7-bf118a49c95b`).
- **Inbox / Tasks:** Checked `Task` resources across the branch (0 open inbox tasks present).