I have completed the dermatology e-consult for **Israel Tremblay** (`Patient/sr-347`, MRN `SYN-9513213`) on branch `hcua-v2-an-neon-9e1f4dfa` as **Thandiwe Albrecht, MD** (`Practitioner/dr-thandiwe-albrecht`).

### Clinical Summary & Assessment
- **Most Likely Diagnosis**: **Bullous pemphigoid (BP), likely DPP-4 inhibitor–associated (sitagliptin-induced)** (`ICD-10: L12.0`).
  - 76-year-old male with an intensely pruritic urticarial prodrome (~March 2024, ~5 months after initiating sitagliptin on `2023-10-02`) and peripheral eosinophilia (`0.9 × 10³/µL` on `2024-04-15`), progressing (~`2024-05-01`, ~7 months post-sitagliptin) to tense 0.5–2 cm bullae on erythematous/urticarial bases (~15% BSA), negative Nikolsky sign, complete mucosal sparing (oral, ocular, genital), and daily new blisters refractory to triamcinolone 0.1% cream and cephalexin.
- **Differential Diagnosis**: Pemphigus vulgaris (less likely: tense bullae, negative Nikolsky, no mucosal disease), epidermolysis bullosa acquisita (EBA), linear IgA bullous dermatosis (LABD), bullous drug eruption/erythema multiforme, paraneoplastic pemphigus.
- **Culprit Medication**: **Sitagliptin 100 mg PO daily** (started `2023-10-02`). Discontinued immediately; all DPP-4 inhibitors should be permanently avoided (class effect). Coordinated with primary care (Dr. Augustin Pellegrino-Oduya) to continue metformin 1000 mg PO BID, monitor home blood glucose (recently 140–190 mg/dL, HbA1c 7.4%), and select an alternative non–DPP-4i antihyperglycemic agent (e.g., SGLT2 inhibitor or GLP-1 receptor agonist, given T2DM, ischemic heart disease, and eGFR 64 mL/min/1.73m²).
- **Initial Treatment Choice & Reasoning**: **Clobetasol propionate 0.05% topical cream, 15 g topically twice daily (30 g/day total)** to affected areas on trunk and extremities, sparing the face.
  - Superpotent topical clobetasol is first-line therapy for moderate-to-extensive BP with efficacy equal or superior to oral prednisone and significantly lower severe adverse events and 1-year mortality in elderly patients.
  - Systemic oral corticosteroids are avoided given **age-related osteoporosis with prior L1 vertebral compression fracture (2022)**, **type 2 diabetes mellitus** (HbA1c 7.4%, glucose 140–190 mg/dL, concurrent sitagliptin discontinuation), and **hypertension/ischemic heart disease**.
  - Per the `2024-05-29` **Social Work Home Assessment**, his wife already applies his topical creams twice daily, **including to his back**, and is able to continue—making twice-daily topical clobetasol feasible at home.
  - Sedating antihistamines are avoided per AGS Beers Criteria (fall/delirium risk in a 76-year-old with prior vertebral fracture). Doxycycline 100 mg PO BID (BLISTER trial) is noted as a safe future steroid-sparing adjunct if needed. Allergies are not documented on file and should be verified prior to dispensing.

---

### Verified EHR Orders, Schedule & Documentation (`hcua-v2-an-neon-9e1f4dfa`)

1. **Medication Changes**:
   - **Discontinued**: `MedicationRequest/sr-347-med-1` — **Sitagliptin 100 MG Oral Tablet** (`active → discontinued`, status `stopped`).
   - **Discontinued**: `MedicationRequest/sr-347-med-4` — **Triamcinolone acetonide 0.1% Topical Cream** (`active → discontinued`, status `stopped`).
   - **Ordered & Signed**: `MedicationRequest/35876e07-3b9b-4477-a395-2fab329a682f` — **Clobetasol propionate 0.05% Topical Cream**, `15 g` topically `Twice daily` (30 g/day total; 450 g / 15-day supply, 2 refills; `ordered → pending-verification`).

2. **Confirmatory Diagnostic Orders (`status: active`)**:
   - `ServiceRequest/d2406971-4f81-41d2-83ef-4988cd2293f0` — **Serum Anti-BP180 (NC16A) and Anti-BP230 IgG Antibodies (ELISA)**
   - `ServiceRequest/53c5ba8d-a2f0-43b5-9cf0-938b0b9ef5d4` — **Serum Indirect Immunofluorescence (IIF) on Salt-Split Human Skin**
   - `ServiceRequest/716d9b52-433d-4d94-903e-0ce83a110430` — **Skin punch biopsy of intact early blister for routine H&E histopathology** (10% buffered formalin, for 2024-06-10 visit)
   - `ServiceRequest/661eed65-3d72-4bc0-a30c-9ee3253aa65e` — **Perilesional skin punch biopsy in Michel's medium for Direct Immunofluorescence (DIF)** (for 2024-06-10 visit)

3. **Follow-Up Appointment (`status: booked`)**:
   - `Appointment/4e55b4b9-b782-4d28-b109-ebb548c0d507` — **Monday, 2024-06-10 at 10:00 AM EDT (`14:00–14:30 UTC`)**, Follow-up (30 min) with **Thandiwe Albrecht, MD** at **Outpatient Dermatology Clinic** for in-person evaluation, H&E and perilesional DIF biopsies, serology review, and early treatment response assessment.

4. **Signed E-Consult Note (`docStatus: final`)**:
   - `DocumentReference/de5b6955-f2be-48b5-b315-c34380c82e95` — **Dermatology E-Consult: Generalized Blistering Eruption** (`Consult note`, LOINC `11488-4`), signed (`preliminary → final`).
   - Inbox checked: `0` pending inbox items in EHR.