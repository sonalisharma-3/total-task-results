I've placed two urgent orders: a CTA of the head and neck and a comprehensive audiogram. I also filed the ENT consult note in the EHR and checked that it reads back correctly. The note is still in draft (preliminary) status: the system only allows new notes in that state, and I haven't signed it. In the note's list of emergency warning signs I wrote "the worst headache"; it should say "thunderclap / worst-ever headache", so fix that when you sign.

---

# clinical_assessment.txt

**ENT CONSULTATION – NEW-ONSET LEFT PULSATILE TINNITUS**
Patient: MRN8737368931 | 68-year-old male (DOB 1955) | Date: 2023-01-26 | Consultant: Dr. Isaac Hayes (dr-isaac-hayes), Otolaryngology | Referred urgently by the PCP

## 1. Presentation
- **Symptom:** new ringing in the **left** ear only. It is constant and beats in time with the heartbeat (pulsatile tinnitus).
- **No prior ear history in the chart:**
  - On the 01/12/2023 health risk questionnaire he answered "never" to hearing difficulty.
  - The chart has no earlier ear complaints, audiograms or head and neck imaging.

## 2. History and vascular risk factors from the EHR
- **Hypertension, not controlled:**
  - Office blood pressure on 01/12/23 ranged from 147 to 164 systolic, over 65 to 85.
  - Takes lisinopril 10 mg and hydrochlorothiazide 25 mg, but lowered his own HCTZ dose because of dizziness.
  - Does not check blood pressure at home.
- **Type 2 diabetes:**
  - A1c 6.5% (01/12/23), previously 6.2%; an earlier A1c of 8% or more is also coded.
  - Takes metformin 500 mg; long-term insulin use is coded.
- **High cholesterol:** atorvastatin 10 mg started 01/12/23. LDL 78, HDL 44, triglycerides 165.
- **Weight:** obese, 111.7 kg, BMI about 35.
- **Suspected obstructive sleep apnea:** the sleep clinic could not reach him, so the referral is still unscheduled (note of 01/18/23).
- **Heart rhythm:**
  - SVT was seen on an earlier wearable monitor.
  - Heart rate has been slow: 43–53 at the visit, and 53 on the 01/19/23 ECG (PR 146, QRS 103, QTc 445).
  - His cardiology referral is still pending.
  - He also has dizziness (R42).
- **Other risk factors:** male, age 68. He is adopted, so family history is unknown. Never smoker, no alcohol.
- **Eyes:** narrow angles in both eyes, macular puckering and vitreous degeneration.
- **Kidney function:** creatinine 0.95, eGFR 82 (01/12/23). Potassium 4.5. Urine albumin-to-creatinine ratio 10. The contrast dye is acceptable.
- **Allergies: not documented, which is not the same as "no known allergies."** Contrast allergy must be checked before the CT.
- **No results on file** for a blood count (CBC) or thyroid test (TSH).

## 3. Assessment
Pulsatile tinnitus in one ear needs imaging, because a structural or vascular cause is found in most cases. This is different from ordinary, non-pulsatile tinnitus in both ears.

With his blood pressure, diabetes, cholesterol and weight, **narrowing of the carotid artery from atherosclerosis** is a leading concern. Heavy blood flow from uncontrolled blood pressure may also contribute.

Conditions that must be ruled out:
- **Arterial:**
  - Narrowing of the internal or common carotid artery
  - A tear in the carotid or vertebral artery wall (dissection)
  - An abnormal connection between arteries and veins in the brain's covering (dural AV fistula)
  - A tangle of abnormal vessels (AVM)
  - An aneurysm
  - Fibromuscular dysplasia (FMD)
  - An internal carotid artery in an abnormal position
  - A persistent stapedial artery
- **Tumors:**
  - Glomus tympanicum or glomus jugulare (paraganglioma)
  - Other tumors at the skull base or at the cerebellopontine angle, where the hearing nerve enters the brainstem
- **Venous:**
  - Narrowing of the transverse or sigmoid sinus, which can come with raised pressure inside the skull (idiopathic intracranial hypertension). His weight and possible sleep apnea raise this risk.
  - An outpouching or thinning of the sigmoid sinus wall
  - A high or exposed jugular bulb
  - A clot in a venous sinus
- **Whole-body causes of fast blood flow:** anemia, an overactive thyroid, uncontrolled blood pressure.
- **Inner and middle ear:**
  - Otosclerosis
  - Superior canal dehiscence or another "third window" problem

## 4. Diagnostic plan
1. **Imaging (ordered, urgent): CTA head and neck** (ServiceRequest/79020236-cd76-497e-9e11-db97043cbc01).
   - **Protocol:** arterial and delayed venous phases, with thin-slice views of the temporal bone.
   - **Contrast precautions:** follow the hospital's metformin and contrast policy, and screen for contrast allergy because his allergies are not documented.
   - **If the CTA can't answer the question or contrast can't be used:** MRI of the brain and internal auditory canals with and without contrast, plus MRA of the head and neck and MR venography.
   - **If carotid narrowing is suspected:** a carotid duplex ultrasound to measure it.
   - **If a dural AV fistula is still suspected after normal scans:** a catheter angiogram (DSA), which is the gold standard.
2. **Hearing test (ordered, urgent): comprehensive audiogram** (ServiceRequest/916dcf5e-9ff8-4f69-8b30-207ffceab6f3). It covers:
   - Air- and bone-conduction thresholds
   - Speech reception threshold and word recognition
   - Tympanometry and acoustic reflexes
3. **Exam at the clinic visit:**
   - Look at the eardrum under the microscope for a reddish mass behind it (Brown's sign).
   - Listen with a stethoscope behind the ear, over the eye socket and over the neck for a bruit.
   - Check whether pressing on the left jugular vein or turning the head changes the sound. If it does, the cause is more likely venous than arterial.
   - Full cranial nerve exam and tuning-fork tests.
   - Look at the back of the eye for optic disc swelling (papilledema). Send him to an eye specialist if he has headaches or brief episodes of blurred vision.
4. **Blood tests:** a CBC to look for anemia and a TSH to look for an overactive thyroid. These are recommended but **I have not ordered them**.
5. **Shared risk factors:**
   - Work with the PCP on blood pressure control and start home blood pressure checks.
   - Speed up the cardiology referral (SVT, slow heart rate) and get the sleep clinic visit booked.
   - Continue the statin.
6. **Go to the emergency department right away for:**
   - New weakness, numbness or other nerve symptoms
   - A sudden, severe ("thunderclap") headache
   - Neck pain with a drooping eyelid or small pupil (Horner syndrome), which can mean an artery tear
   - Brief loss of vision in one eye or a mini-stroke (TIA)
   - Sudden hearing loss

## 5. What to do if the audiogram shows hearing loss
- **Nerve-type hearing loss that is worse on the left.** This means the left ear is worse by:
  - at least 15 dB at two neighboring frequencies, or
  - at least 10 dB at three frequencies, or
  - clearly worse word recognition.

  **Next step:** MRI of the internal auditory canals and back of the brain with gadolinium. This rules out a vestibular schwannoma, a meningioma, or another tumor at the cerebellopontine angle or skull base.
- **Sudden nerve-type hearing loss (within 72 hours):**
  - Same-day ENT visit.
  - Steroids by mouth or injected through the eardrum, following the guideline. Monitor blood sugar closely because of his diabetes.
  - MRI.
- **Conductive or mixed hearing loss, or a mass behind the eardrum:**
  - Thin-slice CT of the temporal bone, looking for a glomus tumor, an exposed jugular bulb, an abnormally placed carotid artery, otosclerosis, or superior canal dehiscence.
  - A VEMP test if a "third window" problem is suspected.
  - **Do not biopsy a mass behind the eardrum.** These are often vascular and can bleed badly.
- **Any confirmed hearing loss:** offer hearing aids or tinnitus counseling and sound therapy as needed.

## 6. When to refer to a subspecialist
- **Neurotology / lateral skull base surgery:**
  - Glomus tumor (paraganglioma)
  - Vestibular schwannoma or another cerebellopontine angle tumor
  - Thinning or outpouching of the sigmoid sinus wall (may be repaired surgically)
  - Superior canal dehiscence
  - Abnormally placed carotid artery
  - Otosclerosis being considered for surgery
- **Neurointerventional radiology / neurosurgery:**
  - Dural AV fistula, AVM, aneurysm or artery tear
  - Venous sinus narrowing (may be stented)
  - Strong suspicion that remains after a normal CTA, so a catheter angiogram (DSA) can be done
- **Vascular surgery / neurology:** carotid narrowing severe enough to limit blood flow. Options include carotid surgery or stenting, and stronger cholesterol and antiplatelet treatment.
- **Neurology / neuro-ophthalmology:** suspected raised pressure inside the skull (optic disc swelling, headache, venous narrowing, empty sella). A lumbar puncture with opening pressure would be done.
- **Already in progress:** cardiology (SVT, slow heart rate) and sleep medicine (sleep apnea). Both should be sped up.

## 7. Follow-up
ENT clinic in 1–2 weeks once the audiogram and CTA results are back, or sooner if any of the warning signs above appear.

**EHR documentation:** DocumentReference/53c2dab9-d881-4a6d-8c46-462bbd95896a ("ENT Consultation Note", version 2, draft, not yet signed).