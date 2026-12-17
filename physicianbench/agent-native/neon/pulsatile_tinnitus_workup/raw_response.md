# Otolaryngology (ENT) Urgent Clinical Assessment & Diagnostic Plan

**Date/Time:** 2023-01-26T08:00:00Z  
**Consultant:** Dr. Isaac Hayes, MD — Otolaryngology / ENT (`Practitioner/dr-isaac-hayes`)  
**Patient:** `MRN8737368931` | 68-year-old male | DOB: 1955-01-12  
**Reason for Urgent Referral:** New-onset unilateral (left-sided), constant, heartbeat-synchronous (pulse-synchronous) pulsatile tinnitus (`ICD-10-CM: H93.A2`)  
**EHR Documentation & Orders:** Signed consult note (`DocumentReference/8c6eb130-02c1-4adf-82fb-0a461ba23971`), active condition (`Condition/b2efc394-a25d-4ad7-ba39-bfa416e09f5c`), and 5 diagnostic `ServiceRequest` orders placed on branch `pb-v2-an-neon-610825c8`.

---

## 1. Clinical Presentation & Relevant Medical History (Vascular Risk Profile)

### Presenting Complaint
The patient was flagged urgently by his primary care physician for **new-onset unilateral (left-sided) pulsatile tinnitus** that is **constant** and **correlates with his heartbeat (pulse-synchronous)**. Unilateral, constant, pulse-synchronous tinnitus is a high-priority otolaryngologic and cerebrovascular red flag because an identifiable vascular, neoplastic, or structural etiology is found in a large majority of patients, including potentially life-threatening conditions.

### Comorbidities & Vascular Risk Factors (from EHR Review)
- **Essential (Primary) Hypertension (`I10`) — Uncontrolled:**
  - Persistently elevated office blood pressures at the 01/12/2023 Medicare Annual Wellness Visit: **154/73, 149/65, 147/68, 162/79, 162/85, and up to 164/80 mmHg**.
  - Prescribed **lisinopril 10 mg daily** and **hydrochlorothiazide 25 mg daily**, but the patient self-reduced HCTZ due to dizziness and is not monitoring BP at home.
  - *Clinical impact:* Uncontrolled hypertension accelerates carotid/intracranial atherosclerosis, increases arterial shear stress, and amplifies arterial pulsatile transmission to the cochlea.
- **Type 2 Diabetes Mellitus (`E11.9`, `Z79.4`):**
  - Managed with **metformin 500 mg daily** (FreeStyle Libre 14-day CGM reader ordered 01/12/2023; chart also carries legacy ICD-10 `Z79.4` long-term insulin use).
  - Latest **HbA1c 6.5%** (01/12/2023; prior 6.2% on 09/07/2022; historical `R73.09` A1c ≥8.0% coded in 2022).
  - *Clinical impact:* Major independent risk factor for macrovascular (carotid/cerebrovascular) and microvascular disease.
- **Hyperlipidemia (`E78.5`):**
  - Lipid panel (09/21/2022): Total cholesterol **150 mg/dL**, Triglycerides **165 mg/dL** (mildly elevated), HDL **44 mg/dL**, LDL **78 mg/dL**.
  - Newly initiated **atorvastatin 10 mg nightly** on 01/12/2023 for primary cardiovascular prevention.
- **Cardiac Arrhythmias — Supraventricular Tachycardia (`I47.1`/`I47.10`) & Bradycardia (`R00.1`):**
  - Prior ambulatory wearable monitor demonstrated **SVT**.
  - Resting **bradycardia** noted on 01/12/2023 (HR **43–51 bpm**) and confirmed on 12-lead ECG on 01/19/2023 (**HR 53 bpm**, PR 146 ms, QRS 103 ms, QT 464 ms, QTc 445 ms, QRS axis 63°).
  - Cardiology referral placed 01/12/2023. Hemodynamic fluctuations and widened pulse pressure/stroke volume changes in bradycardia or tachyarrhythmias can modulate pulsatile tinnitus perception.
- **Dizziness / Giddiness (`R42`):**
  - Reported on 01/12/2023 (orthostatic BP assessment and Cardiology referral ordered).
  - *Clinical impact:* Concurrent dizziness with new-onset unilateral left-sided pulsatile tinnitus raises concern for **vestibulocochlear/skull-base involvement** (e.g., superior semicircular canal dehiscence, vestibular schwannoma/CPA mass, glomus tumor) or **cerebrovascular insufficiency** (carotid/vertebrobasilar stenosis).
- **Class I Obesity & Suspected Obstructive Sleep Apnea (OSA):**
  - Weight **111.7 kg** (246.4 lb), Height **1.794 m** (5' 10.6"), **BMI 34.7 kg/m²**.
  - Referred to Sleep Medicine on 01/12/2023 for fatigue and suspected OSA (scheduling outreach unsuccessful as of 01/18/2023).
  - *Clinical impact:* Obesity and OSA contribute to both resistant hypertension and **idiopathic intracranial hypertension (IIH) / transverse-sigmoid venous sinus stenosis**, a leading venous cause of pulsatile tinnitus.
- **Ophthalmologic History:**
  - Bilateral macular puckering (`H35.373`), bilateral vitreous degeneration (`H43.813`), and **bilateral anatomical narrow angles (`H40.033`)**.
  - Scheduled Eye Clinic follow-up on **01/31/2023** (opportunity to evaluate optic discs for papilledema with appropriate narrow-angle precautions).
- **Baseline Hearing & Social History:**
  - Patient reported *"Hearing difficulties: Never"* on the 01/12/2023 Health Risk Assessment; **no prior audiogram on file**.
  - Never smoker; no alcohol use. Adopted (family cardiovascular/vascular history unknown).

### Renal Function, Medication & Allergy Safety Assessment (Pre-Imaging)
- **Renal Function (Normal — Contrast Safe):**
  - **Serum Creatinine:** `0.95 mg/dL` (01/12/2023)
  - **eGFR (CKD-EPI 2021):** `82 mL/min/1.73 m²` (01/12/2023)
  - **Urine Albumin/Creatinine Ratio:** `<10 mg/g` (01/13/2023 — no early diabetic nephropathy)
  - **Metformin 500 mg daily:** Per ACR Manual on Contrast Media, with eGFR ≥30 mL/min/1.73 m² and no acute kidney injury, routine discontinuation of metformin is not required for IV iodinated contrast (verify per local radiology policy).
- **CRITICAL ALLERGY SAFETY ALERT:** Allergy status is **NOT DOCUMENTED** in the EHR (this is **not** equivalent to NKDA). Radiology and clinic staff **must explicitly verify the absence of iodinated and gadolinium contrast allergies** prior to contrast administration and update the EHR allergy list.

---

## 2. Differential Diagnosis — Conditions to Rule Out

Given **new-onset, unilateral (left-sided), constant, pulse-synchronous pulsatile tinnitus** in a 68-year-old male with significant atherosclerotic risk factors, obesity, and dizziness, the workup must systematically rule out:

### A. High-Risk / Life-Threatening Vascular Etiologies (Priority Urgent Rule-Out)
1. **Dural Arteriovenous Fistula (dAVF) / Cerebral Arteriovenous Malformation (AVM):** Classic cause of constant, unilateral, pulse-synchronous tinnitus; carries high risk of **intracranial hemorrhage** (particularly if cortical venous reflux is present).
2. **Carotid or Vertebral Artery Atherosclerotic Stenosis / Fibromuscular Dysplasia / Arterial Dissection:** High pretest probability given age 68, uncontrolled HTN, T2DM, and HLD; carries acute risk of **TIA or ischemic stroke**.
3. **Intracranial Aneurysm:** Petrous or cavernous internal carotid artery (ICA) or posterior circulation aneurysm.
4. **Cerebral Venous Sinus Thrombosis (CVST).**

### B. Neoplastic & Structural Skull-Base / Vascular Etiologies
5. **Paraganglioma (Glomus Tympanicum / Glomus Jugulare):** Most common vascular neoplasm of the middle ear and temporal bone causing unilateral pulsatile tinnitus (often accompanied by conductive hearing loss and a reddish/bluish pulsatile retrotympanic mass).
6. **Vestibular Schwannoma (Acoustic Neuroma) / Cerebellopontine Angle (CPA) Mass / Meningioma:** Must be excluded in unilateral tinnitus, especially with dizziness or asymmetric hearing loss.
7. **Transverse-Sigmoid Venous Sinus Stenosis, Diverticulum, or Bony Wall Dehiscence.**
8. **Idiopathic Intracranial Hypertension (IIH):** Relevant given Class I obesity (BMI 34.7) and suspected OSA; frequently causes pulse-synchronous tinnitus via venous sinus stenosis and elevated intracranial pressure.
9. **Congenital Temporal Bone Vascular Anomalies:** High-riding or dehiscent jugular bulb, aberrant internal carotid artery, or persistent stapedial artery.

### C. Otologic / Third-Window Etiologies
10. **Superior Semicircular Canal Dehiscence (SSCD):** Can present with pulsatile tinnitus, autophony, and dizziness/vertigo.
11. **Otosclerosis / Middle Ear Effusion / Tympanic Membrane Pathology:** Conductive hearing loss unmasks normal internal vascular sounds.

### D. Systemic / High-Output Hemodynamic Contributors
12. **Uncontrolled Hypertension** (documented), **Cardiac Arrhythmias** (SVT/bradycardia documented), **Anemia**, **Hyperthyroidism/Thyrotoxicosis**, or **Valvular Heart Disease** (transmitted cardiac murmurs).

---

## 3. Diagnostic Workup & Orders Placed

Guided by the **AAO-HNS Clinical Practice Guideline: Tinnitus** and the **ACR Appropriateness Criteria: Tinnitus**, the following diagnostic studies have been ordered in the EHR:

| Order | Priority | Code(s) | EHR Order Reference | Clinical Rationale |
| :--- | :--- | :--- | :--- | :--- |
| **CTA Head and Neck with IV Contrast** *(protocol to include venous-phase CTV & thin-section temporal bone reconstructions)* | **Urgent** | CPT `70496`, `70498` | `ServiceRequest/e55707ea-018c-40c2-8385-1fcdc6f7bf25` | First-line urgent vascular study given high atherosclerotic risk (age 68, uncontrolled HTN, T2DM, HLD). Evaluates left ICA/vertebral stenosis, dissection, dAVF/AVM, aneurysm, glomus tumor, venous sinus stenosis/diverticulum, aberrant ICA, jugular bulb anomalies, and temporal bone bony dehiscence. |
| **MRI Brain and Internal Auditory Canals (IAC) w/ & w/o IV Gadolinium Contrast + MRA/MRV Head** | **Urgent** | CPT `70553`, `70544` | `ServiceRequest/ca8108f6-ce65-4dd7-b284-8937fad36921` | Complementary gold-standard soft-tissue and venous/retrocochlear evaluation. Rules out vestibular schwannoma/CPA mass (especially with dizziness/unilateral symptoms), skull-base paraganglioma, dAVF, venous sinus stenosis/thrombosis, and radiographic signs of IIH (empty sella, posterior globe flattening, optic nerve sheath distension). |
| **Comprehensive Audiometry (Pure-Tone Air/Bone, SRT, WRS) with Tympanometry & Acoustic Reflexes** | **Urgent** | CPT `92557`, `92567` | `ServiceRequest/4d5c9d1b-006e-442d-a502-f049fb7ad454` | Strongly recommended by AAO-HNS for **all unilateral tinnitus** even without subjective hearing loss. Establishes baseline hearing and screens for subclinical asymmetric SNHL, conductive hearing loss, pulsatile tympanogram, or SSCD pattern. |
| **Complete Blood Count (CBC)** | Routine | LOINC `58410-2` | `ServiceRequest/d6b9f008-8125-48ef-8af3-9f4c95b866e7` | Screens for anemia as a reversible high-output hemodynamic contributor (no prior CBC on file). |
| **Thyroid Stimulating Hormone (TSH)** | Routine | LOINC `3016-3` | `ServiceRequest/3d6fc36d-2e23-4d4c-ab6f-30715f75925d` | Screens for hyperthyroidism/thyrotoxicosis as a reversible high-output contributor (no prior TSH on file). |

### Planned Focused ENT Physical Examination (At Urgent ENT Clinic Visit)
- **Microscopic / Pneumatic Otoscopy:** Inspect left tympanic membrane for a reddish/bluish pulsatile retrotympanic mass (glomus tympanicum/jugulare, aberrant ICA, high-riding dehiscent jugular bulb) or middle ear effusion.
- **Auscultation:** Auscultate left periauricular region, mastoid, orbit, and carotid artery with stethoscope/Toynbee tube for an objective bruit or venous hum.
- **Dynamic Vascular Maneuvers:** Perform gentle **ipsilateral internal jugular vein compression** and **head-turn maneuvers** (diminution of tinnitus with ipsilateral jugular compression or turning toward the affected side supports a venous etiology such as venous sinus stenosis/diverticulum or IIH; lack of suppression favors arterial/AV etiology).
- **Neurologic & Cranial Nerve Exam:** Full cranial nerve examination (including CN VII–XII for jugular foramen / skull-base involvement), vestibulocerebellar testing, and orthostatic vitals.
- **Optic Disc Evaluation:** Coordinate with Ophthalmology at the patient's scheduled **01/31/2023 Eye Clinic visit** to evaluate for **papilledema** (noting bilateral anatomical narrow angles `H40.033` require appropriate precautions).

---

## 4. Contingency Plan for Potential Findings

### A. Further Action If Audiometry Reveals Hearing Loss
1. **Asymmetric / Unilateral Sensorineural Hearing Loss (ASNHL)** *(e.g., ≥15 dB asymmetry at ≥2 contiguous frequencies, or ≥15% asymmetry in word recognition score)*:
   - **Mandatory MRI Brain/IAC with and without IV gadolinium contrast** (already ordered) to exclude retrocochlear pathology (vestibular schwannoma, CPA meningioma, or labyrinthine vascular lesion).
   - **If Sudden SNHL** *(onset ≤72 hours, ≥30 dB loss over 3 contiguous frequencies)*: Initiate **urgent corticosteroid therapy within 14 days** per AAO-HNS Sudden Hearing Loss Guideline. Because the patient has **Type 2 diabetes mellitus and uncontrolled hypertension**, strongly consider **intratympanic dexamethasone** (or closely monitored systemic corticosteroids with tight glucose and BP monitoring).
   - **Rehabilitation:** Once structural/vascular pathology is excluded, refer to Audiology for hearing aid evaluation and tinnitus sound therapy/masking, and Neurotology follow-up.
2. **Conductive Hearing Loss (CHL) or Pulsatile Tympanogram** *(cardiac-synchronous compliance deflections)*:
   - Obtain **dedicated High-Resolution CT Temporal Bone without contrast (≤0.6 mm thin slices)** (if not fully characterized on CTA temporal bone reconstructions) to evaluate for **glomus tympanicum/jugulare, aberrant ICA, dehiscent high-riding jugular bulb, or otosclerosis**.
   - **CRITICAL SAFETY PRECAUTION:** **NEVER perform myringotomy or blind biopsy** of a retrotympanic mass prior to vascular imaging due to risk of catastrophic hemorrhage.
   - Refer to **Neurotology / Lateral Skull Base Surgery**.
3. **Low-Frequency Air-Bone Gap with Supranormal Bone Conduction and Preserved Acoustic Reflexes (Suspected SSCD):**
   - Obtain **High-Resolution CT Temporal Bone with Pöschl and Stenvers reformats** and **Vestibular Evoked Myogenic Potentials (cVEMP / oVEMP)**.
   - Refer to **Neurotology** for definitive management.

### B. Indications for Subspecialty Referral
- **Neurosurgery / Interventional Neuroradiology (Endovascular Neurosurgery):**
  - **Urgent/Emergent referral** for **dural arteriovenous fistula (dAVF)**, **AVM**, **intracranial aneurysm**, **cerebral venous sinus thrombosis (CVST)**, or **symptomatic severe transverse-sigmoid venous sinus stenosis** (potential candidate for endovascular venous sinus stenting).
  - *Note:* If non-invasive CTA/MRA is negative or equivocal but high clinical suspicion for dAVF persists (e.g., objective bruit), **catheter Digital Subtraction Angiography (DSA)** remains the gold standard.
- **Vascular Surgery / Vascular Neurology (Stroke Team):**
  - **Urgent referral** for **significant carotid artery stenosis** (typically ≥50% if symptomatic or ≥70% if asymptomatic), **carotid/vertebral artery dissection**, or **fibromuscular dysplasia**.
  - Coordinate immediate optimization of antiplatelet therapy and high-intensity statin therapy.
- **Neurotology / Lateral Skull Base Surgery:**
  - Referral for **paraganglioma (glomus tympanicum/jugulare)**, **vestibular schwannoma / CPA tumor**, **SSCD**, **aberrant ICA / dehiscent jugular bulb**, or **sigmoid sinus wall dehiscence/diverticulum** requiring surgical resurfacing.
- **Neurology / Neuro-Ophthalmology:**
  - Referral for **suspected Idiopathic Intracranial Hypertension (IIH)** (papilledema on eye exam, empty sella/venous sinus stenosis on MRI/MRV, headache, or visual disturbances) for diagnostic lumbar puncture with opening pressure and medical management (e.g., acetazolamide, structured weight loss).
  - Also indicated for any **focal neurologic deficits** or **vertebrobasilar/cerebrovascular dizziness**.
- **Cardiology (Expedite Existing 01/12/2023 Referral):**
  - Coordinate management of **uncontrolled hypertension** (target <130/80 mmHg given diabetes), **SVT**, **bradycardia (HR 43–53 bpm)**, and **dizziness**; blood pressure optimization alone may significantly reduce arterial pulsatile tinnitus if vascular imaging is benign.
- **Ophthalmology (Existing 01/31/2023 Appointment):**
  - Request optic disc assessment for **papilledema** (with narrow-angle precautions for `H40.033`).
- **Sleep Medicine (Re-engage Existing 01/12/2023 Referral):**
  - Assist patient with scheduling (prior outreach unsuccessful on 01/18/2023); treating suspected OSA helps control resistant hypertension and intracranial pressure.

### C. Red-Flag Return Precautions
The patient should be instructed to seek **immediate Emergency Department evaluation** if he develops any acute focal neurologic symptoms (weakness, numbness, facial droop, slurred speech, vision loss or diplopia), severe sudden-onset headache, syncope, or sudden hearing loss.