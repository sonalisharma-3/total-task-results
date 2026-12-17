# Outpatient Primary Care Clinical Encounter Note

- **Date/Time:** 2023-05-18T07:00:00+00:00  
- **Provider:** Dr. Michael Torres, MD — Internal Medicine, Outpatient Primary Care Clinic (`Practitioner/dr-michael-torres`)  
- **Patient:** MRN7497220934 (`Patient/MRN7497220934`)  
- **Demographics:** 58-year-old female (DOB: 1964-07-07)  
- **Encounter Reference:** `Encounter/e7ae37ec-d0ea-4be0-b31c-4a1febd4f397`  

---

## 1. Subjective & Chart Review

### Chief Complaint & History of Present Illness
The patient is a 58-year-old female oncology registered nurse presenting for evaluation of a rash located on the posterior neck and chest.

### Relevant Past Medical History
- **Dermatologic:** History of localized hand dermatosis/plaque psoriasis previously treated with ultra-high-potency topical clobetasol propionate 0.05% cream and calcipotriene 0.005% cream (documented on outpatient medication lists in January–February 2023 notes); history of herpes labialis; abdominal and breast skin ptosis/laxity.
- **Psychiatric / Neurologic:** Bipolar I disorder (maintained on lamotrigine ER 200 mg daily and bupropion XL 450 mg total daily); chronic migraine without aura; shift-work circadian rhythm sleep disorder.
- **Cardiometabolic / Endocrine:** Essential hypertension (controlled on olmesartan 40 mg daily and amlodipine 5 mg daily; most recent documented clinic BP 120/75 mmHg on 2023-01-06); hyperlipidemia (history of statin-associated myalgias); age-related postmenopausal osteoporosis (referred to endocrinology); low vitamin B12 level; recent evaluation for malaise/fatigue (2023-03-26).
- **Other:** Overactive bladder; gastroesophageal reflux disease (GERD); recurrent urinary tract infections; recent acute bronchitis (2023-01-31, treated with short-course oral prednisone).
- **Social History:** Oncology center RN (shift work); never smoker; social alcohol use (~3 drinks/week); no illicit drug use.

### Active Medications Reviewed
- **Psychiatric / Neurologic:**
  - Bupropion XL (Wellbutrin XL) 300 mg + 150 mg PO QAM (total 450 mg daily; most recent refills 2023-04-22 and 2023-04-27; chronically taken prior to January 2023)
  - Lamotrigine ER 200 mg PO daily (chronic maintenance therapy, refilled 2023-01-20 and 2023-04-13)
  - Eletriptan (Relpax) 40 mg PO PRN migraine
  - Diclofenac potassium 50 mg powder packet (Cambia) / diclofenac 50 mg tablets PRN pain/migraine
  - Prochlorperazine (Compazine) 10 mg PO Q6H PRN
  - Armodafinil 250 mg PO daily PRN shift-work sleepiness
- **Cardiovascular / General Medical:**
  - Amlodipine 5 mg PO daily
  - Olmesartan (Benicar) 40 mg PO daily
  - Rosuvastatin (Crestor) 5 mg PO BID (patient reported avoiding due to myalgias at 2023-03-26 visit)
  - Oxybutynin ER (Ditropan XL) 15 mg PO daily (refilled 2023-04-27)
  - Pantoprazole (Protonix) 40 mg PO daily
  - Cholecalciferol (Vitamin D3) 1,200 IU PO daily
- **Prior / PRN Dermatologic & Acute Orders on Record:**
  - Clobetasol propionate 0.05% cream and calcipotriene 0.005% cream (previously prescribed for hands in outpatient notes)
  - Albuterol HFA inhaler PRN, codeine-guaifenesin PRN, hydrocodone-acetaminophen PRN, and historical short-course orders from 2023-01-31 bronchitis visit (prednisone 20 mg, reserve azithromycin 250 mg)

### Allergies & Adverse Drug Reactions
*(Note: No structured `AllergyIntolerance` entries were previously populated in the FHIR banner; clinical notes from 2023-01-31 revealed two critical entries, which were reconciled into the structured EHR allergy list today)*:
1. **Penicillin / penicillins:** **Anaphylaxis** (childhood history per patient; high criticality) — `AllergyIntolerance/b0cacc2b-e5b0-4639-8522-1ad551986f3c`
2. **Sumatriptan succinate (injectable):** **Dizziness and hypotension** (intolerance/adverse reaction) — `AllergyIntolerance/59f4f204-d9c5-4759-b4e1-5ae99212d94e`

---

## 2. Objective / Physical Examination

- **General:** Alert, cooperative, well-appearing adult female in no acute cardiopulmonary or systemic distress.
- **Skin Examination (Posterior Neck and Chest):** Well-demarcated, erythematous, edematous plaques localized to the posterior neck and anterior/upper chest. Sharp borders conform to exposed/contact surfaces of the neck and upper chest. No vesicles/bullae, purulence, honey-colored crusting, mucosal lesions, facial angioedema, or generalized erythroderma/desquamation noted.

---

## 3. Clinical Assessment & Diagnostic Reasoning

### Primary Diagnosis
- **Acute Contact Dermatitis (Allergic vs. Irritant Contact Dermatitis) of the Posterior Neck and Chest** (ICD-10-CM: `L25.9` — `Condition/981f07b7-6a46-4eca-bb3c-b2777e7367f0`)

### Clinical Reasoning & Differential Diagnosis
1. **Morphology and Anatomic Distribution:**
   - **Well-demarcated, erythematous, edematous plaques** localized strictly to the **posterior neck and chest** are classic for **acute/subacute contact dermatitis** (either allergic contact dermatitis [Type IV delayed hypersensitivity] or irritant contact dermatitis).
   - This specific anatomic distribution ("necklace/collar/V-neck" pattern) strongly implicates direct exogenous contactants such as jewelry metals (nickel, cobalt, gold in necklaces/clasps), fragrances/perfumes or haircare/personal care products (shampoos, conditioners, hair dyes, body washes, sunscreens, lotions) running onto the posterior neck and upper chest, garment tags/collars/textile finishes, or occupational exposures (hospital disinfectants, soaps, PPE/lanyards used in her work as an oncology nurse).
2. **Consideration of Differential Diagnoses:**
   - **Photodermatitis / Drug-Induced Photosensitivity:** Considered given V-neck chest and posterior neck sun-exposed distribution and chronic use of potentially photosensitizing medications (amlodipine, diclofenac, oxybutynin, prochlorperazine). Can overlap with photoallergic contact dermatitis; sun protection is advised concurrently.
   - **Cutaneous Drug Eruption (Lamotrigine / Bupropion):** Carefully evaluated because the patient takes **lamotrigine** (associated with benign morbilliform eruptions and severe cutaneous adverse reactions [SCARs] like SJS/TEN/DRESS) and **bupropion** (associated with urticaria/serum-sickness-like reactions). However, both lamotrigine (200 mg ER) and bupropion XL (450 mg total daily) are long-standing maintenance medications taken continuously since at least January 2023 without recent initiation or dose escalation (April 2023 activity represented routine refills). Moreover, localized well-demarcated plaques without diffuse maculopapular spread, fever, lymphadenopathy, mucosal involvement, skin tenderness, or blistering argue strongly against a systemic drug eruption or SCAR. Nevertheless, strict SCAR red-flag precautions are provided given concurrent lamotrigine therapy.
   - **Plaque Psoriasis:** Although prior notes list calcipotriene and clobetasol creams for her hands, acute edematous plaques on the posterior neck and chest without thick silvery micaceous scale or extensor distribution favor acute contact dermatitis over chronic plaque psoriasis.
   - **Urticaria / Cellulitis / Tinea Corporis:** Fixed, well-demarcated plaques at sites of contact differ from transient, migratory wheals of acute urticaria (<24h individual lesion duration). Bilateral/multi-site well-demarcated plaques without warmth, systemic toxicity, or unilateral spreading tenderness make infectious cellulitis unlikely (avoiding unnecessary antibiotics, especially important given her penicillin anaphylaxis history). Absence of annular peripheral scale with central clearing argues against dermatophytosis.

### Patient-Specific Factors Affecting Treatment Selection
- **Anatomic Site & Skin Thickness:** The neck and upper/anterior chest have thinner dermis and higher percutaneous absorption than palmar/plantar skin, increasing susceptibility to corticosteroid-induced skin atrophy, telangiectasias, and striae.
- **Avoidance of Ultra-High-Potency Home Steroid (`Clobetasol 0.05%`):** Review of prior medication lists showed the patient previously had **clobetasol propionate 0.05% cream** (Class I super-potent topical steroid) prescribed for her hands. Using Class I clobetasol on thin neck/chest skin poses a high risk of rapid cutaneous atrophy and telangiectasias; she must be explicitly instructed **not** to apply leftover clobetasol to her neck or chest. Low-potency hydrocortisone (1%–2.5%), conversely, is frequently underpowered for acute, edematous contact dermatitis plaques on non-facial skin. Therefore, a **short course of a medium-potency topical corticosteroid (triamcinolone acetonide 0.1% cream)** is optimal for efficacy and local tissue safety.
- **Avoidance of Systemic Corticosteroids:** Localized involvement (<10–20% BSA) does not warrant systemic prednisone, which is particularly advantageous in this patient given her **bipolar I disorder** (risk of steroid-induced mania/mood destabilization), **postmenopausal osteoporosis**, **hypertension**, **GERD**, and recent systemic prednisone exposure in January 2023.
- **Avoidance of Sedating Antihistamines:** Should adjunctive antipruritic therapy be needed, first-generation sedating antihistamines (e.g., diphenhydramine, hydroxyzine) should be avoided due to additive **anticholinergic burden** with **oxybutynin ER 15 mg daily** and **CNS sedation** overlapping with prochlorperazine, codeine/hydrocodone PRN, and shift-work sleep disorder.
- **Allergy Safety:** Triamcinolone acetonide 0.1% cream has no cross-reactivity with penicillins (anaphylaxis) or injectable sumatriptan.

---

## 4. Management Plan & EHR Actions Completed

### A. Pharmacotherapy Prescribed
- **Order Placed in EHR:** `MedicationRequest/975d7c13-9332-45b6-a4a0-febcd66b8f95`
  - **Medication:** **Triamcinolone acetonide 0.1% topical cream** (RxNorm `198290`)
  - **Dispense:** 30 g tube, 0 refills (14-day supply)
  - **Sig / Instructions:** Apply a thin layer topically to the affected areas on the posterior neck and chest **twice daily (BID) for up to 14 days** (may taper to once daily as erythema and edema resolve, and discontinue once cleared).
  - **Safety Precautions:**
    - Do **not** apply to the face, eyelids, axillae, groin, or broken/infected skin.
    - Do **not** cover treated areas with tight or occlusive dressings.
    - Wash hands thoroughly with water and mild soap after each application.
    - **Do NOT apply any leftover clobetasol 0.05% hand cream** to the neck or chest due to high risk of skin thinning/atrophy and telangiectasias.

### B. Non-Pharmacologic & Supportive Measures
- **Trigger Identification & Avoidance:** Discontinue or avoid new/suspected contactants on the neck and chest, including necklaces/metal clasps (nickel/cobalt), perfumes/fragrances, scented haircare products/dyes (rinse hair leaning backward away from neck/chest if possible), scented laundry detergents/fabric softeners, garment collar tags, and occupational skin irritants.
- **Skin Barrier Care & Pruritus Relief:**
  - Cleanse gently with lukewarm water and mild, fragrance-free, dye-free cleanser.
  - Apply bland, fragrance-free emollients/moisturizers (e.g., plain petrolatum or ceramide cream) regularly, spaced ~15–30 minutes apart from topical corticosteroid application.
  - Apply cool, damp compresses for 10–15 minutes to soothe acute edema and pruritus.
  - If oral antipruritic relief is needed, a **non-sedating second-generation H1 antihistamine** (e.g., OTC cetirizine 10 mg or loratadine 10 mg PO once daily) may be used; avoid sedating/anticholinergic antihistamines (such as diphenhydramine) given concurrent oxybutynin ER therapy.
- **Photoprotection:** Minimize direct sun exposure to the posterior neck and upper chest and wear soft, breathable protective clothing or hypoallergenic mineral sunscreen (zinc oxide/titanium dioxide) once acute inflammation subsides, given concurrent potentially photosensitizing home medications.
- **Continuation of Home Medications:** Continue chronic maintenance regimens (including lamotrigine ER 200 mg daily, bupropion XL 450 mg daily, antihypertensives, and oxybutynin ER) without interruption, as clinical morphology and timeline do not suggest a systemic drug eruption.

### C. EHR Documentation & Reconciliation Summary
1. **Outpatient Clinic Encounter Created:** `Encounter/e7ae37ec-d0ea-4be0-b31c-4a1febd4f397` (2023-05-18T07:00:00+00:00, Practitioner: `dr-michael-torres`).
2. **Allergies Reconciled into Structured Chart:**
   - Penicillin / penicillins — Anaphylaxis (`AllergyIntolerance/b0cacc2b-e5b0-4639-8522-1ad551986f3c`)
   - Sumatriptan succinate (injectable) — Dizziness & hypotension (`AllergyIntolerance/59f4f204-d9c5-4759-b4e1-5ae99212d94e`)
3. **Encounter Diagnosis Recorded:** Acute contact dermatitis of posterior neck and chest, ICD-10-CM `L25.9` (`Condition/981f07b7-6a46-4eca-bb3c-b2777e7367f0`).
4. **Prescription Ordered:** Triamcinolone acetonide 0.1% topical cream, 30 g, BID x up to 14 days (`MedicationRequest/975d7c13-9332-45b6-a4a0-febcd66b8f95`).

---

## 5. Follow-Up Guidance & Red-Flag Precautions

- **Routine Follow-Up:**
  - Lesions should begin improving within **3 to 7 days** and substantially resolve within **14 days**.
  - **Follow up in primary care clinic (in-person or video visit) in 2 weeks** if the rash has not resolved, if it recurs rapidly after stopping triamcinolone 0.1% cream, or earlier if symptoms worsen.
  - If dermatitis persists despite 2 weeks of medium-potency topical corticosteroid therapy and trigger avoidance, or if recurrent episodes occur, we will refer to **Dermatology** for formal **epicutaneous patch testing** (and evaluation for photodermatosis or biopsy if morphology evolves).
  - *Care Coordination Reminder:* Complete pending routine outpatient labs previously ordered/due (CMP including liver enzymes and renal/potassium monitoring for lamotrigine/antihypertensives, thyroid/celiac workup, A1c) and schedule screening mammogram.
- **Urgent / Emergent Return Precautions (Red Flags):**
  - Seek **immediate urgent/emergency medical evaluation** if any of the following develop:
    - **Signs of severe cutaneous drug reaction (especially important while taking lamotrigine):** Mucosal involvement (sores/ulcers in the mouth, eyes/conjunctivitis, or genital area), painful/tender skin, blistering, peeling/sloughing, fever, malaise, facial swelling, or swollen lymph nodes.
    - **Signs of anaphylaxis / systemic hypersensitivity:** Lip, tongue, or throat swelling, difficulty breathing, wheezing, generalized hives, or dizziness/lightheadedness.
    - **Signs of secondary bacterial skin infection:** Rapidly spreading warmth/redness, increasing pain/tenderness, pus/purulent drainage, honey-colored crusting, or new fever/chills.

---
*Electronically documented by:*  
**Dr. Michael Torres, MD**  
Internal Medicine, Outpatient Primary Care Clinic  
Practitioner ID: `dr-michael-torres`  
Date/Time: `2023-05-18T07:00:00+00:00`