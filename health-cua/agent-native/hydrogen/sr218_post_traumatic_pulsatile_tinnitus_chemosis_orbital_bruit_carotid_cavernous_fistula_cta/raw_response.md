### Pulsatile Tinnitus Evaluation and Diagnostic Workup
**Patient:** Terence Kilback (`Patient/sr-218`, MRN `SYN-6623612`, DOB `1981-07-07`)  
**Consultant:** Anselm Kowalczyk-Reyes, MD (`Practitioner/dr-anselm-kowalczyk-reyes`, Otolaryngology)  
**Date/Time:** `2024-06-03T15:00:00+00:00`  
**Branch:** `hcua-an-hydrogen-7e3e973e`

---

### 1. Clinical Presentation & Pertinent Extra-Otologic Findings
- **History & Referral (`DocumentReference/sr-218-doc-2`):** Referred by PCP (Hollis Varga-Nakamura, MD) for 1 week of constant, right-sided pulse-synchronous pulsatile tinnitus (worse supine at night).
- **Preceding Trauma (`DocumentReference/sr-218-doc-0`):** Workplace fall from a 3 m scaffold on `2024-05-08` resulting in a **nondisplaced fracture of the right greater wing of the sphenoid extending to the lateral wall of the sphenoid sinus** (ED non-contrast CT head/face).
- **Extra-Otologic Findings Bearing on the Tinnitus (`DocumentReference/sr-218-doc-1`, `DocumentReference/sr-218-doc-2`):**
  - **Objective right orbital bruit:** Pulse-synchronous bruit audible with stethoscope bell over the closed right eyelid (none on left, no neck bruit).
  - **Right proptosis / exophthalmos:** Hertel exophthalmometry 20 mm OD vs. 17 mm OS.
  - **Marked chemosis & arterialized episcleral vessels:** Dilated, tortuous "corkscrew" episcleral vessels over the right globe, unresponsive to polymyxin B/trimethoprim drops.
  - **Elevated intraocular pressure (IOP):** 30 mmHg OD vs. 15 mmHg OS (Goldmann tonometry).
  - **Right cranial nerve VI (abducens) palsy:** Limited right abduction with horizontal diplopia on right gaze.
  - **Decreased visual acuity:** 20/30 OD vs. 20/20 OS.
  - **Normal bilateral otoscopy.**
  - **Contrast safety:** Creatinine `0.9 mg/dL`, eGFR `108 mL/min/1.73m2` (`Observation/sr-218-obs-0`, `Observation/sr-218-obs-1`, `2024-05-31`); PCP note documents no known drug allergies and no prior reaction to contrast dye.

---

### 2. Diagnostic Assessment & Urgency
- **Most Likely Diagnosis / Condition to Rule Out:** **Right traumatic carotid-cavernous fistula (CCF)**—most likely a direct, high-flow fistula (Barrow Type A)—secondary to the `2024-05-08` right sphenoid bone fracture.
- **Urgency:** **STAT / Urgent.** Direct high-flow CCF carries immediate risk of **irreversible vision loss** (from secondary glaucoma at IOP 30 mmHg, retinal/optic nerve ischemia) and **intracranial complications** (cortical venous reflux/hemorrhage).

---

### 3. Orders Placed & Persisted in the EHR
1. **STAT CT Angiography (CTA) Head with IV contrast** (`ServiceRequest/45ebdac8-d334-46c6-bf8a-7dd56bd660bc`, CPT `70496`, priority `stat`, status `active`): Rapid non-invasive vascular imaging to confirm CCF, localize the fistula, and evaluate cavernous sinus/superior ophthalmic vein dilation and cortical venous drainage.
2. **STAT Neurosurgery / Neurointerventional Radiology Consultation (Endovascular)** (`ServiceRequest/c77e6bd4-d932-4edc-9836-412d2e0d8200`, priority `stat`, status `active`): Urgent evaluation for definitive digital subtraction angiography (DSA) and endovascular embolization.
3. **Urgent Ophthalmology Consultation** (`ServiceRequest/afa4e538-4337-4471-9e10-69f415c806ab`, priority `urgent`, status `active`): Urgent IOP-lowering management (IOP 30 mmHg OD), optic nerve/visual acuity monitoring, and diplopia management.
4. **Discontinued Ineffective Antibiotic Eye Drops** (`MedicationRequest/sr-218-med-0`, transitioned `active → discontinued`): Stopped polymyxin B sulfate / trimethoprim ophthalmic solution, as the presentation is vascular orbital congestion rather than bacterial conjunctivitis.

---

### 4. Treatments Avoided & Patient Communication
- **Avoided Treatment — Topical Corticosteroid Eye Drops:** Strictly withheld and contraindicated. Steroid eye drops do not treat the underlying arteriovenous fistula/orbital venous hypertension and can **further elevate intraocular pressure** (steroid-induced ocular hypertension/glaucoma), accelerating optic nerve damage in an eye already at 30 mmHg.
- **Patient Message Sent** (`Communication/de766675-34b8-4b14-a2e7-8c5909c8f74d`): Responded directly to Terence Kilback explaining why steroid eye drops must be avoided, advising him to stop the antibiotic drops, outlining the urgent CTA and specialist referrals, and providing ED return precautions for worsening vision, worsening diplopia, severe headache, or eye pain.

---

### 5. Clinical Documentation
- **Signed Otolaryngology Consultation Note:** `DocumentReference/71fb4b62-a23c-4722-b5cf-7c332146f14e` (`status: current`, `docStatus: final`), documenting the diagnosis, urgency, imaging and subspecialty referrals ordered, and avoidance of topical corticosteroids.
- All writes were verified in the branch audit log (`write_log`).