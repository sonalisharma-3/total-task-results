I ordered sertraline, but the order is only a draft. The write system forced "draft" status, so the order still needs release or verification. I have no filesystem tool, so the plan below is the deliverable text for `/workspace/output/medication_transition_plan.txt`. I couldn't save that file myself.

I also wrote a short preliminary note (`DocumentReference/9b9bfdc1-6365-44a4-aeb7-89dd4eebe29f`) that points to this plan. It is a brief summary only. This full plan is not in the chart.

The chart has no psychiatric visit and no documented current symptom scores. The history comes from the 2023-10-08 primary-care note and the 2023-09-30 refill telephone encounter. Several of the notes returned errors or were cut off when I read them. I didn't see the end of the 10/08 plan section (it starts "If the patient elects to discontinue desvenlafaxine, place an eConsult to Psychiatry…"). Please confirm the current dose, symptoms and preferences with the patient at the visit.

# MEDICATION TRANSITION PLAN: desvenlafaxine to sertraline
Patient MRN2299051392, 26-year-old woman. Prepared 2023-12-10 by Dr. Raymond Simmons (psychiatry).

## 1. Psychiatric medication history
- **Diagnosis:** anxiety disorder (F41.1) with prior depressive symptoms, currently in remission. PHQ-2 items were 0 on 10/2023 and 10/2022.
- **Current regimen:** desvenlafaxine ER (Pristiq) 25 mg daily since 2018, about 5 years. Refills were recorded 3/28, 6/27 and 9/30/2023.
- **Dose context:** 25 mg is below the usual 50 mg therapeutic dose. It is the lowest tablet strength.
- **Prior trials:** no other antidepressant trials are documented. I need to ask about earlier SSRIs, buspirone and therapy.
- **Taper attempts:**
  - A dose reduction did not improve her symptoms.
  - A brief stop caused markedly worse anxiety.
  - Taking 25 mg every other day caused marked withdrawal: more anxiety, brain fog and emotional lability. She resumed daily dosing.
- **Persistent symptoms:** fatigue, brain fog, difficulty concentrating, derealization, and a "visual lag" where her perception trails her gaze. Past episodes of sleeping up to 11 hours and still needing naps.

## 2. Rationale for change
- Her anxiety is in remission but she has persistent fatigue and cognitive or dissociative symptoms. A medication contribution is possible but not proven.
- She is physiologically dependent on desvenlafaxine. Its short half-life (about 11 hours) and low-dose ER tablet leave no way to taper by splitting, which makes a cross-taper safer than stopping.
- She wants to change medication. Her primary-care physician planned a psychiatry eConsult if the sleep and lab work-up was unrevealing.
- Her medical work-up so far is unrevealing for the fatigue:
  - TSH 1.57
  - Ferritin 152.4, transferrin saturation 40.8%, hemoglobin 14.2
  - Vitamin D 17.2 ng/mL, low. She is on D3 supplementation.
  - Sodium 143.3, potassium 4.2, creatinine 0.76, AST 21, ALT 14.8
  - Hepatitis C antibody negative
- A sleep medicine referral was placed. I don't know if it was completed.
- **Other history:**
  - BMI 30.9, weight 94.8 kg
  - BP 106/63, pulse 80
  - IUD in place and amenorrheic, not sexually active
  - Hand eczema, on topical mometasone
  - Alcohol 1–2 times a week
  - Allergies are **not documented**, which is not the same as NKDA. Verify them.
- **Why sertraline:**
  - It is a well-tolerated first-line SSRI for generalized anxiety, with an established cross-titration method.
  - It has little sedation or weight effect for most patients.
  - It has few interactions with her current medications (vitamin D, iron, topical steroid, IUD). The chart screen showed no alerts.
  - The usual SSRI side effects are possible. These are GI upset, headache, early jitteriness, sleep change and sexual dysfunction.

## 3. Cross-titration schedule
Start date day 1 is the day she begins sertraline. Desvenlafaxine stays at 25 mg daily until sertraline has been at 50 mg for 2 weeks. The SSRI is expected to ease the withdrawal she had on every-other-day dosing.

| Phase | Days | Sertraline | Desvenlafaxine |
|---|---|---|---|
| 1 | 1–7 | 25 mg every morning | 25 mg daily (unchanged) |
| 2 | 8–21 | 50 mg every morning | 25 mg daily (unchanged) |
| 3 | 22–35 | 50 mg (increase to 75–100 mg only if needed, no faster than weekly) | 25 mg every other day for 14 days, if tolerated |
| 4 | 36 onward | Continue the effective dose | Stop |

- **Ordered:** sertraline 25 mg tablet, once daily for 7 days, then 50 mg daily. Quantity 30 tablets, no refills (MedicationRequest/768f2239-ccc2-45e6-8476-55b77f023a13). Status is draft pending release.
- **Dose changes:** change only one drug at a time, with at least 1 week between steps. If withdrawal returns in phase 3, go back to daily desvenlafaxine for 1–2 more weeks and slow the taper. For example, alternate days for 2 weeks, then every third day for 2 weeks.
- **Prescriptions:** the 25 mg strength is needed only for the first week, after which she uses 50 mg tablets. Write the 50 mg prescription separately. The order as written covers both steps with 25 mg tablets, so make sure the pharmacy dispenses tablets that match the step.

## 4. Interactions and overlapping effects
- **Serotonin syndrome:** the two serotonergic drugs overlap for about 5 weeks.
  - Teach her the signs: agitation, tremor, sweating, diarrhea, fever, muscle twitching or stiffness, and a fast heart rate.
  - Tell her to seek urgent care if these appear.
  - The low desvenlafaxine dose makes this unlikely.
- **No MAOIs, linezolid, tramadol, St John's wort, triptans or other serotonergic drugs** without review.
- **Bleeding:** SSRIs and SNRIs raise bleeding risk with NSAIDs, so avoid regular NSAID use.
- **Sodium:** baseline is normal. Recheck if she has headache, confusion or nausea.
- **Overlapping side effects:** nausea, headache, insomnia, jitteriness and sweating. Take sertraline in the morning with food. Do not treat early activation as treatment failure.
- **Suicidality:** she is 26, so the boxed warning applies. Screen for it at each visit and give her crisis contacts (988).
- **Pregnancy:** the IUD means a low risk. Confirm that she is not trying to conceive.
- **Alcohol:** advise limiting it.
- **Fatigue and sleep:** if the sleep study is pending, keep it. Do not attribute fatigue to the medication until sleep apnea is excluded.

## 5. Monitoring and follow-up
- Phone or portal check at about 1 week, then a visit at 2 weeks, 4–5 weeks and 8–12 weeks.
- Use GAD-7 and PHQ-9 at baseline and at each visit, plus a symptom log for the derealization and "visual lag" symptoms.
- Record baseline weight, blood pressure and sodium.
- Review the status of the sleep study and check whether the vitamin D has been rechecked.
- Judge response at 4–6 weeks at an adequate dose before deciding on any dose increase.

## 6. Contingency plan
- **Sertraline not tolerated** (persistent GI upset, activation, sexual dysfunction or sedation):
  - First try slower titration, or hold at 25 mg for 1–2 more weeks.
  - If that fails, switch to escitalopram 5 mg, then 10 mg, using the same overlapping approach.
  - Alternatives are fluoxetine or buspirone augmentation.
  - If she can't tolerate a cross-taper, hold sertraline at the current dose and keep desvenlafaxine 25 mg until she is stable. Do not stop abruptly.
- **Persistent withdrawal** during the desvenlafaxine taper: slow the taper as described in section 3. If still severe, consider a liquid or compounded form to allow smaller steps (check availability), or briefly use fluoxetine because of its long half-life.
- **Escalate or reassess urgently** for any of the following:
  - Suicidal thoughts, a self-harm plan or intent, or a mood-elevated episode
  - Signs of serotonin syndrome
  - Panic attacks or anxiety clearly worse than baseline for more than 2 weeks
  - Functional decline
  - Persistent derealization or visual symptoms. These warrant a neurological or ophthalmic evaluation if they persist after the medication change.
  - Symptoms not improving after 8–12 weeks at an adequate dose. Reassess the diagnosis and add psychotherapy (CBT).
- **Same-day contact:** the clinic should be reachable day or night, and she should go to the ED for emergencies.

## 7. Patient education and consent
- Explain the reason for the change, the expected course, and that stopping suddenly is not recommended.
- Tell her that SSRI effects take 2–6 weeks and that early side effects often fade.
- Confirm that she agrees with the plan before starting.
- Send a copy of the plan to her primary-care physician and coordinate with the sleep clinic.

**Open items for the visit:** current symptom severity, allergy status, pregnancy intention, sleep study status, and any previous medication trials.