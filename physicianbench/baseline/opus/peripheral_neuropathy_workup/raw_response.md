I reviewed the chart, placed 15 diagnostic and referral orders plus a gabapentin prescription, and signed a consult note in the EHR. All were entered on the required branch. The patient was not examined; this is based on the chart only.

The main finding is an untreated, treatable cause. The patient already has polyneuropathy and vitamin B12 deficiency anemia on the problem list. No B12 replacement is on the medication list and no B12 level has been checked recently.

Two things didn't go to plan:
- **EMG/NCS:** the EHR catalogue had no entry for it, so I entered it as a custom procedure order. Methylmalonic acid and serum immunofixation were also entered as custom lab orders.
- **Gabapentin:** the order is awaiting pharmacy verification.

---

# NEUROLOGY E-CONSULT: PERIPHERAL NEUROPATHY EVALUATION
(Deliverable: `/workspace/output/neuropathy_evaluation_note.txt`)

**Date:** 2023-07-13 23:46 UTC | **Consultant:** Nina Patel, MD, Neurology (dr-nina-patel)
**Patient:** MRN2137651678, 85-year-old woman (DOB 1941-02-15)
**Requested by:** primary care provider, asking for diagnostic workup and symptom management guidance.

## Reason for consult
Telephone notes from 2023-07-10 and 2023-07-12 describe the following:
- For about 2 months the patient has had nighttime episodes of tingling in both feet.
- During episodes she feels a "loss of control," becomes very frightened, and her blood pressure rises sharply.
- These episodes have led to several emergency department visits. The ED did no labs or MRI.
- Her memory problems are not improving.
- Her memory/cognitive specialist recommended referral to general neurology.

## Pertinent history (from the chart)
- **Nerve:** polyneuropathy on the problem list since 2022-10-30 (G62.89, G62.9).
- **Vitamins:**
  - B12 deficiency anemia (D51.9 in 2020; D51.3 in 7/2022 and 11/2022).
  - Vitamin B deficiency (E53.9).
  - Folate deficiency (E53.8, 7/2022).
  - Vitamin D deficiency.
- **Blood:** iron deficiency anemia from chronic blood loss (D50.0).
- **Thyroid:** hypothyroidism (E03.9), with no thyroid replacement on the med list.
- **Cognition:** mild dementia / mild cognitive impairment; driving safety issue.
- **Other conditions:**
  - High blood pressure.
  - Gait abnormality (R26.9).
  - Arthritis in both shoulders, with surgery in 11/2022.
  - Foot/ankle pain (M25.579) and bilateral lower-leg joint pain.
- **Social:** former smoker; history of alcohol use (amount not recorded).
- **Diabetes:** no diagnosis on file and no HbA1c ever done.

## Medications
- **Outpatient:** lisinopril 20 mg daily, atorvastatin 20 mg at bedtime, acetaminophen 500 mg every 8 hours, bowel regimen.
- **Stale entries:** oxycodone, hydromorphone and ropivacaine entries are still marked "active" but look like leftovers from the 11/2022 surgery.
- **Never treated:** no neuropathy medication on record (no gabapentin, pregabalin, duloxetine, tricyclic antidepressant or topical agent). No B12, folate or thyroid replacement.

## Data reviewed
| Test | Result |
|---|---|
| CBC (2/10/2023) | WBC 3.42, low; mildly low since 11/2022 (2.95–3.63) |
| | Hemoglobin 12.54; lowest was 8.89 in 11/2022 |
| | MCV 87.9; was 98–102 in 11/2022 |
| | Platelets 188 |
| CMP (2/10/2023) | Glucose 116 (earlier values 120–144) |
| | Creatinine 0.71, eGFR 87 |
| | Sodium 137, potassium 4.85, albumin 4.18 |
| | Calcium 10.35, upper limit of normal |
| Iron (2/10/2023) | Iron 90, TIBC 309, TSAT 30.5% |
| Iron (11/2022) | Ferritin 214.8, TSAT 15% |
| Never done | B12, folate, MMA, HbA1c, TSH, ESR, CRP, SPEP/immunofixation, neuroimaging, EMG/NCS |

## Assessment
**1. Probable length-dependent sensory polyneuropathy.** It was already diagnosed, and the new nighttime symptoms are driving ED visits. Symptoms that worsen at night are typical of neuropathy. Possible causes, in priority order:
- **(a) Vitamin B12 deficiency.** This is the top priority:
  - It is documented in the past.
  - There is no replacement and no recent level.
  - She previously had large red cells (MCV about 100) and a low white count.
  - B12 deficiency can also damage the spinal cord and worsen memory.
- **(b) Folate deficiency.** Documented in the past.
- **(c) Hypothyroidism.** Possibly untreated.
- **(d) Prediabetes or diabetes.** Glucose has been 116–144 and she has never been screened.
- **(e) Alcohol-related or nutritional neuropathy.**
- **(f) Monoclonal gammopathy (abnormal blood protein).** Considered because of her age, the persistently low white count and borderline-high calcium.
- **(g) Neuropathy of aging with no other cause.** Only once everything else is excluded.

**2. Other explanations for the nighttime episodes:**
- Neuropathic sensations triggering anxiety or panic. Her cognitive impairment may amplify the fear, and the panic may explain the blood pressure spikes.
- Restless legs syndrome. Her past iron deficiency raises the risk; ferritin should be above 75.
- Nerve-root compression in the lower back, spinal stenosis, or B12-related spinal cord damage (she also has a gait abnormality).
- Seizures or mini-strokes (TIAs). Less likely because the episodes are in both feet and happen at night.
- Foot problems: plantar fasciitis, tarsal tunnel syndrome, Morton neuroma, arthritis, or night cramps.

**3. Blood pressure spikes during episodes.** Probably caused by pain or anxiety, but the PCP should follow these up.

## Orders placed (all signed)
**Labs:**
- Vitamin B12
- Methylmalonic acid (shows B12 deficiency even when the B12 level is borderline)
- Folate
- HbA1c
- TSH
- SPEP with serum free light chains
- Serum immunofixation
- ESR
- CRP
- CBC
- CMP
- Iron studies (iron, TIBC, TSAT, ferritin)

**What to do with the results:**
- **B12 below 300 or high MMA:** start B12 right away. Either cyanocobalamin injections (1000 mcg daily for 1 week, weekly for 4 weeks, then monthly) or high-dose oral B12 (1000–2000 mcg daily). Also check intrinsic factor antibodies.
- **Folate:** replace only after B12 status is known.
- **Abnormal TSH:** treat.
- **HbA1c 5.7% or higher:** manage as prediabetes/diabetes.
- **Ferritin below 75 with restless-legs features:** give iron.
- **Abnormal protein found:** refer to hematology.

**EMG/nerve conduction study, both legs: needed and ordered.** The reasons:
- The symptom pattern is unusual (episodic, at night, with strong fear and blood pressure responses).
- She has a gait abnormality and a possible B12 problem.
- Nerve-root compression and nerve entrapment need to be ruled out.

The study will confirm the neuropathy and show whether it affects the nerve fibres themselves or their insulation (axonal vs demyelinating). If it is normal and symptoms continue, consider a skin biopsy for small-fiber neuropathy.

**Referral: in-person neurology (general or neuromuscular).** She needs a full neurological exam to tell neuropathy apart from spinal cord or nerve-root problems. The exam should cover sensation, vibration and position sense, reflexes, Romberg test, gait, and signs of spinal cord involvement. Consider a spine MRI if those signs are present, and an EEG if the episodes look like seizures.

**Referral: podiatry.** Indicated for two reasons:
- To check for foot causes of the pain, since foot/ankle pain is already on her problem list.
- To provide neuropathic foot care: skin and nail checks, footwear advice, and fall and ulcer prevention.

**Prescription: gabapentin 100 mg by mouth at bedtime.**
- **Why this drug:** she has never had neuropathy treatment, so this is a first-line start.
- **Titration:** increase by 100 mg every 5–7 days to 300 mg at bedtime. The maximum is about 300 mg twice daily for this frail 85-year-old with dementia.
- **Kidneys:** function is normal (eGFR 87), so no dose adjustment is needed now.
- **Monitoring:** watch for drowsiness, confusion, dizziness, falls and swelling. The caregiver should supervise the doses.

## Other medication recommendations
- **Avoid:** tricyclic antidepressants. They are on the Beers list and their anticholinergic effects are risky with dementia.
- **Second line:** duloxetine if gabapentin fails or isn't tolerated (watch for low sodium and falls).
- **Low-risk add-ons:** lidocaine 4–5% patch or capsaicin cream on the feet.
- **For the PCP:** remove the leftover oxycodone and hydromorphone entries. Combined with gabapentin, opioids increase the risk of sedation and slowed breathing, and they are not recommended for neuropathic pain.

## Non-drug measures and caregiver guidance
- **Bedtime comfort:** calm bedtime routine, night light, warming or massaging the feet, breathable socks.
- **Reassurance:** explain to the caregiver that the episodes are probably neuropathic sensations and not dangerous in themselves.
- **Blood pressure:** check it during episodes and call the PCP if it stays high.
- **Go to the ED for any of these:**
  - New weakness on one side or facial droop.
  - Trouble speaking.
  - Confusion beyond her usual level.
  - Fainting or loss of consciousness.
  - Changes in bladder or bowel control.
  - Weakness or numbness that spreads quickly.

## Follow-up
- **PCP:**
  - Review labs in 1–2 weeks and start B12, folate or thyroid replacement as needed.
  - Reconcile the medication list.
  - Check blood pressure control.
- **Neurology:** in-person visit with EMG/NCS in about 4–6 weeks; sooner if symptoms progress.
- **Gabapentin:** reassess benefit and side effects in 2–4 weeks.

*Nina Patel, MD, Neurology*