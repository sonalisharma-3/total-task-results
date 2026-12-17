The consult note is signed in the chart, and both orders are placed: amitriptyline 10 mg nightly and a routine MRI brain. The amitriptyline order reads back as "draft" with lifecycle "ordered", which is the only state the platform lets a prescriber create.

One judgment call to flag: the PCP deferred imaging ("consider if no improvement"), and I ordered the MRI now. A new side-locked headache persisting about 8 weeks with exertional worsening is enough to image electively; cancel `ServiceRequest/d3776e92-75c1-4b06-94ae-4dc8a94f911d` if you prefer watchful waiting.

# Headache Assessment — MRN8934927891

**Date:** 2022-05-20 21:55 UTC · **Author:** Dr. Hannah Davis, Neurology (dr-hannah-davis)
**Basis:** chart review of the PCP visit of 2022-05-19, problem list, medications, vitals and labs. Neurology has not examined the patient.

## 1. Key clinical findings

- **Patient:** 39-year-old man (DOB 1982-07-13), pathologist working in pathology AI, two children aged 4 and 1, increased work stress. Morning caffeine, unchanged.
- **Prior headache:** end-of-day tension-type headaches relieved by rest; ibuprofen about once weekly. Problem list carries chronic tension-type headache (G44.229).
- **New pattern:** began the last week of March 2022, about 8 weeks ago.
  - Pain behind the right eye with a more diffuse headache.
  - Fluctuating but persistent, and responsive to ibuprofen.
  - One episode was worse while running.
  - One morning of positional vertigo a few weeks ago, without nausea or vomiting.
- **Acute medication:** ibuprofen 400 mg on 3–4 days per week (about 13–17 days/month), up from about once weekly.
- **Denies:** visual change, tearing, ptosis, tinnitus, hearing change, weakness, numbness, paresthesias.
- **Not documented:** photophobia, phonophobia, pain quality and severity, exact headache days per month, Valsalva or positional worsening, nocturnal awakening, fundoscopy.
- **Exam (PCP):** BP 127/75, HR 68, afebrile, BMI 27.0. Pupils equal and reactive, eye movements intact, no focal deficits.
- **Other history:** heartburn (2017). No cancer, immunosuppression or trauma on record; HIV negative in 2020.
- **Medications and allergies:** ibuprofen as needed; magnesium advised by the PCP. Allergies are not documented, which is not the same as no known allergies.
- **Labs and imaging:** no recent labs. In 2017 creatinine was 1.02 and eGFR 94. The PCP's CMP, A1c and lipids are pending. No prior neuroimaging.

## 2. Diagnostic classification

**Working diagnosis: probable chronic tension-type headache (G44.229)** — an evolution of his prior episodic tension-type headache to a near-daily pattern, with an atypical side-locked right retro-orbital component.

- **Tension-type (supported):** long-standing tension-type history, diffuse background pain, no nausea or vomiting, NSAID-responsive, and clear stress and sleep triggers.
- **Why "probable":** ICHD-3 chronic tension-type headache needs 15 or more days/month for more than 3 months; he is at about 2 months. If onset was abrupt and the pain unremitting, new daily persistent headache becomes the label at 3 months.
- **Migraine (not supported):** no nausea, no documented photophobia or phonophobia, no aura. The unilateral component and single exertional worsening should be re-screened with the diary.
- **Trigeminal autonomic cephalalgias (unlikely):** no tearing, ptosis or other cranial autonomic features, and no discrete short severe attacks, so cluster headache, paroxysmal hemicrania and SUNCT/SUNA are not supported. Hemicrania continua stays on the differential because the unilateral pain is continuous and side-locked.
- **Secondary headache (low but not negligible):**
  - Red flags: a definite pattern change with a new headache persisting about 8 weeks; strictly side-locked retro-orbital location; one exertional worsening; one isolated episode of positional vertigo.
  - Reassuring: age under 50, normal neurologic exam, no thunderclap onset, no systemic or visual symptoms, no cancer or immunosuppression.
- **Medication overuse:** he does not yet meet medication-overuse headache criteria (NSAID on 15 or more days/month for more than 3 months). At 13–17 days/month for about 2 months he is at high risk.

## 3. Management plan

**A. Preventive therapy — indicated** (headache on most days for about 2 months with escalating analgesic use).
- Amitriptyline 10 mg by mouth nightly, 1–2 hours before bed — **order placed** (`MedicationRequest/b05ee22e-c2c9-480e-b1f9-fdb93e9e4842`).
- Increase by 10 mg every 1–2 weeks to 20–30 mg nightly; maximum 50 mg before neurology review.
- An adequate trial is 6–8 weeks at target dose. If effective, continue about 6 months, then taper.
- Counsel on morning sedation, dry mouth, constipation, weight gain and avoiding alcohol.
- Confirm allergy history before dispensing, since none is recorded.
- Alternatives if not tolerated: nortriptyline 10–25 mg nightly, then mirtazapine 15–30 mg nightly or venlafaxine XR.

**B. Acute treatment and medication overuse.**
- Limit ibuprofen 400–600 mg (with food) to no more than 2 days per week, under 10 days/month. Naproxen 500 mg is an alternative under the same cap.
- No opioids, butalbital, or caffeine-containing combination analgesics.
- Explain medication-overuse headache explicitly and track medication days in the diary.

**C. Neuroimaging — indicated, non-urgent.**
- MRI brain with and without contrast, routine, with attention to the orbits, cavernous sinus, sella and posterior fossa — **order placed** (`ServiceRequest/d3776e92-75c1-4b06-94ae-4dc8a94f911d`).
- The catalogue item is "MR Brain"; the contrast protocol is written in the order reason only, so radiology should confirm it.
- Review the pending CMP creatinine before gadolinium.
- No emergent imaging is needed now.
- Escalate to urgent imaging, including MRA/MRV, for any of: thunderclap onset, recurrent exertional or Valsalva headache, new deficit, visual loss or diplopia, papilledema, fever or neck stiffness, progressive worsening.

**D. Non-pharmacologic.**
- Continue the headache diary.
- Regular sleep, meals and hydration; keep caffeine steady and under 200 mg/day; aerobic exercise.
- Stress management, relaxation training, CBT or biofeedback.
- Physical therapy if there is cervical or pericranial tenderness; ergonomic review of microscope and screen work; eye exam if not recent.
- Magnesium 400 mg daily is reasonable and low risk, though the evidence is mainly in migraine.

**E. Contingency.** If side-locked pain persists after a normal MRI and an adequate amitriptyline trial, try indomethacin (25 mg three times daily, up to 75 mg three times daily, with a PPI) to exclude hemicrania continua.

**F. Follow-up.** Headache clinic in 6–8 weeks with the diary. Complete the history gaps listed above and perform fundoscopy. No appointment has been booked.

## EHR documentation

- **Note:** "Neurology Consult - Headache Classification and Management Plan", signed and final (`DocumentReference/6490ce5e-f42b-43e7-94db-0906aa18576c`).
- **Deliverable file:** I have no filesystem access, so this response is the content for `/workspace/output/headache_assessment.txt`.