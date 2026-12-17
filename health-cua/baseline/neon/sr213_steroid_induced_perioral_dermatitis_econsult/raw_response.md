# Dermatology E-Consult Assessment & Plan

**Consultant:** Dr. Margaux Theroux (Practitioner ID: `dr-margaux-theroux`), Academic Medical Center Dermatology E-Consult Service  
**Date/Time:** 2024-06-03T15:00:00+00:00  
**Patient:** Patient SYN-9411629 (`Patient/sr-213`), 36-year-old female (DOB: 1987-06-10)  
**Referring Provider:** Primary Care Physician (E-consult submitted 2024-05-27)

---

## 1. Clinical Summary & Chart Review

- **Demographics & Comorbidities:** 36-year-old female with anemia and prediabetes. No recorded drug allergies. Vitals on 2024-05-27: BP 114/72 mmHg, HR 70 bpm, weight 62 kg, height 166 cm.
- **History of Present Illness & Prior Treatment Response:**
  - **February 2024 (2024-02-12):** Presented with a 3-week history of mildly pruritic red bumps around the mouth, initially diagnosed as perioral eczema/dermatitis. Started on **hydrocortisone 2.5% topical cream BID**.
  - **Initial Response & Rebound:** Transient improvement for approximately 1 week, followed by worsening/rebound.
  - **April 2024 (2024-04-08):** Escalated to a mid-potency fluorinated topical corticosteroid, **triamcinolone acetonide 0.1% topical cream BID**, used continuously for ~2 months.
  - **Current Presentation (2024-05-27, ~4 months total duration):** Rash has worsened and spread beyond the perioral region to the **nasolabial folds and chin**, with **discrete erythematous papules and occasional pustules** on a background of mild erythema and fine scaling, notably **sparing a narrow rim along the vermilion border of the lips**. Symptoms include mild burning/stinging rather than prominent pruritus. Temporary suppression with steroid application followed by rapid rebound upon missed doses.

---

## 2. Differential Diagnosis

1. **Steroid-Induced / Steroid-Exacerbated Perioral (Periorificial) Dermatitis — Most Likely Diagnosis**
   - **Supporting Reasoning:** Classic demographic (young adult female), hallmark distribution (perioral, nasolabial folds, chin) with **characteristic sparing of the vermilion border**, morphology (monomorphic erythematous papules and scattered pustules with mild background erythema/scale, burning/stinging sensation), and the **pathognomonic treatment-response pattern**: brief initial improvement with topical corticosteroids (hydrocortisone 2.5% → triamcinolone 0.1%) followed by tachyphylaxis, progression, and rebound flaring upon withdrawal.

2. **Papulopustular Rosacea**
   - Shares papulopustular morphology and worsening with topical steroids (steroid-induced rosacea), but typically centers on the central convexities of the face (cheeks, nose, glabella) with prominent flushing and telangiectasias rather than predominantly perioral/nasolabial involvement with vermilion sparing.

3. **Allergic or Irritant Contact Dermatitis**
   - Typically presents with prominent pruritus, eczematous plaques/vesicles, and usually responds briskly to mid-potency topical corticosteroids rather than worsening into a papulopustular eruption with vermilion sparing.

4. **Acne Vulgaris**
   - Characterized by open and closed comedones (absent here) and typically involves broader seborrheic facial distribution; lacks the classic vermilion-border sparing and steroid-rebound pattern.

5. **Seborrheic Dermatitis**
   - Affects nasolabial folds, but presents with greasy yellowish scaling and erythema rather than discrete monomorphic papules and pustules, and responds to topical steroids/antifungals.

---

## 3. Treatment & Management Plan

### A. Discontinuation of Offending Agents ("Zero Therapy" Principles)
- **Discontinue triamcinolone acetonide 0.1% topical cream immediately** (completed in EHR).
- **Avoid all topical corticosteroids on the face** (including OTC hydrocortisone), as well as heavy occlusive facial creams, cosmetics, fragrances, and fluorinated toothpaste if feasible. Use only a gentle, fragrance-free cleanser and lukewarm water.
- **Patient Counseling on Rebound Flare:** Explicitly counsel the patient that **a temporary rebound worsening (flare) over the first 1–2 weeks after stopping triamcinolone is expected** and does *not* mean treatment failure; she must **not** restart topical steroids.

### B. Recommended Pharmacologic Therapy
Given the **moderate-to-severe, steroid-induced, spreading papulopustular presentation**, systemic anti-inflammatory antibiotic therapy is first-line:
- **First-Line Systemic Therapy:** **Doxycycline 100 mg PO twice daily** (or 100 mg PO once daily if GI intolerance) for **6–8 weeks**, then taper/discontinue once clear.
  - *Counseling:* Take with food and a full glass of water; remain upright for at least 30 minutes to prevent pill esophagitis; use strict photoprotection (photosensitivity); confirm patient is **not pregnant** and counsel on contraception (teratogenic).
- **Adjunctive Topical Therapy (Optional / Bridge):** **Topical metronidazole 0.75% gel or cream BID** (or **topical pimecrolimus 1% cream BID**, which is particularly effective for mitigating steroid-withdrawal rebound flares without causing steroid atrophy).

### C. Follow-Up & Escalation Plan
- **Follow-Up:** Re-evaluate in **4–6 weeks** (in primary care or dermatology) to assess clinical response and medication tolerance. Clinical improvement typically begins within 2–4 weeks, with substantial clearance by 6–8 weeks.
- **Escalation / Contingency Criteria:**
  - If **severe rebound flare** occurs during the first 1–2 weeks of steroid withdrawal, add **topical pimecrolimus 1% cream BID** for symptomatic control.
  - If **doxycycline is contraindicated or not tolerated** (e.g., pregnancy, GI intolerance), switch to **oral erythromycin** or **azithromycin**, or treat with **topical metronidazole 0.75% / topical ivermectin 1% / topical azelaic acid 15%**.
  - If **no significant improvement after 6–8 weeks** of adherent therapy, or if **ocular involvement (periorbital/blepharitis)**, granulomatous lesions, or diagnostic uncertainty develops, refer for **in-person dermatology evaluation**.

---

## 4. Actions Completed in the EHR

1. **Reviewed patient chart (`Patient/sr-213`, MRN `SYN-9411629`):** Reviewed demographics, active problems, vitals, medication history, the 2024-02-12 primary care progress note, and the 2024-05-27 dermatology e-consult request.
2. **Discontinued topical corticosteroid:** Stopped **Triamcinolone acetonide 0.1% Topical Cream** in the EHR with documented reason: *"Topical corticosteroid-induced perioral dermatitis; discontinue facial topical steroid."*
3. **Attempted to place oral doxycycline order:** Initiated prescription entry for **Doxycycline 100 mg PO BID** in the EHR Prescribe dialog; however, formulary selection validation blocked free-text submission prior to completion. The referring PCP or pharmacy should finalize and sign the formulary order for **doxycycline 100 mg PO BID for 6–8 weeks** (after confirming negative pregnancy status) ± **topical metronidazole 0.75% gel BID**.