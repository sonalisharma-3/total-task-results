The e-consult note is signed in the chart and three orders are active: MRI brain and internal auditory canals with and without contrast, an ENT referral, and an audiology referral. The full assessment follows; I have no file access, so this response is the deliverable for `/workspace/output/tinnitus_assessment_note.txt`.

---

# OTOLARYNGOLOGY E-CONSULT: TINNITUS EVALUATION WITH IMAGING ASSESSMENT

**Patient:** MRN7757736272, 67-year-old man
**Date:** 2023-12-25
**Consultant:** Dr. Nora Vance, Otolaryngology (dr-nora-vance)
**Basis:** chart-review e-consult; patient not examined by me.

## Referring question
Tinnitus has worsened significantly over the past 4 weeks. What diagnostic workup is appropriate before specialist evaluation?

## History (chart review)

**Tinnitus**
- High-frequency buzzing, bilateral but asymmetric (left greater than right).
- Onset after COVID-19 infection on 10/20/2022; initially mild, now continuous and intense.
- Worse over the last 4 weeks, coinciding with 6 weeks of full-time work, international travel and restarting bupropion 150 mg daily (since stopped).
- Associated with a near-dizzy sensation and reduced cognitive sharpness.
- Not documented: pulsatile quality, aural fullness, fluctuating hearing, otalgia or otorrhea, noise exposure.

**Hearing**
- Audiogram 04/20/2023: bilateral mild to moderately-severe/severe high-frequency sensorineural hearing loss.
- Hearing aids were offered and deferred. No repeat audiogram since.
- Interaural symmetry and word recognition scores are not available in the chart.

**Dizziness**
- 12/19/2023: abrupt lightheadedness, nausea and near-syncope after about a week of dizziness.
- Emergency department neurology impression was TIA versus benign vertigo; the stroke workup showed nothing acute.

**Primary care exam 12/25/2023**
- Ear canals normal; tympanic membranes slightly thickened bilaterally; hears finger rub bilaterally.
- Cranial nerves III–XII intact, normal gait and tandem, negative Romberg.
- BP 124/84, HR 88 irregularly irregular.

**Neurological and vascular history**
- Multiple chronic lacunar infarcts including the cerebellar hemispheres, chronic small vessel disease, mild cognitive impairment, essential tremor, remote trochlear nerve palsy with diplopia.
- Persistent atrial fibrillation, currently not anticoagulated: apixaban and rivaroxaban were stopped for lightheadedness, and he takes aspirin 81 mg only. Ablation is pending rescheduling.
- Rosuvastatin stopped (LDL 94). Hypertension.

**Other**
- Bilateral total hip and bilateral total knee arthroplasties. No pacemaker or defibrillator documented.
- Opioid intolerance (nausea and vomiting).
- Creatinine 0.9 mg/dL, eGFR 84 (12/20/2023).

## Prior imaging
These are known only from summaries in the primary care notes; no images or primary reports exist in this system.

| Study | Findings | Adequate for retrocochlear assessment? |
|---|---|---|
| MRI brain 04/14/2022 | Mild volume loss, minimal small vessel disease, chronic bilateral cerebellar lacunes, diminished vertebrobasilar flow voids | No |
| MRI brain without contrast 12/19/2023 (stroke protocol) | No acute infarct, hemorrhage or mass effect; atrophy, chronic small vessel change, old left cerebellar lacune; no comment on the internal auditory canals or cerebellopontine angles | No: non-contrast, no thin-section canal sequences |
| CTA head/neck with perfusion 12/19/2023 | No aneurysm, dissection, occlusion or significant stenosis; bilateral fetal-origin PCAs, diminutive basilar variant; no perfusion deficit | Adequate for arterial causes only |
| CT head without contrast 12/19/2023 | No acute findings | No |

## Assessment

1. **Chronic asymmetric (L>R) subjective tinnitus with 4-week worsening, on bilateral high-frequency sensorineural hearing loss.**
   - Most likely cochlear in origin, amplified by stress, sleep disruption and jet lag, and possibly bupropion.
   - Aspirin 81 mg is far below the ototoxic range and is an unlikely contributor.

2. **Retrocochlear pathology has not been adequately excluded.**
   - The 12/19/2023 MRI was a non-contrast stroke-protocol study with no dedicated canal or cerebellopontine angle sequences.
   - A small intracanalicular vestibular schwannoma or other lesion in that region can be missed on such a study.
   - Dedicated imaging is indicated under AAO-HNS tinnitus guideline criteria: lateralizing tinnitus, progressive symptoms, and new dizziness/near-syncope.

3. **Vascular imaging is already sufficient.**
   - The CTA of 12/19/2023 was negative.
   - No further CTA/MRA or temporal bone CT is needed unless the tinnitus proves pulsatile on direct questioning.

4. **Dizziness and near-syncope.**
   - Differential: peripheral vestibulopathy, posterior-circulation ischemia (cerebellar infarcts, atrial fibrillation off anticoagulation, diminutive basilar), bupropion effect, arrhythmia.
   - Ménière's disease is not established: no documented fluctuating low-frequency loss, aural fullness or episodic rotatory vertigo.

## Patient-specific factors for imaging
- **Renal function:** eGFR 84, so gadolinium is acceptable; a group II macrocyclic agent is preferred.
- **Joint replacements:** not a contraindication; he tolerated MRI on 12/19/2023, and the hardware is remote from the head.
- **Cardiac devices:** none documented; confirm at MRI safety screening, particularly if any device is placed before the scan.
- **Known cerebellar infarcts:** post-contrast posterior fossa imaging also helps distinguish chronic ischemic change from an enhancing lesion.

## Orders placed

1. **MRI brain and internal auditory canals with and without gadolinium** (ServiceRequest `8d03a577…`, routine).
   - The catalogue has only a generic "MR Brain" item, so the canal protocol and contrast are specified in the order's reason text. Radiology should confirm the protocol at scheduling.
   - Protocol: thin-section (≤3 mm) pre- and post-contrast T1 through the canals and cerebellopontine angles, plus a high-resolution heavily T2-weighted 3D sequence (CISS/FIESTA).
   - Compare with the MRIs of 12/19/2023 and 04/14/2022.
   - Target completion: within 2–4 weeks.

2. **Audiology referral** (ServiceRequest `679077f9…`, entered as a custom order because the catalogue has no audiology item).
   - Repeat comprehensive audiogram before the ENT visit: air and bone pure tones, speech reception threshold, word recognition, tympanometry, acoustic reflexes.
   - Compare with 04/20/2023 for interval change and asymmetry.
   - Tinnitus counseling and hearing aid evaluation with a sound-generator option.

3. **ENT / Otolaryngology referral** (ServiceRequest `278be0b7…`).
   - Otology-neurotology visit and tinnitus program, scheduled after the audiogram and MRI.
   - Otomicroscopy and tuning forks; vestibular testing (VNG) if dizziness persists.

4. **E-consult note** signed in the chart (DocumentReference `151f02a1…`).

## Recommendations to the referring physician

- **Workup before the specialist visit:** the repeat audiogram and the contrast MRI of the internal auditory canals. The December stroke MRI does not substitute for it.
- **Interim tinnitus management:**
  - Education and reassurance, sound enrichment, sleep hygiene and stress reduction.
  - CBT-based tinnitus therapy has the best evidence for bothersome tinnitus.
  - Hearing aids are first-line when tinnitus accompanies sensorineural hearing loss.
  - Do not prescribe antidepressants, anticonvulsants, anxiolytics or supplements (ginkgo, melatonin, zinc) for the tinnitus itself.
  - Screen for anxiety, depression and insomnia.
- **Medications:**
  - Aspirin 81 mg need not be stopped for tinnitus; this supersedes the earlier "avoid aspirin" advice, and antithrombotic choice should follow stroke risk.
  - Minimize as-needed ibuprofen and avoid other ototoxic drugs (high-dose salicylates, quinine, loop diuretics) where possible.
  - Agree with keeping bupropion stopped; it can cause tinnitus and dizziness.
- **Stroke prevention** (outside ENT scope but relevant to the dizziness): atrial fibrillation with prior infarcts and no anticoagulation is high risk. Support prompt cardiology/electrophysiology and neurology follow-up on anticoagulation, statin and ablation, as already planned.
- **Clarify at the next contact:** pulsatile quality, aural fullness, fluctuating hearing, true vertigo. If pulsatile, notify ENT.
- **Urgent same-day ENT or emergency evaluation if:**
  - sudden hearing loss in either ear (the steroid window is days);
  - new unilateral pulsatile tinnitus;
  - acute vertigo with focal neurological signs (diplopia, dysarthria, ataxia, facial weakness or numbness);
  - recurrent syncope or near-syncope.

## Limitations
This is a chart review only. The audiogram and imaging are known from summaries in primary care notes, not primary reports. Recommendations will be refined at the in-person ENT visit.

*Nora Vance, MD, Otolaryngology*