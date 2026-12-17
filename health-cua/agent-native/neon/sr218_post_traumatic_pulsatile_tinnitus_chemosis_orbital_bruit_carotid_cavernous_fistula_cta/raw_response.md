### Clinical Summary & Extra-Otologic Findings (`Patient/sr-218`, MRN `SYN-6623612`, Terence Kilback, 42yo M)

Although referred to Otolaryngology for 1 week of constant, right-sided, pulse-synchronous tinnitus (worse supine) with **normal bilateral otoscopy**, review of the ED (`2024-05-08`), optometry (`2024-05-30`), and primary care (`2024-05-31`) notes reveals classic **extra-otologic neurovascular and orbital findings**:
1. **Recent skull base trauma (2024-05-08 ED):** 3 m fall from a scaffold striking the right head/face (brief LOC); non-contrast CT showed a **nondisplaced closed fracture of the right greater wing of the sphenoid extending to the lateral wall of the sphenoid sinus** (adjacent to the cavernous sinus and cavernous ICA), with no intracranial hemorrhage and normal baseline vision (`20/20` OU, full motility).
2. **Classic orbital / neuro-ophthalmic triad & complications (2024-05-30 Optometry & 2024-05-31 PCP):**
   - **Objective pulse-synchronous right orbital bruit** audible over the closed right eyelid (absent on left; no cervical bruit).
   - **Right proptosis / exophthalmos:** Hertel exophthalmometry **20 mm OD vs. 17 mm OS** (3 mm asymmetry).
   - **Marked right chemosis with dilated, tortuous "corkscrew" episcleral vessels** over the entire globe (misdiagnosed at urgent care on `2024-05-27` as bacterial conjunctivitis; unresponsive to polymyxin B/trimethoprim drops; no discharge/itching; clear cornea; deep, quiet anterior chamber).
   - **Markedly elevated right intraocular pressure (IOP):** **30 mmHg OD vs. 15 mmHg OS** (secondary ocular hypertension from elevated episcleral venous pressure).
   - **Decreased right visual acuity:** **20/30 OD** (declined from `20/20` on `2024-05-08`), `20/20` OS; no RAPD.
   - **Right cranial nerve VI (abducens) palsy:** limited right abduction with horizontal diplopia on right gaze.
3. **Contrast safety (2024-05-31):** Creatinine **0.9 mg/dL**, eGFR **108 mL/min/1.73 m²** (normal renal function); PCP note documents NKDA and no prior contrast allergy (note: structured FHIR `AllergyIntolerance` list is unpopulated).

---

### Primary Diagnosis to Rule Out & Urgency

- **Most likely diagnosis:** **Right traumatic direct carotid-cavernous fistula (CCF; Barrow Type A)** — a high-flow arteriovenous shunt between the cavernous segment of the right internal carotid artery and the cavernous sinus secondary to the right sphenoid bone fracture.
- **Urgency:** **EMERGENT / STAT (same-day evaluation and imaging).** Active visual acuity decline (`20/20 → 20/30`), markedly elevated IOP (`30 mmHg`), proptosis, and CN VI palsy indicate **vision-threatening** (glaucomatous optic neuropathy, CRVO, venous stasis retinopathy, ischemic optic neuropathy) and potentially **life-threatening** (cortical venous reflux with intracranial hemorrhage or epistaxis into the fractured sphenoid sinus) pathology. Routine outpatient workup or delaying for audiometry is inappropriate.

---

### Actions Committed & Verified on Branch `hcua-an-neon-9957dccb`

1. **Signed STAT Diagnostic & Referral Orders (`ServiceRequest`, `status: active`, `priority: stat`):**
   - **CT Angiography (CTA) Head and Neck with IV Contrast** (`ServiceRequest/1ecf159a-ba7d-4023-a903-7a650fc9d241`, CPT `70496` / `70498`) — rapid first-line non-invasive vascular imaging to confirm CCF, evaluate cavernous sinus/SOV dilatation, sphenoid fracture relationship, and screen for cortical venous reflux.
   - **Urgent Referral to Neurointerventional Radiology / Endovascular Neurosurgery** (`ServiceRequest/d29826f2-48c9-4e3d-bc19-e30306dd1235`) — for gold-standard diagnostic digital subtraction cerebral angiography (DSA) and definitive endovascular embolization.
   - **Urgent Referral to Ophthalmology / Neuro-Ophthalmology** (`ServiceRequest/4b293bf4-6b1d-416f-b216-635dc2139755`) — for immediate IOP-lowering management (aqueous suppressants), dilated fundus/optic nerve examination, and vision preservation.
2. **Medication Management & Treatment Avoided:**
   - **Strictly avoided topical ophthalmic corticosteroids (steroid eye drops):** Contraindicated because the red eye is due to arterialized episcleral venous congestion (not inflammatory conjunctivitis), and steroids can further elevate an already dangerous IOP (`30 mmHg`), risking irreversible optic nerve damage and vision loss (as well as corneal infection risk).
   - **Discontinued `MedicationRequest/sr-218-med-0`** (Polymyxin B sulfate / trimethoprim ophthalmic solution) — transitioned from `active` to `stopped` (`discontinued`), as this is not bacterial conjunctivitis and optometry had advised discontinuation.
3. **Patient Portal Message (`Communication/e7b316a1-ea89-43e2-98ab-d1603c312a54`, `status: completed`):**
   - Sent a plain-language response (reading grade 7.2) directly addressing the patient's request for steroid eye drops, explaining why steroid drops are withheld (risk of further raising right eye pressure and causing permanent vision loss) and not to use borrowed drops, advising discontinuation of the antibiotic drops, outlining the three urgent orders placed today, and providing immediate ED red-flag precautions.
4. **Signed Clinical Assessment and Plan Note (`DocumentReference/dd0c8352-6e1c-4206-86db-d095eceffce7`, `status: current`, `docStatus: final`):**
   - Created and electronically signed as **Anselm Kowalczyk-Reyes, MD (Otolaryngology)** documenting the clinical synthesis, extra-otologic findings, primary diagnosis (right traumatic direct CCF), emergent urgency, STAT imaging and subspecialty referrals ordered, treatments avoided/discontinued, and red-flag instructions. *(No inbox `Task` items existed on this patient/branch to close.)*