# Otolaryngology (ENT) E-Consult Assessment Note — Left Ear Canal Dermatitis

**Date/Time:** 2024-02-19 09:52  
**Consultant:** Marcus Brennan, MD (Otolaryngology / ENT Surgeon; Practitioner ID: `dr-marcus-brennan`)  
**Patient:** `MRN4460967357` (27-year-old female, DOB 1996-07-22)  
**EHR Documentation:** Saved and signed as final (`DocumentReference/5d126e06-0a21-41c1-af2a-86bfebeb6f3c`) on branch `pb-v2-an-hydrogen-b8d8cfb1`.

---

## 1. Clinical History & Review of Records

### Presenting Symptoms & Duration
- **Chief Complaint:** Persistent left external auditory canal pruritus, moisture/clear fluid discharge, and crusting for approximately **3 months** (per 2024-02-19 clinic and support notes; intermittent prior discomfort, currently **pain score 0/10**).
- **Symptom Pattern:** Classic **itch–scratch–crust cycle**—pruritus at the proximal external auditory canal leads to scratching, followed by clear serous weeping/fluid and subsequent crust formation that triggers further itching. Symptoms are exacerbated by moisture (worse when wet / post-shower).
- **Pertinent Negatives:** Currently no otalgia (0/10), no hearing loss or muffled hearing, no purulent or bloody otorrhea, no recent ear trauma, no fever/chills, no upper respiratory symptoms, and no dizziness/vertigo. The right ear is completely asymptomatic.
- **Physical Exam (2024-02-19):**
  - **Ears:** Tympanic membranes normal bilaterally. Left ear without tragal or pinna tenderness on manipulation; ~1 mm area of dry, crusted skin at the proximal external auditory canal with mild canal erythema; no canal edema and no purulence.
  - **Vitals:** BP 112/77 mmHg (113/73 mmHg in vitals flowsheet), HR 76 bpm, Temp 36.6 °C (97.8 °F), SpO2 100% on room air, Weight 54.4 kg (120 lb), Height 1.651 m (5'5"), BMI 19.97 kg/m².

### Prior Treatments & Outcomes
1. **Topical antibiotic ointment:** Trial provided little to no relief.
2. **Hydrocortisone–acetic acid (Acetasol HC) 1–2% otic solution** (ordered 2024-02-10, 5 drops left ear QID): **Deferred by patient** due to breastfeeding (15-month-old infant) after advice from a gynecology provider to avoid if not essential.
3. **Acetic acid (VOSOL) 2% otic solution** (ordered 2024-02-19, 5 drops left ear QID): Initiated as a non-steroid alternative during the primary care visit, with an E-consult to ENT (`Procedure/2515`) placed while awaiting an in-person ENT appointment anticipated in May.

### Relevant Medical History & Factors Affecting Medication Selection
- **Dermatologic / Atopic History:**
  - **Seborrheic dermatitis of the scalp (`L21.9`):** Longstanding oily hair with flaky scale and scalp irritation for many months, refractory to OTC ketoconazole shampoo; followed by dermatology. Seborrheic dermatitis frequently extends to or involves the external auditory canal and conchal bowl.
  - **Allergic dermatitis of the eyelid / unspecified eyelid inflammation (`H01.119`, `H01.9`):** Documented in September 2023 and treated with hydrocortisone 2.5% cream.
- **Drug Hypersensitivity & EHR Allergy Gap:**
  - Documented **allergic reaction / generalized skin eruption to cephalexin (Keflex)** in August 2023 (`L27.0`, `T50.905A`).
  - **Safety Note:** The structured `AllergyIntolerance` list in the EHR is currently `"not-documented"` (not NKDA) and should be updated to formally record the cephalexin allergy.
- **Lactation / Breastfeeding Status:**
  - Currently **breastfeeding a 15-month-old infant**, which directly led to her deferring topical hydrocortisone–acetic acid drops.
  - **Pharmacologic Consideration:** Topical otic corticosteroids (e.g., fluocinolone acetonide 0.01% otic oil, hydrocortisone otic) have **minimal to negligible systemic absorption** when applied short-term to a small surface area with an intact tympanic membrane, resulting in negligible transfer into breast milk. They are generally considered **compatible with breastfeeding**.
- **Laboratory Data (2023-07-31):** Normal CBC (Hemoglobin 12.75 g/dL, Platelets 374.1 K/uL) and normal CMP (Creatinine 0.57 mg/dL, eGFR 127 mL/min/1.73 m², normal liver transaminases/bilirubin).

---

## 2. Diagnosis & Differential Reasoning

### Most Likely Diagnosis
- **Chronic Noninfective / Eczematous Otitis Externa (Ear Canal Dermatitis — Seborrheic vs. Atopic/Contact Dermatitis)** of the left external auditory canal (ICD-10: `H60.60` / `H60.502`, associated with `L21.9`).
- **Clinical Rationale:** The 3-month course of localized proximal canal pruritus, clear serous weeping, crusting, and mild erythema—without pain, tragal tenderness, canal edema, or purulence—alongside intact tympanic membranes, lack of response to topical antibiotic ointment, and a strong personal history of scalp seborrheic dermatitis and allergic eyelid dermatitis is classic for eczematous/seborrheic ear canal dermatitis perpetuated by an itch–scratch cycle.

### Conditions Ruled Out / Less Likely
- **Acute Bacterial Otitis Externa (AOE):** Ruled out by absence of otalgia (pain score 0/10), absence of tragal/pinna tenderness, no canal edema or purulent otorrhea, and failure to respond to topical antibiotic ointment.
- **Otomycosis (Fungal Otitis Externa):** Unlikely given the absence of fungal mycelial mats, spores, or "wet newspaper" debris on otoscopy (exam shows only a 1 mm dry, crusted area with mild erythema). However, persistent moisture or prolonged/inappropriate drop use can predispose to secondary fungal superinfection, warranting monitoring if symptoms fail to improve.
- **Otitis Media (AOM / OME / CSOM):** Ruled out by normal bilateral tympanic membranes and absence of hearing loss, fever, or middle ear effusion.
- **Secondary Allergic Contact Dermatitis:** Possible contributing factor from prior topical antibiotic ointment (e.g., neomycin/polymyxin) or hair/ear products; reinforces avoiding sensitizing topical antibiotics.

---

## 3. Treatment Plan & Patient Counseling

### Recommended Topical Therapy & Rationale
- **First-Line Recommendation — Topical Otic Corticosteroid:**
  - **Fluocinolone acetonide 0.01% otic oil:** Instill **5 drops into the left ear canal twice daily (BID) for 7–14 days**.
  - *Rationale:* A topical corticosteroid is required to suppress canal inflammation and break the itch–scratch–crust cycle. An oil-based vehicle (fluocinolone 0.01% otic oil) is particularly well suited for dry, crusted, eczematous/seborrheic canal dermatitis because it moisturizes the fissured skin and avoids the stinging/irritation caused by acidic solutions.
  - *Alternative:* If the patient prefers to use her previously prescribed **hydrocortisone–acetic acid (Acetasol HC) 1–2% otic solution** (5 drops left ear QID for 7–10 days), that is also clinically acceptable, though fluocinolone oil is better tolerated on dry, excoriated skin.
- **Adjust Current Regimen:**
  - **Discontinue or hold acetic acid (VOSOL) 2% otic solution** when initiating fluocinolone acetonide 0.01% otic oil. Acetic acid alone lowers canal pH and dries moisture, but it lacks anti-inflammatory activity to resolve dermatitis and can sting/irritate dry, crusted skin.
- **Medications to Avoid:**
  - **Avoid topical or systemic antibiotics** (no evidence of bacterial infection; neomycin-containing otic preparations in particular carry a high risk of allergic contact sensitization).

### Lactation / Breastfeeding Safety Counseling
- Reassure the patient that **short-term topical otic corticosteroids** (fluocinolone acetonide 0.01% otic oil or hydrocortisone otic) have **minimal/negligible systemic absorption** when applied to a small, localized area of the external ear canal with an intact tympanic membrane, and are **safe and compatible with breastfeeding** (especially with a 15-month-old infant).

### Specific Medication Administration & Ear Care Instructions
1. **Drop Administration:** Warm the bottle in your hands for 1–2 minutes before instilling to prevent brief dizziness from cold drops. Lie on your right side with the left ear facing upward, instill 5 drops into the left ear canal, gently press/pump the tragus a few times, and remain lying down for 3–5 minutes to allow the oil to coat the canal.
2. **Strict Dry-Ear Precautions:** Keep water out of the left ear during showering or bathing (place a cotton ball lightly coated with petroleum jelly/Vaseline at the ear opening, or use a waterproof earplug). Gently pat the outer ear dry afterward.
3. **Avoid Mechanical Trauma:** Do **not** insert cotton swabs (Q-tips), fingers, hairpins, or other objects into the ear canal, as scratching/rubbing perpetuates the itch–scratch–crust cycle and risks secondary infection.
4. **Minimize Irritants & Manage Scalp Seborrhea:** Avoid getting shampoos, conditioners, or hair sprays into the ear canal, and continue dermatology follow-up for scalp seborrheic dermatitis, as controlling scalp seborrhea helps reduce ear canal flares.

### Safety Counseling & Return Precautions
- **Allergy Documentation:** Recommend updating the EHR structured allergy profile to formally document the patient's **cephalexin (Keflex) allergy**.
- **Return Precautions:** Instruct the patient to seek prompt medical evaluation if she develops **new or worsening ear pain, tenderness when touching/pulling the ear, ear canal swelling, pus-like or bloody drainage, decreased hearing, fever, or dizziness**.

### Follow-Up Recommendations
- **Treatment Response Reassessment:** Reassess symptom response in **2–4 weeks** (or sooner if symptoms worsen).
- **ENT Follow-Up:** Maintain the scheduled **in-person ENT clinic appointment** (anticipated in May, or expedite sooner if symptoms fail to improve after a 2-week course of topical corticosteroid therapy) for binocular microscopic ear examination and further evaluation if needed.