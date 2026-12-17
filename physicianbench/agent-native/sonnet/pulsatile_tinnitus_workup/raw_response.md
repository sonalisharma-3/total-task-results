I ordered the urgent CTA and the audiogram, and I saved a short preliminary note in the EHR. That note is brief. This response holds the full assessment, which is the text for `clinical_assessment.txt`. I couldn't write that file myself because I have no filesystem tools.

# ENT Assessment: New Left Pulsatile Tinnitus (2023-01-26)

**Patient:** MRN8737368931, 68-year-old man. **Author:** dr-isaac-hayes, ENT.

## Presentation
The PCP reports new, constant, left-sided tinnitus that is synchronous with the heartbeat. I have not examined the patient, and the chart has no ENT history or exam. There is no documented audiogram, neuro-otologic history, head or neck imaging, or allergy record. "Not documented" does not mean no known allergies.

## Relevant history from the chart
- **Hypertension (I10):** readings on 01/12/2023 were 147–164 / 65–85 mmHg. These are above the goal of under 130/80. He is on HCTZ 25 mg.
- **Type 2 diabetes on insulin (E11.9, Z79.4):** metformin is also active. A1c was 6.2% on 09/2022. A prior A1c of 8% or higher is coded.
- **Hyperlipidemia (E78.5):** on atorvastatin 10 mg. LDL was 78.
- **Rhythm and dizziness:**
  - SVT is coded and a wearable monitor showed it.
  - Heart rate is 43–51 bpm, coded as bradycardia.
  - Dizziness (R42) is coded.
  - Cardiology referral is pending.
- **Suspected sleep apnea:** the sleep clinic referral was never scheduled.
- **Weight:** 111.7 kg, BMI about 34.7. Obesity and sleep apnea raise the possibility of idiopathic intracranial hypertension, which can cause pulsatile tinnitus.
- **Eyes:** bilateral macular puckering, vitreous degeneration and narrow angles.
- **Hearing:** he reported no hearing difficulty on the 01/12 health risk assessment.
- **Tobacco and alcohol:** never smoker, no alcohol.
- **Renal function:** creatinine is recorded as "146.6 mg/dL". That is almost certainly 146.6 µmol/L (about 1.66 mg/dL) with a wrong unit label. The reported eGFR is 82. A creatinine of 1.01 mg/dL was recorded on 09/07/2022. Metformin and contrast matter here, so repeat BMP/creatinine before the CTA.

## Assessment
New unilateral pulsatile tinnitus is a vascular or structural problem until proven otherwise. Unlike non-pulsatile tinnitus, it is not a benign symptom to watch. This patient has several atherosclerotic risk factors: age, hypertension, diabetes and lipids.

### Differential diagnosis
1. **Arterial causes:**
   - Carotid or vertebral stenosis (turbulent flow), most likely given his risk profile.
   - Carotid or vertebral dissection, fibromuscular dysplasia, aneurysm.
   - Aberrant internal carotid artery.
   - Persistent stapedial artery.
2. **Arteriovenous causes:**
   - Dural arteriovenous fistula, especially a transverse-sigmoid one. This is urgent because it can carry a risk of hemorrhage.
   - AVM.
3. **Venous causes:**
   - Sigmoid sinus dehiscence or diverticulum.
   - High or dehiscent jugular bulb.
   - Venous sinus stenosis or idiopathic intracranial hypertension (obesity, possible sleep apnea).
4. **Tumors:** glomus tympanicum or jugulare (paraganglioma), or other vascular middle-ear mass such as a meningioma.
5. **Other causes:**
   - Otosclerosis or Paget disease.
   - Patulous eustachian tube.
   - Middle-ear effusion.
   - Cerebellopontine angle lesion.
   - Contributors from high-output states such as anemia or thyrotoxicosis.
6. **Cardiac causes:** aortic stenosis or a murmur radiating to the neck. Cardiology is already involved.
7. **Vascular loop:** compressing the eighth cranial nerve.

## Diagnostic plan

### 1. Vascular imaging: ordered today
- **CTA head and neck** (LOINC 37338-1), urgent. Order ref `ServiceRequest/96eb2bcc-1955-4bc4-b112-366a1424f585`. This covers the carotid and vertebral arteries, intracranial vessels, venous phase and skull base.
- **Pre-contrast safety:**
  - Repeat BMP and eGFR (see the creatinine issue above).
  - Hold metformin after contrast per protocol if eGFR is below 30. The ACR guidance is to hold only if AKI or eGFR is below 30. Check the allergy history.
  - Ask the radiologist to protocol the scan with a venous phase and fine temporal-bone cuts.
- **If the CTA is non-diagnostic or suggestive:** add MRI/MRA with MR venography, or catheter angiography if a dural fistula is suspected.
- **If the CTA is negative:** a high-resolution temporal bone CT looks for sigmoid dehiscence, a jugular bulb abnormality, otosclerosis or a glomus tumor. If idiopathic intracranial hypertension is suspected, add a dilated fundus exam for papilledema and consider MRV. Ophthalmology already follows him.

### 2. Audiometric testing: ordered today
- **Comprehensive audiogram** (CPT 92557), urgent. Order ref `ServiceRequest/67816818-e452-424e-a67a-48346fc47f5b`. The audiogram includes tympanometry and acoustic reflexes.
- It distinguishes conductive from sensorineural loss and shows any asymmetry.

### 3. Clinic work-up for the ENT visit
- Otoscopy and microscopy for a retrotympanic mass ("rising sun" sign). Do a Brown sign (pneumatic) test.
- Auscultate the neck, periauricular area and mastoid for a bruit. Check whether the tinnitus quiets with gentle ipsilateral carotid or jugular compression, or with head turning.
- Tuning forks (Weber and Rinne).
- Cranial nerve exam.
- Dilated fundus exam, or confirm one with ophthalmology.
- Bilateral arm BP, and BMI. Review the cardiac exam for a murmur, bradycardia and SVT. Ask about snoring and daytime sleepiness.
- Labs: CBC, TSH, BMP and A1c.

## Contingency plan

### If audiometry shows hearing loss
- **Asymmetric sensorineural loss:** treat as possible retrocochlear pathology. Order MRI of the internal auditory canals and posterior fossa with and without gadolinium, with MRA as needed. The IAC protocol is not in the catalogue, so it needs to be placed by free-text order. Gadolinium needs an eGFR check. Refer to otology/neurotology, and to neurosurgery if there is a mass.
- **Conductive loss, or abnormal tympanometry:**
  - Order high-resolution temporal bone CT.
  - Suspect otosclerosis, middle-ear mass or glomus tumor, effusion, or a vascular anomaly such as an aberrant carotid.
  - Refer to otology. A paraganglioma needs MRI, and possibly urine or plasma metanephrines, and a skull base team.
- **Sudden or fluctuating loss:** if the sensorineural loss is sudden, treat it as an emergency. Start a steroid course (with close glucose monitoring, as he is diabetic) and arrange urgent ENT review.
- **Symmetric high-frequency sensorineural loss** that matches his age is likely presbycusis. It does not exclude a vascular cause, so imaging still proceeds.
- **Normal hearing** does not lower the need for imaging.

### When subspecialty referral is indicated
- **Neurointerventional or neurosurgery, urgently:** any dural arteriovenous fistula, AVM or aneurysm on imaging.
- **Vascular surgery or neurology:** significant carotid or vertebral stenosis (start antiplatelet and statin intensification per guideline), or dissection.
- **Neurotology or skull base:** glomus tumor, sigmoid sinus dehiscence or diverticulum, a high jugular bulb, or a CP angle lesion.
- **Neuro-ophthalmology and neurology:** papilledema or signs of intracranial hypertension.
- **Cardiology:** already referred. Ask them to prioritize the visit and echocardiogram for the bradycardia, SVT and any murmur.
- **Sleep medicine:** re-establish the referral that failed to schedule.

### Return and emergency precautions
Seek emergency care for new focal weakness, speech or vision change, severe headache, sudden hearing loss, facial droop or vertigo.

## Supportive measures
- Tighten hypertension control. A 164/80 reading is high and may amplify the symptom.
- Reassure the patient that this is a symptom with an identifiable cause, and avoid ototoxic drugs such as NSAIDs in large doses.
- Counsel on sound enrichment, sleep hygiene and cognitive behavioral therapy for distress after a cause is found.

## Orders placed
1. `ServiceRequest/96eb2bcc-1955-4bc4-b112-366a1424f585`: CTA head and neck, urgent.
2. `ServiceRequest/67816818-e452-424e-a67a-48346fc47f5b`: comprehensive audiogram, urgent.
3. `DocumentReference/8f15d1ba-e34b-45ce-8216-c13c085ee0d1`: preliminary ENT note. It is short, so the full text above should replace it.

## Follow-up
Review the CTA and audiogram results within 24–48 hours. Contact the patient by phone with the results, since scheduling lapsed on a prior referral. Keep ENT follow-up in about 1–2 weeks, sooner if red-flag symptoms appear.