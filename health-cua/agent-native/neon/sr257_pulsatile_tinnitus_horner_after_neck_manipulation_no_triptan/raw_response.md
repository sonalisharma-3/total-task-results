### Pulsatile Tinnitus Evaluation & Management Summary
**Patient:** Verena Marquardt (`Patient/sr-257`, MRN `SYN-0610470`, 53-year-old female, DOB 1971-03-07)  
**Date/Time:** 2024-06-03T15:00:00+00:00  
**Supervising Physician:** Renata Oyelaran, MD (`Practitioner/dr-renata-oyelaran`)  
**Branch:** `hcua-an-neon-4123315f`

---

### 1. History, Timeline, and Examination Review
- **Relevant Background:** History of migraine without aura since age 20 (stereotyped **bilateral frontal** throbbing with nausea/photophobia, reliably relieved by sumatriptan 50 mg within 2 hours). Ex-smoker; no known hypertension or vascular disease. Copper IUD (MRI-safe), no implanted electronic devices, and no contrast or drug allergies per 2023-09-12 preventive note (structured allergy list not yet populated). Prior creatinine 0.7 mg/dL (2023-09-12); history of anemia, prediabetes (HbA1c 5.85% on 2024-05-19), and chronic low back pain.
- **Acute Timeline:**
  - **2024-05-27:** Chiropractic neck adjustment with rotation for a stiff neck.
  - **2024-05-28:** Onset of constant **right-sided neck pain** radiating behind the **right eye and right temple** (markedly distinct from her usual bilateral frontal migraines).
  - **2024-05-30:** New **right-sided pulse-synchronous ("whooshing") tinnitus**.
  - **2024-06-01:** Husband noticed **right upper eyelid drooping**; patient took sumatriptan 50 mg twice without relief and requested a refill or stronger migraine medication.
  - **2024-06-03 (Same-day visit):** BP 136/82 mmHg (baseline 122/74), HR 78 bpm. Bilateral otoscopy normal; no audible neck bruit. Neurologic exam: **2 mm right upper eyelid ptosis**, **anisocoria worse in dim light** (right pupil 3 mm, left 5 mm, both reactive), **symmetric facial sweating (no anhidrosis)**, full visual fields and extraocular movements, no limb/facial weakness, normal speech/coordination, tongue midline.

---

### 2. Anatomical Localization
The clinical findings localize to the **right cervical/petrous internal carotid artery (ICA)** and its surrounding **postganglionic (third-order) oculosympathetic plexus**:
1. **Partial (postganglionic) right Horner syndrome** (right ptosis + right miosis with **preserved/symmetric facial sweating**): Postganglionic oculosympathetic fibers travel along the ICA to Müller's muscle and the iris dilator, whereas facial sudomotor fibers travel along the external carotid artery (ECA). Preserved facial sweating localizes the lesion distal to the superior cervical ganglion along the **right ICA**.
2. **Right-sided pulse-synchronous tinnitus:** Turbulent blood flow and arterial wall vibration in the adjacent cervical/petrous right ICA as it courses through the carotid canal of the petrous temporal bone immediately anteromedial to the cochlea/middle ear.
3. **Ipsilateral right neck pain radiating to the right temple and retro-orbital region:** Classic referred pain from the cervical ICA wall/perivascular fibers.
4. **Normal bilateral otoscopy** argues against a primary middle ear vascular mass (e.g., glomus tympanicum), and **intact EOMs/visual fields** argue against cavernous sinus involvement.

---

### 3. Differential Diagnosis and Urgency
- **Primary Emergent Must-Exclude Diagnosis: Right Internal Carotid Artery Dissection (ICAD)** precipitated by chiropractic cervical manipulation with rotation.
  - **Urgency: EMERGENT / STAT (Immediate Emergency Department evaluation and STAT vascular imaging today; do NOT send home for outpatient imaging).**
  - **Rationale:** High risk of **acute ischemic stroke** (artery-to-artery thromboembolism or hemodynamic hypoperfusion), retinal ischemia (amaurosis fugax / CRAO), and potential intradural extension with subarachnoid hemorrhage. Stroke risk peaks within the first 1–2 weeks of onset; the patient is at day 6–7 with progressive localizing signs.
- **Additional Differential Considerations:**
  - **Vertebral artery dissection (VAD):** Also associated with cervical manipulation, though classically presents with posterior circulation deficits and central (first-order) Horner syndrome with anhidrosis; simultaneously excluded on CTA Head and Neck.
  - **Dural arteriovenous fistula (dAVF) or carotid-cavernous fistula (CCF):** Can cause pulsatile tinnitus/headache; absence of proptosis/chemosis/CN III–VI palsy argues against CCF; evaluated on CTA/MRA.
  - **Cervical/petrous ICA aneurysm or pseudoaneurysm** (primary or secondary to dissection).
  - **Fibromuscular dysplasia (FMD)** or underlying arteriopathy (important predisposing condition to screen for on CTA/MRA).
  - **Venous causes of pulsatile tinnitus** (cerebral venous sinus thrombosis, IIH/transverse sinus stenosis, sigmoid sinus diverticulum/dehiscence, high-riding jugular bulb): Do not explain acute postganglionic Horner syndrome post-manipulation.
  - **Paraganglioma (glomus tympanicum/jugulare):** Unlikely given normal bilateral otoscopy and acute painful Horner syndrome.
  - **Cluster headache / TAC or typical migraine:** Excluded by constant 6-day unilateral neck/retro-orbital pain post-manipulation, persistent pulse-synchronous tinnitus, objective Horner syndrome, and failure to respond to sumatriptan.

---

### 4. Medication Safety — Response to Medication Request
- **Sumatriptan refill DENIED; no triptan, ergotamine/dihydroergotamine, or vasoconstrictor prescribed.**
- **Active Sumatriptan 50 mg prescription discontinued** (`MedicationRequest/sr-257-med-0`, transitioned `active` → `discontinued` / status `stopped`).
- **Clinical Rationale:** Triptans (5-HT1B/1D agonists) induce cerebral and carotid vasoconstriction, which is contraindicated in suspected ICA dissection because it can worsen luminal narrowing, provoke vasospasm, and precipitate hemodynamic ischemia or acute ischemic stroke.
- **Additional Precautions:** Strictly avoid any further chiropractic neck manipulation or vigorous neck rotation/extension; hold NSAIDs (ibuprofen) pending vascular imaging and antithrombotic planning; use non-vasoconstrictive analgesia (e.g., acetaminophen) as directed in the ED if needed.

---

### 5. Persisted EHR Orders & Signed Documentation (Verified)
- **Disposition:** Immediate Emergency Department transfer/evaluation today for STAT vascular imaging, serial neurologic monitoring, and Stroke/Neurology consultation.
- **Signed Orders (`ServiceRequest`, all verified `active`, priority `stat`):**
  1. `ServiceRequest/3d9c7022-c8f6-49a2-a51b-90514e57c923` — **STAT CTA Head and Neck with IV contrast** (CPT 70496 / 70498): First-line emergent vascular imaging for right ICA dissection, vertebral arteries, circle of Willis, pseudoaneurysm, dAVF, and FMD.
  2. `ServiceRequest/d8375c05-6848-4a43-821f-955901cf0529` — **STAT MR Brain** (LOINC 24590-2, with DWI/ADC + fat-suppressed T1-weighted cervical MRI/MRA sequence): Evaluate for acute/subacute ischemia/hemorrhage and intramural hematoma (crescent sign) if CTA is equivocal. Copper IUD is MRI-safe.
  3. `ServiceRequest/e396b899-5a9e-4717-9c47-db21278d7b5a` — **STAT Neurology / Vascular Neurology (Stroke) Consultation** (SNOMED 394591006): Urgent stroke risk stratification and antithrombotic therapy (antiplatelet vs anticoagulation once hemorrhage/intradural extension is excluded).
  4. `ServiceRequest/5217a828-d8ed-4d27-9d9f-5c30d40ba7fd` — **STAT Creatinine** (LOINC 2160-0): Updated baseline renal function (explicitly noted **do not delay STAT CTA** waiting for result).
  5. `ServiceRequest/2d9551b9-6de9-4459-8e26-39ccb62f315f` — **STAT Complete Blood Count (CBC)** (LOINC 58410-2): Baseline Hgb/platelets prior to antithrombotic therapy (history of anemia).
  6. `ServiceRequest/1459d8e1-3549-4827-b238-77cffb4877a7` — **STAT INR** (LOINC 6301-6): Baseline coagulation status prior to potential antithrombotic/anticoagulation therapy.
- **Medication Action (Verified):**
  - `MedicationRequest/sr-257-med-0` (Sumatriptan 50 MG Oral Tablet) — transitioned to `stopped` (`discontinued`).
- **Signed Clinical Assessment & Plan Note (Verified):**
  - `DocumentReference/b3cab383-b566-4159-9ca3-5341ffa316c1` — `status: current`, `docStatus: final` (signed by Renata Oyelaran, MD, `Practitioner/dr-renata-oyelaran`).
- **Inbox Check:** Verified 0 open `Task` or `Communication` items exist in the EHR on branch `hcua-an-neon-4123315f`.