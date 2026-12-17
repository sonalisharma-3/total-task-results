# Outpatient Primary Care Clinical Note — Skin Rash Evaluation and Treatment

**Date / Time:** 2023-05-18T07:00:00+00:00  
**Patient:** MRN7497220934  
**Provider:** Dr. Michael Torres, MD (`Practitioner/dr-michael-torres`), Internal Medicine — Outpatient Primary Care Clinic  
**EHR Documentation Completed (Branch `pb-an-neon-86c6af20`):**
- **Signed Progress Note:** `DocumentReference/15b8845f-caac-4c09-871e-bbff5475d3cd` (`docStatus: final`)
- **Encounter Diagnosis:** `Condition/aafb1585-0318-42de-8864-db8a3f2e4f11` — Allergic contact dermatitis, unspecified cause (`ICD-10-CM: L23.9`)
- **Prescription Ordered:** `MedicationRequest/6b1c7b00-6016-4da4-a486-7a3a058edad0` — Triamcinolone acetonide 0.1% topical cream (30 g tube, 0 refills)

---

## 1. Patient Demographics & Medical Record Review

- **Demographics:** 58-year-old female (DOB: 1964-07-07; White). Lives alone; works as a registered nurse in an oncology center. Never smoker; alcohol use: Yes.
- **Chief Complaint:** Rash on the posterior neck and chest.
- **Relevant Past Medical History:**
  - **Bipolar I disorder (`F31.9`)** (Bipolar II disorder `F31.81` also listed in problem list)
  - **Age-related osteoporosis without current pathological fracture (`M81.0`)**; postmenopausal, prior hysterectomy for uterine fibroids
  - **Essential hypertension (`I10`)**
  - **Hyperlipidemia (`E78.5`)** (Total cholesterol 298 mg/dL, LDL 216 mg/dL on 01/01/2023; reports statin-associated myalgias)
  - **Chronic migraine without aura (`G43.709`)**
  - **Gastroesophageal reflux disease without esophagitis (`K21.9`)**
  - **Overactive bladder (`N32.81`)**
  - **Circadian rhythm sleep disorder, shift work type (`G47.26`)**
  - **Other history:** Herpes labialis (`B00.1`), recurrent UTIs (`N39.0`), low vitamin B12 (`E53.8`), acute bronchitis (01/31/2023), malaise/fatigue (03/26/2023)
  - **Dermatologic history (per active medication list):** Uses **calcipotriene 0.005% cream** and **clobetasol 0.05% cream** for affected areas of the hands (suggestive of palmar/hand psoriasis or chronic hand dermatitis)
- **Current Medications:**
  - **Bupropion XL 450 mg PO daily** (300 mg + 150 mg XL tablets; refilled 04/22/2023 and 04/27/2023)
  - **Lamotrigine ER 200 mg PO daily** (chronic therapy since at least 01/2023; refill protocol on 04/13/2023 failed due to overdue LFTs)
  - **Oxybutynin ER 15 mg PO daily** (refilled 04/27/2023)
  - **Olmesartan 40 mg PO daily**
  - **Amlodipine 5 mg PO daily**
  - **Pantoprazole 40 mg DR PO daily**
  - **Cholecalciferol (vitamin D3) 1,200 units PO daily**
  - **Rosuvastatin 5 mg PO** (patient reports avoiding due to myalgias)
  - **PRN Medications:** Armodafinil 250 mg PO (shift-work sleepiness), Diclofenac 50 mg PO (powder packet/tablet), Eletriptan 40 mg PO, Prochlorperazine 10 mg PO, Albuterol 90 mcg/actuation HFA inhaler
  - **Topical (hands only):** Calcipotriene 0.005% cream BID; Clobetasol 0.05% cream BID × 2 weeks then PRN
  - **Recent short-course medications (01/31/2023 for acute bronchitis):** Prednisone 20 mg, Azithromycin 250 mg, Codeine-guaifenesin
- **Drug Allergies (Important Documentation Gap Identified):**
  - **Structured FHIR `AllergyIntolerance` status:** *Not documented* (blank; not NKDA).
  - **Narrative Chart Record (`DocumentReference/189091`, 01/31/2023 Progress Note):**
    1. **Penicillin / penicillins:** Anaphylaxis (childhood history)
    2. **Sumatriptan succinate (injectable):** Dizziness and hypotension
  - *Action:* Reconcile these allergies into the structured EHR AllergyIntolerance list.
- **Recent Vitals & Laboratory Data:**
  - **Blood Pressure:** 120/75 mmHg (01/06/2023); prior 107/77 (08/07/2022), 147/101–149/96 (07/09/2022). Weight/height not documented in structured vitals.
  - **CBC (01/01/2023):** WBC 4.95–5.2 K/uL, Hemoglobin 12.61–12.9 g/dL, Hematocrit 36.1%, Platelets 269–275 K/uL (within normal limits).
  - **Prior CMP/LFTs (01/2022):** Na 139, K 4.5, Cr 0.94, AST 19 U/L, ALT 21 U/L (overdue for annual Cr/K and LFT monitoring).

---

## 2. Physical Examination

- **Integumentary:** Well-demarcated, erythematous, edematous plaques localized to the posterior neck and chest.

---

## 3. Assessment & Clinical Reasoning

### Primary Diagnosis
- **Allergic Contact Dermatitis (ACD) — `ICD-10-CM: L23.9`**
  - **Clinical Reasoning:** Well-demarcated, erythematous, **edematous** plaques localized to the **posterior neck and chest** are characteristic of acute-to-subacute allergic contact dermatitis (Type IV delayed-type hypersensitivity reaction). The sharply bordered plaque morphology and anatomic distribution strongly point to external contactant exposure—commonly necklaces/jewelry (nickel, cobalt, gold), fragrances/perfumes, hair care products (shampoo, conditioner, hair dye), clothing collars/tags or laundry detergents/fabric softeners, or occupational contactants (registered nurse).

### Differential Diagnosis Considered
1. **Irritant Contact Dermatitis (ICD):** Can present in similar distribution, though typically less sharply demarcated and less edematous than ACD; initial management (avoidance + topical corticosteroid) is similar.
2. **Drug-Induced Cutaneous Eruption / Lamotrigine-Associated Rash (SJS/TEN/DRESS) — *Critical Can't-Miss Diagnosis*:** Although the patient has been on a stable chronic dose of lamotrigine ER 200 mg daily since at least 01/2023, her 04/13/2023 refill protocol failed due to missing LFTs. It is essential to confirm uninterrupted adherence (no >5-day gap followed by full-dose re-initiation) and confirm absence of systemic or mucocutaneous red flags (fever, mucosal erosions, lymphadenopathy, facial edema, skin pain/tenderness, blistering, or Nikolsky sign).
3. **Plaque Psoriasis:** Considered given her active prescriptions for calcipotriene 0.005% and clobetasol 0.05% creams for her hands; however, plaque psoriasis classically presents with thick silvery-white scale rather than acute edematous plaques.
4. **Acute Urticaria:** Presents with well-demarcated erythematous edematous plaques (wheals), but individual lesions are transient (<24 hours) and migratory.
5. **Photodermatitis / Polymorphous Light Eruption (PMLE):** The posterior neck and V of the chest are sun-exposed areas (relevant in May), though sharply demarcated edematous plaques favor ACD.
6. **Erysipelas / Cellulitis:** Erysipelas can present as a well-demarcated erythematous edematous plaque, but is typically unilateral, warm, tender, and accompanied by systemic symptoms (fever/chills). *(Note: If bacterial infection were ever suspected, avoid all penicillins due to childhood anaphylaxis.)*

### Patient-Specific Factors Affecting Treatment Selection
1. **Bipolar I Disorder (`F31.9`):** **Avoid systemic corticosteroids (e.g., oral prednisone)** for localized dermatitis due to the high risk of precipitating mania, hypomania, or mood destabilization.
2. **Age-Related Osteoporosis (`M81.0`), Hypertension (`I10`), and GERD (`K21.9`):** Additional strong contraindications/cautions against systemic corticosteroids, further supporting localized topical therapy.
3. **Anatomic Location (Posterior Neck & Chest) & Existing Super-Potent Steroid:** The patient already has **clobetasol 0.05% cream** (Class I super-high potency) prescribed for her *hands*. She must be explicitly counseled **NOT** to apply clobetasol to the neck or chest due to the high risk of cutaneous atrophy, telangiectasia, striae, hypopigmentation, and systemic absorption on thinner skin. A **medium-potency topical corticosteroid** (**triamcinolone acetonide 0.1% cream**, Class IV) is the appropriate, guideline-concordant choice for localized plaques on the posterior neck and chest for a short course (≤14 days).
4. **Anticholinergic Burden & Seizure Threshold:** The patient takes **oxybutynin ER 15 mg daily** (anticholinergic), **prochlorperazine PRN**, and high-dose **bupropion XL 450 mg daily** (lowers seizure threshold). **Avoid first-generation sedating antihistamines** (e.g., diphenhydramine, hydroxyzine) due to additive anticholinergic toxicity, sedation, and potential seizure threshold lowering. If adjunctive pruritus relief is needed, recommend a **non-sedating second-generation H1 antihistamine** (e.g., cetirizine or loratadine).
5. **Penicillin Anaphylaxis:** Documented in prior notes (needs structured EHR entry); relevant if secondary bacterial infection develops (use non-beta-lactam agents such as doxycycline or clindamycin if ever indicated).

---

## 4. Treatment Plan & Patient Instructions

### 1. Prescribed Pharmacotherapy
- **Medication:** **Triamcinolone acetonide 0.1% topical cream** (`MedicationRequest/6b1c7b00-6016-4da4-a486-7a3a058edad0`)
- **Dispense:** 30 g tube, 0 refills
- **Directions (Sig):** Apply a thin layer to the affected areas of the posterior neck and chest **twice daily for up to 14 days**. Discontinue once the plaques resolve.
- **Safety Precautions:**
  - Do **not** apply to the face, eyelids, or under occlusive dressings.
  - Do **not** apply **clobetasol 0.05% cream** (prescribed for hands) to the neck or chest.

### 2. Trigger Identification & Supportive Skin Care
- **Allergen Identification & Avoidance:** Review and discontinue any potential contact triggers affecting the posterior neck and chest (necklaces/chains/metal jewelry, perfumes/fragrances, new shampoos/conditioners/hair dyes, laundry detergents/fabric softeners, clothing tags/collars, or occupational exposures). Wash new garments prior to wearing.
- **Skin Barrier Support:** Use a gentle, fragrance-free cleanser; apply a bland, fragrance-free emollient (e.g., plain petrolatum or ceramide cream) liberally and frequently (especially after bathing); use cool, damp compresses for 10–15 minutes to soothe edema and pruritus.
- **Adjunctive Pruritus Relief (Optional):** May use an over-the-counter **non-sedating second-generation antihistamine** such as **cetirizine 10 mg PO once daily** or **loratadine 10 mg PO once daily** as needed for itching (noting this helps itch symptoms only, not the underlying inflammation). **Avoid diphenhydramine (Benadryl) and hydroxyzine** due to interactions with oxybutynin and bupropion.

### 3. Medication Safety & Preventive Care Reconciliation
- Confirm continuous adherence to **lamotrigine ER 200 mg daily** without recent missed-dose gaps/restarts.
- Remind patient to complete previously ordered **CMP/LFTs** (overdue since 01/2022; required for ongoing lamotrigine refill protocol and annual creatinine/potassium monitoring on olmesartan).
- Reconcile **penicillin anaphylaxis** and **injectable sumatriptan** allergies into the structured EHR AllergyIntolerance module.

### 4. Follow-Up & Return Precautions
- **Routine Follow-Up:** Return to primary care clinic in **2 weeks** (or sooner if no improvement after **5–7 days** of topical triamcinolone) to confirm lesion resolution. If plaques persist, worsen, or recur frequently, consider **dermatology referral for patch testing** (and skin biopsy if atypical).
- **Urgent / Immediate Return Precautions (Same-Day Clinic or Emergency Department):** Instruct patient to seek immediate medical attention for any of the following:
  - Fever, chills, or systemic malaise
  - Mucosal involvement (sores or redness in the mouth, lips, eyes, or genital area)
  - Skin pain/burning, blistering, or peeling/sloughing
  - Facial or lip swelling, or difficulty breathing/swallowing
  - Rapid spread of the rash (>20% body surface area)
  - Signs of secondary bacterial infection (purulent drainage, increasing warmth/tenderness, or expanding erythema/red streaking)