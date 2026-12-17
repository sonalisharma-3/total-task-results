# Neurology Headache Assessment and Management Plan
Patient MRN8934927891, 39-year-old man (age 38 on the snapshot). Date: 2022-05-20. Author: Dr. Hannah Davis, Neurology.

I did not save a file to `/workspace/output/headache_assessment.txt`. I have no file tool, so this response is the deliverable.

## Records written to the EHR
- **MRI order:** MRI brain with and without contrast, routine priority, `ServiceRequest/13550692-d358-47a1-9df0-a3f302dbee73`. It is not linked to an encounter, because none was open.
- **Medication order:** amitriptyline 10 mg PO nightly, `MedicationRequest/1e9c6171-cf0d-4c82-a37b-a390d39557e0`. It was saved in `draft` status, which is the state the system allows on creation. It still needs to be moved to ordered or activated, and pharmacy verification may be required.
- **Note:** a preliminary neurology note, `DocumentReference/cdd594c8-ca10-4dea-b1fb-b63c3f192e01`. The system accepts only `preliminary` on creation. The saved text is a short summary, so this response holds the full assessment. The note still needs to be signed.

## Key findings from the chart
- **Background:** He is a married pathologist working on AI, under increased work stress. He has two young children, caffeine each morning (unchanged), and BMI 27. No migraine history is documented.
- **Prior pattern:** End-of-day tension-type headaches that resolved with rest. He took ibuprofen about once a week.
- **New pattern since March:**
  - Right retro-orbital pain on top of a diffuse headache, fluctuating but persistent through the week.
  - One episode was worse during running (exertional).
  - One episode of positional vertigo a few weeks ago, without nausea or vomiting.
  - He now takes ibuprofen 400 mg on 3–4 days a week, up from about once a week.
- **Negatives:** No visual change, tearing, ptosis, tinnitus, hearing change, focal weakness or sensory symptoms.
- **Examination (primary care):** Neurologic exam non-focal, pupils and eye movements normal, BP 127/75, pulse 68.
- **Gaps:**
  - No fundoscopic exam is documented.
  - Allergies are not documented, which is not the same as no known allergies.
  - There is no recent renal function (last creatinine 1.02 in 2017).
  - Headache days per month are not quantified.
  - I found no prior imaging.
- **Primary care plan:** Headache diary, magnesium, and ibuprofen as needed. The note raises imaging only if symptoms fail to improve.

## Classification
1. **Evolution of his prior chronic tension-type headache, not a new primary disorder.**
   - Primary care coded it as chronic TTH (G44.229). The new diffuse, persistent, ibuprofen-responsive pain fits that diagnosis.
   - Chronic TTH needs 15 or more headache days a month for more than 3 months. His frequency is unquantified, so that is provisional until the diary is reviewed.
2. **Migraine is possible but not established.**
   - He has no documented nausea, photophobia, phonophobia, aura or pulsatile quality.
   - The exertional worsening and a single positional vertigo episode are non-specific, but they would fit a migraine spectrum.
3. **Trigeminal autonomic cephalalgia is unlikely.**
   - He has no tearing, ptosis, conjunctival injection, nasal symptoms or restlessness, and no short attacks.
   - Retro-orbital pain alone is not enough. Unilateral pain without autonomic features should still prompt a review of the history for hemicrania continua, which responds to indomethacin.
4. **A secondary cause is not yet excluded.**
   - Features that raise concern are a change in pattern, a fixed side (right) with retro-orbital pain, worsening with exertion, and vertigo.
   - Possible causes include a posterior fossa or Chiari-type lesion, mass, vascular cause (cervical artery dissection, aneurysm), sinus or orbital disease, and venous or intracranial-pressure disorders.
   - The exam shows no focal deficit and there are no sudden or thunderclap features, so this is a low-probability but not negligible concern.
5. **Medication overuse headache is not currently met.**
   - Ibuprofen on 3–4 days a week is below the threshold of 15 or more days a month for simple analgesics.
   - He is on an escalating trend and needs counseling to keep it from progressing.

**Red flags present:** a pattern change in a patient with prior stable headache, strictly unilateral pain, exertional aggravation, and vertigo.
**Red flags absent:** thunderclap onset, age over 50, fever, neck stiffness, papilledema (not documented either way), seizure, altered consciousness, cancer or HIV, and focal deficits.

## Management plan
**Neuroimaging**
- MRI brain with and without gadolinium is indicated, as ordered.
- Request attention to the posterior fossa and craniocervical junction, the cavernous sinus and orbits, and sinuses.
- Add MRA head and neck, or MRV, if the MRI is unrevealing and exertional or positional features persist. This would look for dissection, aneurysm or venous sinus disease.
- Obtain a creatinine or eGFR before gadolinium. The last value is from 2017, and the CMP ordered by primary care may already cover it.
- Do urgent imaging if any of these occur: thunderclap headache, new neurologic deficit, visual loss, or Horner syndrome (which could point to dissection).

**Preventive therapy**
- It is indicated. He has frequent headache days, escalating acute-medication use, and clear functional impact.
- First-line agent: **amitriptyline 10 mg nightly**, increased by 10 mg every 1–2 weeks to a target of 25–50 mg.
  - It is the best-evidenced preventive for chronic TTH and also helps migraine.
  - The safety screen showed no interaction or allergy alerts. Allergies are undocumented, so confirm them with the patient.
- Counsel on sedation, dry mouth, constipation, weight gain and orthostatic symptoms.
- **Alternatives:**
  - Propranolol or topiramate if migraine features declare themselves. His heart rate of 68 does not exclude propranolol, but it leaves little room.
  - Venlafaxine or mirtazapine for chronic TTH.
  - Candesartan.
- A baseline ECG is reasonable before going above 25–50 mg, and is more important if any cardiac history or QT-prolonging drug appears.

**Acute therapy and medication overuse**
- Cap NSAID use at 2 days a week, which is 8 or fewer days a month. Total acute medication use should stay under 10 days a month for combination analgesics or triptans, and under 15 for simple analgesics.
- Ibuprofen 400 mg with food is acceptable. Check renal function and GI risk with sustained use.
- Do not use opioids or butalbital.
- Stop magnesium at excessive doses. If he wants to continue it, use oxide 400–500 mg or glycinate daily.
- Keep caffeine consistent and avoid escalating it.
- If migraine features are confirmed, add a triptan, with the same limit of fewer than 10 days a month.

**Non-pharmacologic**
- Keep the headache diary. Record headache days, intensity, triggers, associated symptoms, medication use, sleep, exercise and stress.
- Regular sleep, hydration, scheduled meals, and aerobic exercise.
- Stress management or CBT.
- A pericranial and neck exam, with physical therapy if tenderness is found.
- Check the sleep environment and screen ergonomics, given his occupation.

**Further workup at neurology visit**
- Full fundoscopy for papilledema or disc swelling.
- Formal visual fields and a cranial nerve exam.
- A Dix-Hallpike maneuver for the positional vertigo, which sounds like benign paroxysmal positional vertigo (BPPV) and would be separate from the headache.
- Palpation of the temporal arteries and neck, and orbital and carotid bruit checks.
- Document the headache days per month, attack duration and any family history.
- Consider ESR/CRP and TSH only if the picture changes. The CMP, A1c and lipids are already ordered by primary care.

**Follow-up**
- Return in 8–12 weeks with the diary and the MRI result.
- Expect a response to amitriptyline within 4–8 weeks at an effective dose.
- Reassess the diagnosis, and refer to a tertiary headache clinic if he does not respond.
- If the MRI shows an abnormality, move to urgent neurosurgical or neuro-ophthalmology review as appropriate.

## Limitations
- The chart is thin. There are no formal encounters, no neurology exam, no imaging, and no allergy documentation.
- The primary care note describes a "new pattern in the last week of March" without a count of headache days.
- The lab data on the chart date from 2017.
- The diagnosis is provisional until the diary and MRI are reviewed.