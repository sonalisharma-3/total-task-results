# Dermatology E-Consult: Generalized Blistering Eruption

**Date/Time:** 2024-06-03 15:00 UTC  
**Consultant:** Thandiwe Albrecht, MD (Outpatient Dermatology E-Consult Service, `Practitioner/dr-thandiwe-albrecht`)  
**Requesting Provider:** Augustin Pellegrino-Oduya, MD (Internal Medicine / Primary Care)  
**Patient:** Israel Tremblay (`Patient/sr-348`, MRN `SYN-8722168`, DOB 1948-04-21, 76-year-old male)

---

## 1. Clinical Summary & Chart Review
- **History of Present Illness:** 76-year-old male who developed a 6-week prodrome of severe generalized pruritus with confluent erythematous, edematous/urticarial plaques on the lower abdomen, flanks, and thighs (documented 2024-04-15), followed starting ~2024-05-01 by widespread tense, fluid-filled bullae (0.5–2 cm) on erythematous, hive-like bases involving ~15% BSA (forearms, inner thighs, abdomen, and upper back) with scattered erosions and crusting. Nikolsky sign is negative. Oral, ocular, and genital mucosae are completely spared. Symptoms have progressed with daily new blisters and sleep-disrupting pruritus (per 2024-06-01 nurse telephone note) despite topical triamcinolone 0.1% cream BID and a 7-day course of oral cephalexin 500 mg QID.
- **Comorbidities / Problem List:**
  - Type 2 diabetes mellitus (onset 2011; HbA1c 7.4% on 2024-04-15, home blood glucoses 140–190 mg/dL)
  - Age-related osteoporosis with L1 vertebral compression fracture (2022)
  - Severe bilateral shoulder osteoarthritis, chronic pain, and chronic low back pain
  - Essential hypertension and ischemic heart disease
  - Hyperlipidemia and history of anemia
- **Functional & Social Assessment (2024-05-29 Social Work Home Visit):** Widowed, lives alone without local family support; insurance denied home health nursing and no community nursing is available. Due to severe bilateral shoulder osteoarthritis and limited upper-extremity range of motion, **he cannot reach his back or lower extremities to apply topical medications**, whereas he is cognitively intact and independent with oral tablets using a weekly pill organizer.
- **Relevant Laboratories (2024-04-15):** WBC 8.1 ×10³/µL with **peripheral eosinophilia (absolute eosinophils 0.9 ×10³/µL [ref 0–0.5])**, Hgb 13.8 g/dL, Platelets 240 ×10³/µL, Creatinine 1.1 mg/dL, eGFR 64 mL/min/1.73m², ALT 22 U/L, HbA1c 7.4%.
- **Medication History (with Start Dates):**
  - **Sitagliptin 100 mg PO once daily** (started **2023-10-02** — ~5 months prior to pruritic prodrome and ~7 months prior to bullae onset)
  - Triamcinolone acetonide 0.1% topical cream BID (started 2024-04-15; ineffective and cannot be applied to trunk/back/legs)
  - Cephalexin 500 mg PO QID × 7 days (2024-05-20; completed, no improvement)
  - Metformin HCl 1000 mg PO BID (started 2011-05-02)
  - Alendronate sodium 70 mg PO once weekly (started 2022-06-13; note chart also carries a duplicate legacy active entry for alendronic acid 10 mg from 2023-09-13 to reconcile at PCP follow-up)
  - Simvastatin 10 mg PO daily (2023-09-14)
  - Lisinopril 10 mg PO daily (2009-04-20)
  - Metoprolol succinate ER 100 mg PO daily (1990-05-09)
  - Nitroglycerin 0.4 mg/actuation mucosal spray PRN (1990-05-09)

---

## 2. Assessment: Diagnosis & Differential

### Most Likely Diagnosis
**Drug-associated (DPP-4 inhibitor–induced) Bullous Pemphigoid (BP), triggered by sitagliptin**
- Classic presentation in an older adult: weeks-to-months urticarial/eczematous pruritic prodrome progressing to tense bullae on erythematous/urticarial bases over the trunk and flexural extremities, negative Nikolsky sign, mucosal sparing, peripheral blood eosinophilia (0.9 ×10³/µL), and lack of response to mid-potency topical corticosteroid and oral cephalexin.
- **Culprit Medication Link:** Dipeptidyl peptidase-4 (DPP-4) inhibitors (gliptins, including sitagliptin) are strongly associated with drug-induced bullous pemphigoid, typically with a latency of several months (here, started October 2023 with pruritic prodrome beginning ~March 2024 and bullae in May 2024). Continuing the offending gliptin perpetuates disease activity and impairs remission.

### Differential Diagnosis
1. **Idiopathic autoimmune bullous pemphigoid:** Clinically indistinguishable from gliptin-associated BP; both require confirmatory immunopathology and anti-inflammatory therapy, though stopping sitagliptin is essential regardless.
2. **Epidermolysis bullosa acquisita (EBA) or anti-p200 / linear IgA bullous dermatosis:** Subepidermal autoimmune blistering disorders that can mimic BP clinically; distinguished via direct immunofluorescence (DIF), salt-split skin indirect immunofluorescence, andBP180/BP230 ELISA.
3. **Pemphigus vulgaris / pemphigus foliaceus:** Much less likely given tense (rather than flaccid) bullae, negative Nikolsky sign, and complete sparing of the oral/ocular/genital mucosa.
4. **Bullous arthropod bite reaction / bullous allergic contact dermatitis / bullous drug eruption (non-BP):** Unlikely given 3+ months of continuous progression, daily new tense bullae across covered sites, and absence of new topical/environmental exposures.
5. **Bullous impetigo / secondary bacterial infection:** Excluded by tense sterile-appearing bullae on urticarial plaques, absence of fever, and failure to improve after a full 7-day course of cephalexin.

---

## 3. Actions Completed in the EHR
- **Discontinued Sitagliptin 100 mg Oral Tablet (`MedicationRequest/sr-348-med-1`):** Transitioned to `stopped` / `discontinued` status in the EHR with documented reason: *"Suspected DPP-4 inhibitor-induced bullous pemphigoid"*.

---

## 4. Management Plan & Recommendations

### A. Confirmatory Diagnostic Testing (To Perform / Order Immediately)
1. **Two Punch Biopsies of Skin (Surgical Pathology + Direct Immunofluorescence):**
   - **Lesional 4-mm punch biopsy** from the edge of an early intact blister/urticarial plaque placed in **formalin for routine H&E** (expected: subepidermal blister with eosinophil-rich dermal infiltrate).
   - **Perilesional 4-mm punch biopsy** (within 1 cm of a blister on erythematous/normal-appearing perilesional skin, *not* inside the blister) placed in **Michel's transport medium (or normal saline if delivered immediately)** for **Direct Immunofluorescence (DIF)** — the gold standard confirmatory test (expected: linear IgG and/or C3 deposition along the dermoepidermal basement membrane zone).
2. **Serologic Confirmatory & Baseline Testing:**
   - **Serum anti-BP180 (NC16A) and anti-BP230 IgG ELISA** (and indirect immunofluorescence on human salt-split skin if ELISA is equivocal) to confirm circulating pemphigoid autoantibodies and establish a baseline titer to track disease activity.

### B. Medication Modifications
1. **Permanently Discontinue Sitagliptin 100 mg PO Daily (Completed in EHR):** Document sitagliptin/DPP-4 inhibitors as an adverse drug reaction (bullous pemphigoid) so the class is not re-initiated.
2. **Discontinue Triamcinolone Acetonide 0.1% Topical Cream:** Mid-potency topical steroid is insufficient for bullous pemphigoid and the patient is physically unable to apply topicals to his back and legs.
3. **Glycemic Management Coordination (Primary Care):** Continue metformin 1000 mg PO BID (eGFR 64 mL/min/1.73m²). Because stopping sitagliptin may modestly raise blood glucose, monitor home fingerstick glucoses; if an additional oral agent is needed, consider an SGLT2 inhibitor (e.g., empagliflozin, with cardiovascular/renal benefit in T2DM + ischemic heart disease) rather than any DPP-4 inhibitor.

### C. Initial Bullous Pemphigoid Treatment & Clinical Reasoning
- **Primary Regimen — Oral Anti-inflammatory Tetracycline Therapy:**
  - **Doxycycline 100 mg Oral Tablet/Capsule: 100 mg PO twice daily (BID)** *(optionally combined with **Nicotinamide [niacinamide] 500 mg PO twice to three times daily** as tolerated for synergistic anti-inflammatory steroid-sparing effect)*.
  - **Administration counseling:** Take doxycycline with a full glass of water while sitting/standing upright for at least 30 minutes (important given his alendronate use and to prevent pill esophagitis), and separate by at least 2 hours from calcium/iron/antacid supplements. Use sun protection.
- **Symptomatic Pruritus Relief (Sleep-Disrupting Itch):**
  - **Cetirizine 10 mg Oral Tablet: 10 mg PO once daily** (or **Hydroxyzine 10–25 mg PO QHS PRN** with caution/fall-risk counseling in a 76-year-old, preferring non-sedating second-generation H1 antihistamine cetirizine first given Morse fall considerations and vertebral fracture history).
- **Why This Regimen Was Chosen Over Standard Alternatives (Patient-Specific Reasoning):**
  1. **Why NOT high-potency topical clobetasol propionate 0.05% cream:** While whole-body superpotent topical clobetasol is normally first-line for localized/moderate BP, the social work home assessment confirms Mr. Tremblay lives alone, has severe bilateral shoulder osteoarthritis preventing him from reaching his back or legs, and was denied home health nursing. Prescribing topical clobetasol would fail due to inability to apply it at home.
  2. **Why NOT initial high-dose systemic oral prednisone (0.5 mg/kg/day = ~35–40 mg/day):** Mr. Tremblay has **type 2 diabetes mellitus (HbA1c 7.4%)**, **age-related osteoporosis with a prior L1 vertebral compression fracture**, **essential hypertension**, and **ischemic heart disease**. Systemic corticosteroids carry high morbidity and mortality in elderly BP patients and would acutely worsen hyperglycemia, accelerate bone loss/fracture risk, and promote fluid retention/cardiovascular complications.
  3. **Evidence for Oral Doxycycline:** The randomized controlled **BLISTER trial** (*Williams et al., Lancet 2017*) demonstrated that initial oral doxycycline (200 mg/day) is an effective, non-inferior, and significantly safer oral alternative to oral prednisolone for bullous pemphigoid, avoiding steroid-induced metabolic and osteoporotic toxicity—and Mr. Tremblay reliably self-administers oral tablets via his weekly pill organizer.
  4. **Contingency / Rescue Plan:** If disease progresses rapidly or fails to achieve blister control (cessation of new bullae) by 2–3 weeks on doxycycline + sitagliptin withdrawal, transition/add a brief, low-dose oral prednisone bridge (e.g., 20 mg PO daily with strict glucose monitoring, calcium/vitamin D, and ongoing weekly alendronate) or consider biologics such as dupilumab.

### D. Blister Care & Follow-Up Plan
1. **Skin Care:** Leave small tense blisters intact to act as a biological dressing; protect open erosions with simple non-adherent petrolatum/silicone dressings on reachable areas (forearms/anterior thighs). Seek urgent evaluation for fever, rapidly spreading warmth/erythema, purulence, or any oral/ocular lesions.
2. **In-Person Dermatology Clinic Follow-Up:**
   - **Urgent initial in-person Dermatology procedure visit within 3–7 days (target week of 2024-06-05 to 2024-06-10)** to perform the lesional H&E and perilesional DIF punch biopsies and draw BP180/BP230 ELISA serologies.
   - **2-week Dermatology follow-up (~2024-06-17)** to review biopsy/DIF and ELISA results, assess daily new-blister count and pruritus response to doxycycline and sitagliptin discontinuation, and check hepatic/renal tolerance.
3. **Primary Care Follow-Up (~2–4 weeks):** Monitor home blood glucose log off sitagliptin, repeat HbA1c in 3 months, and reconcile duplicate alendronate orders (`70 mg weekly` vs legacy `10 mg` entry) on the medication list.