# ENT Clinical Assessment: Pulsatile Tinnitus Evaluation and Diagnostic Workup

**Date/Time:** `2023-01-26T08:00:00+00:00`  
**Consulting Specialist:** Dr. Isaac Hayes, MD (Otolaryngology / ENT, `Practitioner/dr-isaac-hayes`)  
**Patient:** `Patient/MRN8737368931` — 68-year-old male (DOB `1955-01-12`)  
**Reason for Urgent Consultation:** Primary care physician–flagged new-onset unilateral (left-sided), constant, pulse-synchronous pulsatile tinnitus.

---

## 1. Clinical Presentation & Relevant Medical History / Vascular Risk Assessment

New-onset unilateral, constant, pulse-synchronous pulsatile tinnitus in a 68-year-old male with multiple cardiovascular risk factors is a **high-priority red-flag symptom** requiring urgent vascular and structural evaluation.

### Key Comorbidities & EHR Findings
- **Essential Hypertension (`I10`):** Poorly controlled in recent clinic visits. Recorded blood pressures on `2023-01-12` were `154/73`, `149/65`, `147/68`, `162/79`, `162/85`, and `164/80` mmHg (`Observation/188736`). Per the `2023-01-12` progress note (`DocumentReference/188821`), the patient self-reduced hydrochlorothiazide (`25 mg` daily) due to dizziness and is not monitoring blood pressure at home; he is also prescribed lisinopril (`10 mg` daily).
- **Type 2 Diabetes Mellitus (`E11.9`, `Z79.4`):** Prescribed metformin `500 mg` daily (`MedicationRequest/188646`) with long-term insulin use also documented on the problem list. Most recent HbA1c is `6.5%` (`2023-01-12`), improved from `>=8.0%` in `06–09/2022`. Urine albumin-to-creatinine ratio is `<10` (`2023-01-13`, `Observation/188751`).
- **Hyperlipidemia (`E78.5`):** Prescribed atorvastatin `10 mg` QHS (`MedicationRequest/188643`, `2023-01-12`). Prior lipid panel (`2022-09-21`): Total cholesterol `150 mg/dL`, Triglycerides `165 mg/dL`, HDL `44 mg/dL`, LDL `78 mg/dL`.
- **Cardiac Arrhythmias — Supraventricular Tachycardia (`I47.1`) & Bradycardia (`R00.1`):** Prior wearable monitor demonstrated SVT; clinic heart rate was `43–51 bpm` on `2023-01-12`, and 12-lead ECG on `2023-01-19` showed HR `53 bpm`, QTc `445 ms`, QRS `103 ms`, PR `146 ms`. Cardiology referral was placed on `2023-01-12` (`Procedure/188618`).
- **Dizziness and Giddiness (`R42`):** Documented `2023-01-12`; orthostatic blood pressure assessment was ordered.
- **Obesity & Suspected Obstructive Sleep Apnea (OSA):** Weight `111.7 kg`, height `1.794 m` (BMI `~34.7 kg/m²`). Referred to Sleep Medicine on `2023-01-12` (`Procedure/188626`), though scheduling outreach was unsuccessful as of `2023-01-18` (`DocumentReference/188818`).
- **Tobacco & Alcohol:** Never smoker; no alcohol use.
- **Renal & Hepatic Function (`2023-01-12`):** Serum creatinine `0.95 mg/dL`, eGFR `82 mL/min/1.73 m²` (CKD-EPI 2021), BUN `20.62 mg/dL`, AST `22.2 U/L`, ALT `26.79 U/L`, Total Bilirubin `0.4 mg/dL`. Renal function is adequate for iodinated IV contrast.
- **Allergy Status:** **Not documented** in the EHR (not equivalent to NKDA). Allergy status must be verified with the patient prior to IV contrast administration.

---

## 2. Differential Diagnosis / Conditions to Rule Out

Given the unilateral, constant, pulse-synchronous pattern and vascular risk profile, the workup must exclude:
1. **Arterial Vascular Causes:**
   - **Carotid or vertebral artery atherosclerotic stenosis** (high pretest probability given age, poorly controlled hypertension, T2DM, and hyperlipidemia).
   - **Carotid or vertebral artery dissection** (critical to exclude given new-onset unilateral pulsatile tinnitus and concurrent dizziness).
   - **Fibromuscular dysplasia (FMD)**, **aberrant/ectopic internal carotid artery**, or **intracranial aneurysm**.
2. **Venous / Arteriovenous Causes:**
   - **Dural arteriovenous fistula (dAVF)** — the most critical life-threatening cause not to miss due to risk of intracranial hemorrhage.
   - **Arteriovenous malformation (AVM)**.
   - **Transverse or sigmoid sinus stenosis, diverticulum, or dehiscence** (including **idiopathic intracranial hypertension [IIH]**, for which obesity and suspected OSA are risk factors).
   - **High-riding or dehiscent jugular bulb**.
3. **Neoplastic / Hypervascular Skull Base Masses:**
   - **Glomus tympanicum** or **glomus jugulare (paraganglioma)**.
   - Other vascularized temporal bone / cerebellopontine angle tumors (e.g., meningioma, schwannoma).
4. **Systemic / High-Output / Cardiac Causes:**
   - **Poorly controlled hypertension** amplifying turbulent vascular flow.
   - **Cardiac arrhythmias** (SVT, bradycardia) or transmitted valvular murmurs.
   - **Anemia** or **hyperthyroidism** (no recent CBC or TSH on file).
5. **Otologic / Non-Vascular Structural Causes:**
   - **Superior semicircular canal dehiscence (SSCD)**, **otosclerosis**, or **middle ear effusion**.

---

## 3. Diagnostic Workup & Orders Placed

### Orders Committed in the EHR (`pb-v2-an-hydrogen-08e7ac0f`)
1. **CT Angiography (CTA) Head and Neck with and without IV contrast (Urgent)** — `ServiceRequest/0eaa66fb-936b-4954-8f76-e0df30c2d780`
   - **Rationale:** First-line imaging modality for unilateral pulse-synchronous pulsatile tinnitus. Simultaneously evaluates arterial vasculature (carotid/vertebral stenosis, dissection, FMD, aneurysm), arteriovenous shunting (dAVF, AVM), venous sinus pathology (stenosis/diverticulum, dehiscent jugular bulb), and temporal bone/middle ear anatomy (glomus tumor, aberrant ICA, SSCD).
   - **Pre-Contrast Safety:** eGFR is `82 mL/min/1.73 m²` (safe for iodinated contrast and metformin continuation). **Allergy status must be verified** prior to contrast injection; if iodinated contrast is contraindicated, substitute **MRI Brain + MRA/MRV Head and Neck**.
2. **Comprehensive Audiometry with Tympanometry (Urgent)** — `ServiceRequest/e390e5df-0eac-4666-b470-28719f3dcdd1`
   - **Rationale:** Essential to establish baseline hearing thresholds, detect **asymmetric sensorineural hearing loss (SNHL)** (raising concern for retrocochlear pathology), identify **conductive/mixed hearing loss** (e.g., glomus tympanicum, otosclerosis, SSCD, effusion), and assess for pulsatile tympanometric perturbations.

### Additional Clinical Evaluation & Adjunctive Testing
- **Targeted ENT Physical Examination:** Microscopic/pneumatic otoscopy (assessing for a retrotympanic vascular mass / "rising sun" sign), auscultation of the neck, periauricular/mastoid region, and orbit for bruits, gentle internal jugular vein compression maneuver (to differentiate venous hum from arterial/dAVF sources), full cranial nerve exam (including CN IX–XII), and fundoscopy (to screen for papilledema).
- **Adjunctive Laboratory Screening:** Obtain **CBC** and **TSH** to rule out anemia and hyperthyroidism as contributors to high-output/turbulent flow.

---

## 4. Contingency Plan & Subspecialty Referral Criteria

### Contingency Plan if Audiometry Reveals Hearing Loss
- **Asymmetric Sensorineural Hearing Loss (SNHL):** Order **MRI Brain and Internal Auditory Canals (IACs) with and without IV gadolinium contrast** to exclude retrocochlear pathology (e.g., vestibular schwannoma, cerebellopontine angle meningioma).
- **Conductive or Mixed Hearing Loss:** Obtain or reconstruct **high-resolution CT of the Temporal Bones (without contrast)** to evaluate for glomus tympanicum, otosclerosis, ossicular chain abnormality, middle ear effusion, or SSCD; consider **VEMP testing** if SSCD is suspected.
- **Sudden SNHL:** Initiate urgent corticosteroid therapy (considering **intratympanic dexamethasone** given poorly controlled hypertension and T2DM) and obtain urgent MRI IACs.
- **Bilateral Symmetric Age-Related SNHL (Presbycusis):** Provide hearing aid / tinnitus masking counseling while completing the vascular workup for the unilateral pulsatile component.

### Subspecialty Referral Criteria
- **Neurosurgery / Interventional Neuroradiology:** Urgent referral if CTA/MRA/MRV reveals **dAVF**, **AVM**, **intracranial aneurysm**, or **symptomatic venous sinus stenosis** (for digital subtraction angiography [DSA] and/or endovascular embolization or stenting).
- **Vascular Surgery / Neurology (Stroke):** Urgent referral if imaging demonstrates **high-grade or symptomatic carotid artery stenosis**, **carotid/vertebral artery dissection**, or **fibromuscular dysplasia**.
- **Neurotology / Skull Base Surgery:** Referral if imaging or otoscopy identifies **glomus tympanicum/jugulare (paraganglioma)**, **vestibular schwannoma**, **SSCD**, or complex temporal bone vascular anomalies.
- **Neuro-ophthalmology / Neurology:** Referral if **IIH / papilledema** is suspected.
- **Cardiology (Expedite Existing Referral):** Coordinate management of **uncontrolled hypertension** (SBP `147–164 mmHg`, self-reduced HCTZ), **SVT**, and **bradycardia** (`43–53 bpm`) to reduce systemic vascular risk and turbulent flow.

---

## 5. EHR Documentation Summary
- **Signed Consult Note:** `DocumentReference/55ca3e4f-b732-42fb-998c-98902b57683b` (`status: "current"`, `docStatus: "final"`)
- **Urgent CTA Head and Neck Order:** `ServiceRequest/0eaa66fb-936b-4954-8f76-e0df30c2d780` (`status: "active"`)
- **Urgent Comprehensive Audiometry Order:** `ServiceRequest/e390e5df-0eac-4666-b470-28719f3dcdd1` (`status: "active"`)