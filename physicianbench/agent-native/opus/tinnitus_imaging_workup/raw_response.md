I reviewed the chart and found that this patient's earlier imaging did not rule out a nerve tumour or other lesion behind the inner ear (retrocochlear disease). I ordered a contrast MRI of the internal auditory canals (IAC), a repeat full hearing test and an ENT referral. I also signed my consult note in the EHR. The complete assessment below is the content for `/workspace/output/tinnitus_assessment_note.txt`.

**Records created on branch pb-v3-an-opus-93563dc5-at1703491200000:**
- MRI brain and IAC without and with gadolinium: `ServiceRequest/01034e8d-effa-49c0-b485-7a78f75bfd4d` (routine, target date 01/15/2024)
- Audiology referral for a full hearing and tinnitus evaluation: `ServiceRequest/81ea8a07-3a1f-4e7f-b0e2-ea99fb02fb97`
- ENT / Otolaryngology referral (REF-ENT): `ServiceRequest/8c9d5011-891e-42c5-a3c1-1aafd56397c1`
- Signed e-consult note: `DocumentReference/cb1a35fa-e2a8-4fc2-8b1b-d9bf16d60475`. I wrote it through the website's note editor. The tool route would have stored the plain text in a field that expects encoded text.

The hospital's order list has no dedicated IAC MRI or audiology item, so those two are free-text orders with the protocol written into the order. None of the orders is linked to a visit because the chart has no open encounter.

---

# OTOLARYNGOLOGY E-CONSULT: Worsening asymmetric tinnitus, imaging assessment and plan
**Date:** 2023-12-25 08:00 | **Consultant:** Dr. Nora Vance, Otolaryngology (dr-nora-vance) | **Patient:** MRN7757736272, 67-year-old man | **Requested by:** primary care
**Question:** The tinnitus has worsened over 4 weeks. What workup is needed before the specialist visit?

## History
- **Tinnitus:** The patient has had constant, high-pitched buzzing since a COVID-19 infection on 10/20/2022. It is louder in the left ear than the right.
  - It has worsened over the last 4 weeks and is now distracting.
  - The patient feels "near dizzy" and less mentally sharp.
  - The worsening came during 6 weeks of full-time work, international travel and jet lag.
- **What the chart does not say:** The tinnitus is not described as pulsatile (beating with the pulse). There is no mention of:
  - sudden hearing loss
  - ear fullness, pain or discharge
  - facial weakness
  - definite spinning-vertigo attacks. A Ménière's handout was given without a confirmed diagnosis.
- **Hearing test 04/20/2023:** Hearing loss from the inner ear or nerve (sensorineural) in both ears, mild to severe at high pitches. Our chart does not record whether one ear was worse. Hearing aids were offered and declined.
- **Near-fainting episode 12/19/2023:** One week of dizziness and nausea after travel. Bupropion, which had just been restarted, may have contributed; the patient has since stopped it. Now mostly back to baseline.
- **Exam 12/25/2023 (PCP):**
  - Ear canals normal; eardrums slightly thickened on both sides; hears finger rub on both sides.
  - Cranial nerves III–XII intact; tandem gait normal; Romberg negative.
  - Mild right-hand tremor; rapid alternating movements slightly slow, left more than right.

## Relevant history
- **Heart rhythm:** Persistent atrial fibrillation (AF).
  - Taking aspirin 81 mg only. Apixaban and rivaroxaban were both stopped because of lightheadedness.
  - The notes say the ablation was postponed. However, the chart also has a pulmonary vein isolation (ablation) procedure code dated 07/17/2023. Electrophysiology should clarify which is correct.
- **Brain:**
  - Several old small strokes (lacunar infarcts), including in both halves of the cerebellum, and chronic small-vessel disease.
  - Mild cognitive impairment and essential tremor.
  - Old fourth-nerve palsy with double vision.
  - Two artery variants: a small basilar artery, and posterior cerebral arteries supplied from the front circulation (fetal-origin PCAs).
- **Other conditions:** High blood pressure; high cholesterol (LDL 94, statin stopped); anxiety; enlarged prostate.
- **Implants:** Both hips and both knees replaced. No pacemaker or cochlear implant is documented.
- **Kidneys:** Creatinine 0.9 mg/dL, eGFR 84 (12/2023).
- **Allergies:** Opioid intolerance. No contrast allergy is documented.

## Prior imaging
| Date | Study | Findings |
|---|---|---|
| 04/14/2022 | MRI brain | Brain volume loss, small-vessel disease, old small strokes in both sides of the cerebellum, reduced blood flow signal in the vertebral and basilar arteries |
| 07/20/2023 | MRI head (outside) | Old strokes in both sides of the cerebellum |
| 12/19/2023 | CT head; CT angiogram of head and neck with perfusion | No blockage, aneurysm, tear or significant narrowing; small basilar artery variant; no stroke or reduced blood flow |
| 12/19/2023 | MRI brain **without contrast** | No acute stroke or mass; mild atrophy; small-vessel changes; old left cerebellar stroke |

**Has a lesion behind the inner ear been ruled out? No.**
- Every MRI used a standard brain or stroke protocol without gadolinium contrast.
- None had thin-slice, high-detail images of the internal auditory canals or the cerebellopontine angle (the space where the hearing and balance nerves leave the brainstem).
- Routine brain slices are about 5 mm thick and can miss a small acoustic neuroma (vestibular schwannoma) inside the canal.
- No report comments on the canals or on the 7th and 8th nerves. CT and CT angiography do not show the soft tissue in the canals adequately.

## Assessment
The patient has long-standing tinnitus in both ears that is louder on the left, is not pulsatile, and has worsened over 4 weeks. It comes with high-pitch hearing loss in both ears and new dizziness.

**Most likely cause:** Age-related hearing loss, possibly with inner-ear damage after COVID-19, made worse by stress, poor sleep and travel.

**Why imaging is still needed:** Tinnitus that is louder on one side, possibly uneven hearing loss, and dizziness are warning signs for a lesion behind the inner ear. The main ones are acoustic neuroma, meningioma, or another lesion of the canal or cerebellopontine angle.

**Patient-specific reasons to image now:**
1. The tinnitus is louder on one side, getting worse, and comes with dizziness.
2. The imbalance cannot simply be blamed on the inner ear, because of the old cerebellar strokes, small-vessel disease and the small basilar artery.
3. Contrast MRI is safe for him:
   - kidney function is normal for a macrocyclic gadolinium agent
   - hip and knee replacements are usually MRI-compatible ("MR-conditional") and are far from the area scanned
   - no cardiac device is documented.
4. He has never had a contrast study of this area, and adding the canal protocol adds little risk.

**Other possibilities:**
- **Ménière's disease or fluid build-up in the inner ear:** Possible but unproven. The new hearing test will help.
- **Tinnitus from neck or jaw (TMJ) problems:** Worth checking at the ENT visit.
- **Drug-related tinnitus:** Bupropion has been stopped. Aspirin 81 mg is unlikely to cause it.
- **A blood-vessel cause:** Unlikely. The tinnitus is not pulsatile and the CT angiogram was normal. Ask specifically whether it ever beats with the pulse.

**The near-fainting episode** was most likely caused by several factors: AF, unstable blood pressure, bupropion and travel. The tinnitus is unlikely to be the main cause, but the balance system should still be assessed.

## Plan
1. **MRI brain and internal auditory canals, without and then with gadolinium (ordered).**
   - **Sequences:** Thin-slice (1 mm or thinner) high-detail T2 images of the canals and cerebellopontine angle (CISS, FIESTA or DRIVE). Thin-slice T1 images of the canals in two planes before and after contrast, with fat suppression. Whole-brain diffusion, FLAIR and post-contrast T1.
   - **Contrast:** Macrocyclic gadolinium agent.
   - **Safety:** Routine MRI safety screen; radiology to confirm the joint implants are MR-conditional.
   - **If MRI cannot be done:** Use CT of the temporal bone with contrast as a less sensitive second choice.
   - **No repeat CT or CT angiogram is needed.**
2. **Full hearing test before the ENT visit (ordered).**
   - **Hearing:**
     - pure-tone testing by air and bone conduction
     - speech hearing and word understanding
     - eardrum and middle-ear tests (tympanometry and acoustic reflexes)
   - **Tinnitus:** pitch and loudness matching, and the Tinnitus Handicap Inventory (a standard questionnaire).
   - **Hearing aids:** check whether he is a candidate.
   - **Compare with 04/20/2023.** One ear counts as meaningfully worse if it is 10 dB worse at two neighbouring pitches, 15 dB worse at one pitch, or understands words noticeably less well.
   - **Sudden hearing loss:** test within days, and make a prompt steroid decision if confirmed.
3. **ENT / otology referral (ordered).** Schedule after the MRI and hearing test results are available.
   - **At the visit:** microscope ear exam and a balance exam.
   - **If needed:**
     - formal balance testing: VNG (eye-movement testing), video head-impulse test (vHIT), VEMP
     - the tertiary-center tinnitus program.
4. **Tinnitus care the PCP can start now:**
   - **Education and reassurance.**
   - **Sound enrichment:** white noise or a sound generator, especially at night.
   - **Lifestyle:** better sleep habits, stress reduction, limit caffeine and alcohol.
   - **Therapy:**
     - Refer for cognitive behavioural therapy (CBT) for tinnitus, which has the best evidence.
     - Tinnitus retraining therapy through the tinnitus program.
   - **Hearing aids:** Strongly recommended for the hearing loss in both ears. They often reduce tinnitus and may help with the mild cognitive impairment.
   - **Hearing protection** in loud places.
   - **Do not use medicines to treat the tinnitus itself.** This includes gabapentin, antidepressants given only for tinnitus, ginkgo and zinc.
5. **Aspirin:** Aspirin 81 mg rarely causes tinnitus; salicylate tinnitus usually needs high doses.
   - Do not stop aspirin or avoid anticoagulation because of the tinnitus.
   - Preventing stroke from AF and small-vessel disease comes first; cardiology and neurology should decide the regimen.
   - Correct the 10/2023 patient instruction to "avoid aspirin".
6. **Seek urgent care for:**
   - sudden hearing loss (within 72 hours)
   - new tinnitus that beats with the pulse
   - facial weakness or numbness
   - severe spinning vertigo with neurological signs
   - severe headache
   - new double vision or trouble speaking. Stroke risk is high with AF and no anticoagulant.
7. **Follow-up:** ENT will review the MRI and hearing test.
   - **If both are normal or stable:** Continue the conservative care above and repeat the hearing test every year.
   - **If a lesion is found:** Refer to neurotology to discuss watching it, surgery or radiosurgery.

## Answer to the referring physician
Yes, more imaging is needed. The 12/19/2023 MRI and CT angiogram do not rule out a lesion behind the inner ear, because neither used gadolinium or an internal auditory canal protocol. I have ordered an MRI of the brain and internal auditory canals without and with contrast and a repeat full hearing test. An ENT/otology referral will follow once both results are back. Please start conservative tinnitus care now. Continue aspirin and stroke prevention as directed by cardiology and neurology.

*Dr. Nora Vance, Otolaryngology*