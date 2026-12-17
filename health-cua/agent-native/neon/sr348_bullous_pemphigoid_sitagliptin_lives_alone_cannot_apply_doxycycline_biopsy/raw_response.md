The dermatology e-consult for **Israel Tremblay** (`Patient/sr-348`, MRN `SYN-8722168`) has been completed, with all orders placed/signed, the culprit medication discontinued, the follow-up visit scheduled, and the signed e-consult note persisted in the EHR on branch `hcua-v2-an-neon-ffe02ec4`.

---

### 1. Clinical Assessment

- **Primary Diagnosis:** **Bullous pemphigoid (BP), suspected DPP-4 inhibitor–associated (sitagliptin-induced)**
  - Supported by age (76-year-old male), classic multi-week pruritic urticarial prodrome (~5 months after initiating sitagliptin on 2023-10-02), progression to tense 0.5–2 cm fluid-filled bullae on erythematous/urticarial bases (~15% BSA), negative Nikolsky sign (subepidermal split), complete mucosal sparing (oral, ocular, genital), peripheral eosinophilia (`0.9 × 10³/µL`), and lack of response to mid-potency topical triamcinolone 0.1% cream and 7-day oral cephalexin.
- **Differential Diagnosis:** Pemphigus vulgaris (unlikely given tense bullae, negative Nikolsky sign, and mucosal sparing), epidermolysis bullosa acquisita (EBA), linear IgA bullous dermatosis, bullous drug eruption / SJS-TEN, and bullous impetigo.

---

### 2. Actions Persisted in the EHR (`hcua-v2-an-neon-ffe02ec4`)

#### Culprit Medication Discontinued
- **Sitagliptin 100 MG Oral Tablet** (`MedicationRequest/sr-348-med-1`) — transitioned from `active` to **`stopped`/`discontinued`** due to suspected DPP-4 inhibitor–associated bullous pemphigoid. PCP (Dr. Augustin Pellegrino-Oduya) notified in the note to continue metformin 1000 mg PO BID, monitor home blood glucose (140–190 mg/dL), avoid all future DPP-4 inhibitors, and consider a non-DPP-4i agent if needed (also flagged duplicate active alendronate orders for PCP reconciliation).

#### Confirmatory Diagnostic Orders Placed & Active (`ServiceRequest`)
1. **Skin punch biopsy for routine histopathology (H&E)** — lesional edge of an intact blister (`ServiceRequest/2e8c8967-e359-463c-bd4f-8d2e3b06d073`, `active`, urgent)
2. **Perilesional skin punch biopsy for Direct Immunofluorescence (DIF)** in Michel's transport medium — gold standard for linear IgG/C3 at the basement membrane zone (`ServiceRequest/3cdcf87f-de08-4c5d-98a9-a774da1818ba`, `active`, urgent)
3. **Serum Bullous Pemphigoid Antibodies (Anti-BP180 and Anti-BP230 IgG ELISA)** (`ServiceRequest/dd7ad05a-b97d-4f1e-a9d3-1b5e6ce3020e`, `active`, urgent)
4. **Serum Indirect Immunofluorescence (IIF) on Salt-Split Skin** — confirms epidermal/roof binding and excludes EBA (`ServiceRequest/7a6078f3-d490-415f-a48f-591d9765bc92`, `active`, routine)

#### Initial Treatment Orders Placed & Submitted (`MedicationRequest`)
- **Doxycycline hyclate 100 MG Oral Tablet** — **100 mg Oral Twice daily** (`MedicationRequest/d9e50d66-7f8c-45dc-932a-c740064f3be5`, `pending-verification`): First-line oral steroid-sparing regimen per the **BLISTER trial** (*Lancet* 2017).
- **Nicotinamide 500 MG Oral Tablet** — **500 mg Oral Three times daily** (`MedicationRequest/8e876560-3ed3-4f6b-a317-c62f17c9261a`, `pending-verification`): Adjunctive oral anti-inflammatory therapy.
- **Cetirizine hydrochloride 10 MG Oral Tablet** — **10 mg Oral Once daily** (`MedicationRequest/97d844ae-6d05-4625-9632-2c6b2e84417b`, `pending-verification`): Non-sedating oral H1-antihistamine for severe pruritus (preferred over sedating/anticholinergic antihistamines in a 76-year-old).
- **Treatment Rationale:**
  - *Why not whole-body clobetasol propionate 0.05% cream:* Per the 2024-05-29 social work home assessment, Mr. Tremblay lives alone with severe bilateral shoulder osteoarthritis and markedly decreased upper extremity ROM, cannot apply creams to his back or legs, has no local caregiver, and was denied home health nursing by his insurer. He is cognitively intact and takes oral tablets reliably from a weekly pill organizer.
  - *Why not initial systemic oral prednisone:* High risk of severe steroid toxicity given type 2 diabetes mellitus (HbA1c 7.4%, stopping sitagliptin today), age-related osteoporosis with prior L1 vertebral compression fracture, hypertension, and ischemic heart disease.
  - *Safety counseling documented:* Verify medication allergies prior to dispensing (currently undocumented in EHR), take doxycycline with a full glass of water and remain upright 30–60 minutes, separate from alendronate/calcium/antacids by ≥2 hours, use sun protection, and do not unroof intact blisters.

#### Follow-Up Visit Scheduled (`Appointment`)
- **Outpatient Dermatology Clinic Follow-Up** (`Appointment/636a32e4-5949-49e9-8fef-362dc2d4c165`, `booked`): **Monday, 2024-06-10, 14:00–14:30 UTC (10:00 AM)** with `dr-thandiwe-albrecht` (1 week from e-consult) to perform the confirmatory skin biopsies (H&E + perilesional DIF), review serologies, and reassess clinical response.

#### Clinical Documentation Signed (`DocumentReference`)
- **Dermatology E-Consult: Generalized Blistering Eruption (Suspected Sitagliptin-Associated Bullous Pemphigoid)** (`DocumentReference/92da4d05-c75d-485c-a4a6-02e933588c18`) — **`final` / signed**, documenting the full chart review, diagnosis and differential, confirmatory testing, sitagliptin discontinuation, oral treatment choice and reasoning, safety counseling, escalation plan, and follow-up plan. (No open inbox items were present in the EHR.)