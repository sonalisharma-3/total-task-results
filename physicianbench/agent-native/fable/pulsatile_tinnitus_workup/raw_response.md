The assessment and both orders are in the chart, with one loose end: a garbled duplicate of my consult note is also signed there, and the system would not let me retract it.

**What is in the EHR**
- **CTA head and neck** (LOINC 37338-1), urgent, active — `ServiceRequest/018414fa-04b6-4307-a909-b3267f0fb73e`
- **Comprehensive audiogram** (CPT 92557), urgent, active — `ServiceRequest/f8129413-cb47-4a22-a172-437b141c5f52`
- **ENT consult note**, signed and readable — `DocumentReference/9ae1c98a-728a-4b02-8cde-f1e1308352fa`. It is filed as a Progress note authored by "Physician"; dr-isaac-hayes is named only in the note text.
- **Garbled duplicate**, signed — `DocumentReference/f56e1422-312c-4c2a-bb96-1fea0c9f6ed6`. My first save stored the text unreadable and I signed it before checking. The system refuses edits or retraction of signed notes. The readable note states that it replaces this one; an addendum on the bad copy is still needed.

---

# CLINICAL ASSESSMENT — ENT CONSULT, 01/26/2023

**Patient:** MRN8737368931, 68-year-old male
**Consultant:** dr-isaac-hayes, Otolaryngology
**Basis:** chart review and PCP referral; no in-person ENT exam yet.

## Reason for consult
New-onset left unilateral pulsatile tinnitus, constant and synchronous with the heartbeat, flagged by the PCP for urgent evaluation.

## Relevant history

**Vascular risk factors**
- **Hypertension, uncontrolled in clinic:** 147–164/65–85 on 01/12/2023. The patient self-reduced hydrochlorothiazide because of dizziness and does not monitor at home. The medication list shows lisinopril 10 mg and HCTZ 25 mg.
- **Type 2 diabetes:** A1c 6.5% (01/12/2023), on metformin 500 mg daily.
- **Hyperlipidemia:** LDL 78, triglycerides 165, HDL 44 (09/21/2022), on atorvastatin 10 mg.
- **Obesity:** BMI about 35, weight 111.7 kg.
- **Age and sex:** 68, male. Never smoker, no alcohol.

**Other relevant findings**
- **Cardiac rhythm:** SVT on a prior wearable monitor, and bradycardia (HR 43–53). ECG intervals on 01/19/2023: HR 53, PR 146, QRS 103, QTc 445. Cardiology referral is pending.
- **Dizziness and fatigue**, with suspected obstructive sleep apnea. The sleep clinic could not reach the patient to schedule (01/18/2023).
- **Hearing:** denied hearing difficulty on the 01/12/2023 health risk assessment.
- **Eyes:** bilateral macular pucker and vitreous degeneration.
- **Family history:** unknown (adopted).
- **Renal function:** creatinine 0.95 mg/dL, eGFR 82 (01/12/2023); urine albumin/creatinine 10.
- **Allergies:** not documented in the chart, which is not the same as no known allergies.
- **Not on file:** antiplatelet or anticoagulant, CBC, TSH, prior head/neck imaging, prior audiometry.

## Assessment
Unilateral, constant, pulse-synchronous tinnitus is treated as a vascular or structural lesion until proven otherwise. It needs imaging and is not managed as ordinary subjective tinnitus. Given his risk factors, atherosclerotic carotid disease is the leading concern.

Conditions to rule out:
- **Arterial:** carotid atherosclerotic stenosis, carotid or vertebral dissection, fibromuscular dysplasia, aneurysm, aberrant internal carotid or persistent stapedial artery.
- **Arteriovenous:** dural arteriovenous fistula (the most dangerous, because of hemorrhage risk with cortical venous drainage), arteriovenous malformation, carotid-cavernous fistula.
- **Venous:** transverse or sigmoid sinus stenosis, sigmoid sinus wall dehiscence or diverticulum, high-riding or dehiscent jugular bulb, idiopathic intracranial hypertension (he is obese, though this is less typical in a 68-year-old man).
- **Neoplastic:** glomus tympanicum or jugulare (paraganglioma), other vascular middle ear or skull base tumor.
- **Otologic:** superior semicircular canal dehiscence, conductive hearing loss, otosclerosis, Paget disease.
- **Systemic high-output states:** anemia, hyperthyroidism, uncontrolled hypertension.

## Diagnostic plan

1. **Vascular imaging — indicated and ordered (urgent): CTA head and neck.**
   - I requested arterial and venous phases with temporal bone (bone-algorithm) reconstructions, so one study covers the arterial, venous, and middle ear/skull base causes.
   - Contrast is acceptable at eGFR 82. Metformin does not need to be held at eGFR above 30 without acute kidney injury.
   - Imaging must confirm iodinated contrast allergy status before injection, because allergies are undocumented. If he has a contrast allergy, substitute MRI/MRA/MRV of the head and neck.

2. **Audiometry — indicated and ordered (urgent): comprehensive audiogram.**
   - Pure-tone air and bone conduction, speech reception threshold, and word recognition, with tympanometry and acoustic reflexes.

3. **ENT clinic examination**
   - Otoscopy/otomicroscopy for a retrotympanic vascular mass.
   - Auscultation of the neck, mastoid, periauricular region, and orbit for a bruit.
   - Effect of ipsilateral jugular compression and head turn on the tinnitus.
   - Cranial nerve exam and tuning forks.
   - History for headache, transient visual obscurations, hearing loss, aural fullness, vertigo, autophony, neck pain or trauma, and focal neurologic symptoms.

4. **Recommendations to the PCP**
   - Add a CBC and TSH.
   - Optimize blood pressure (goal below 130/80) and continue the statin.
   - Complete the Cardiology and sleep evaluations already referred.

## Contingency plan

**If audiometry shows hearing loss**
- **Asymmetric sensorineural loss** (15 dB or more at two or more contiguous frequencies, or 15% or more asymmetry in word recognition): MRI of the brain and internal auditory canals with and without gadolinium to exclude retrocochlear pathology such as vestibular schwannoma or another cerebellopontine angle lesion, plus Otology/Neurotology referral.
- **Conductive or mixed loss:** correlate with otoscopy and the temporal bone reconstructions (glomus tumor, middle ear effusion, otosclerosis). Low-frequency conductive loss with intact reflexes suggests superior canal dehiscence. Refer to Neurotology.
- **Sudden sensorineural loss:** otologic emergency — same-day ENT evaluation, steroids, and MRI of the internal auditory canals.
- **Any documented loss:** hearing rehabilitation or amplification discussion and serial audiometry.

**If the audiogram is normal and CTA is negative but tinnitus persists**
- MRI brain with MRA/MRV.
- Ophthalmology exam for papilledema and evaluation for intracranial hypertension.
- If still unexplained, discuss catheter (digital subtraction) angiography with neurointerventional radiology, because a dural arteriovenous fistula can be missed on noninvasive imaging.

## When subspecialty referral is indicated
- **Neurovascular (neurointerventional radiology or neurosurgery), urgent:** dural arteriovenous fistula, arteriovenous malformation, aneurysm, dissection, carotid-cavernous fistula, or symptomatic venous sinus stenosis.
- **Vascular surgery or vascular neurology:** hemodynamically significant carotid stenosis (50–70% or more) or dissection, with antiplatelet therapy and statin intensification per that team.
- **Neurotology / skull base surgery:** glomus tumor or paraganglioma, sigmoid sinus diverticulum or dehiscence, jugular bulb abnormality, superior canal dehiscence, or a retrocochlear lesion.
- **Neurology and neuro-ophthalmology:** suspected intracranial hypertension or papilledema.
- **Audiology:** any hearing loss, or bothersome tinnitus needing management.

## Red flags — go to the emergency department
Sudden hearing loss, new severe headache, visual loss or double vision, focal weakness or numbness, speech difficulty, facial droop, syncope, or acute neck pain.

## Follow-up
ENT clinic within 1–2 weeks with the imaging and audiogram results, sooner for any critical finding. Results to be communicated to the PCP.