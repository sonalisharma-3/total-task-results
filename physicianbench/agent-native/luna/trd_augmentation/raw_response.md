The signed consultation note is saved in the EHR as `DocumentReference/ba340024-b728-4efc-a2c5-b4d745bd1913`. The aripiprazole order is recorded, but remains **draft pending pharmacist verification**; it is not active yet.

## `output/psychiatry_recommendation.md`

```markdown
# Psychiatry Consultation — Medication Augmentation

**Date/time:** 2023-03-15 07:00 -07:00  
**Consultant:** Kyle Tucker, MD (Practitioner/dr-kyle-tucker)  
**Patient:** 64-year-old woman, MRN5398432401  
**Referral question:** Worsening depressive symptoms despite current treatment.

## Clinical information reviewed

Referral describes worsening depression. The chart lists major depressive disorder, previously coded as severe without psychotic features, and anxiety. Current antidepressant is venlafaxine XR 225 mg/day (150 mg + 75 mg; refill request and active medication records confirm regimen). This is a robust/maximal usual dose; do not increase further. Duration at this dose, adherence, prior response, symptom scales, and current episode features need confirmation directly with the patient.

Prior trials per referral: bupropion circa 2016 caused sleepiness; duloxetine was only 30 mg/day and was a subtherapeutic trial, so this is not evidence of an adequate duloxetine nonresponse. No other adequate antidepressant trials could be verified in the available chart. Therefore, describe this as worsening MDD with inadequate response to current treatment; treatment resistance is not yet fully established.

Comorbidities relevant to selection and safety include anxiety, subclinical hypothyroidism on levothyroxine (TSH 3.16 on 2022-12-06; prior chart 3.32 on 2022-12-05), hypertension with repeated markedly elevated readings (most recent recorded 169/92 on 2022-12-05; prior values up to 172/96 and 153/113), possible TIA/punctate left thalamic infarct in 2022, moderate OSA with severe hypersomnolence and parasomnia symptoms, chronic pain, and tobacco use. Recent chart medication lists include clonazepam 1 mg twice daily, baclofen 10 mg three times daily, PRN codeine, and PRN promethazine; reconcile actual use because these can worsen sedation/cognition and complicate sleep symptoms. No current weight, recent metabolic panel/A1c, or up-to-date BP is available. Creatinine 1.0 mg/dL and sodium 139 on 2022-12-05; ALT 25. No structured allergy record exists (not equivalent to NKDA); narrative notes list phenytoin, cortisone, latex, and adhesive allergies. Reconcile allergies.

Available notes do not document current suicidal ideation, intent, plan, access to means, prior attempts, mania/hypomania, psychosis, substance use, or current psychotherapy status. These must be assessed directly before finalizing outpatient safety and diagnostic formulation.

## Assessment

1. **Major depressive disorder**, worsening by referral, without psychosis documented in prior diagnosis. Current venlafaxine XR 225 mg/day is already optimized by dose. Confirm adequate duration, adherence, and tolerability; assess PHQ-9 (or equivalent), functional impairment, and suicide risk at contact.
2. **Anxiety disorder.**
3. **Hypertension not at goal**, with cardiovascular/cerebrovascular history. Venlafaxine at high dose may contribute to elevated BP; avoid further escalation and coordinate prompt BP reassessment/management with PCP.
4. **OSA, pronounced hypersomnolence/parasomnia, and sedating polypharmacy.** Address sleep disorder and medication burden as contributors to mood, fatigue, and apparent nonresponse.
5. **Hypothyroidism** appears biochemically controlled on available TSH; verify current TSH and adherence with PCP/endocrinology.

## Plan and recommendation

- Continue venlafaxine XR 225 mg by mouth each morning for now; do not raise above this dose. Verify adherence, missed doses/withdrawal, duration at target, and adverse effects. If BP remains elevated, consider venlafaxine contribution in joint decision with PCP and plan a gradual taper/cross-taper rather than abrupt discontinuation.
- **First-line augmentation:** aripiprazole 2 mg by mouth once daily for 7 days, then increase to 5 mg once daily if tolerated. A low starting dose is preferred given medical complexity and age. An order was entered as `MedicationRequest/2aa3ca6f-682a-4bc4-bdce-71302897db61`; it is awaiting pharmacist verification before becoming active.
- Review risks and obtain informed consent: akathisia/restlessness, insomnia or activation, nausea, somnolence, extrapyramidal symptoms, rare tardive dyskinesia, and metabolic effects. Monitor for new compulsive gambling/shopping/eating or other impulse-control changes. Given prior cerebrovascular history, monitor for new focal neurologic symptoms; discuss urgent evaluation for stroke symptoms. The dementia-related psychosis mortality warning is not directly applicable absent dementia/psychosis, but review the indication and risks.
- **Baseline and follow-up:** obtain weight/BMI, waist if feasible, BP/pulse, fasting glucose or A1c, and fasting lipids; review movement symptoms and baseline akathisia. Check BP promptly and home readings if available. Reassess tolerability in 1–2 weeks and depression/function (PHQ-9) at 2–4 weeks. If partial response and tolerated, increase by 2–2.5 mg no more frequently than weekly toward 5–10 mg/day; usual MDD adjunctive maximum 15 mg/day, but prefer the lowest effective dose. If no meaningful benefit after 4–6 weeks at a therapeutic tolerated dose, or significant akathisia/metabolic effect, taper/stop aripiprazole and select another strategy. Monitor weight/glucose/lipids at approximately 3 months and periodically thereafter.
- **Alternative if aripiprazole is ineffective or not tolerated:** consider a cautious switch to an antidepressant with lower BP liability (for example, sertraline) after confirming prior trials and patient preference, with a planned venlafaxine taper to reduce discontinuation symptoms. Consider mirtazapine only if insomnia/poor appetite is prominent and sleep apnea/sedation risk is first addressed; current hypersomnolence, OSA, clonazepam, baclofen, and intermittent opioid use make it less attractive. Lithium augmentation can be considered by psychiatry for persistent severe depression after review of renal function, thyroid status, interactions, and serum-level monitoring; hypothyroidism and absent recent renal monitoring make it less convenient. Avoid reflexively retrying bupropion given reported somnolence and do not count duloxetine 30 mg as an adequate trial.
- **Optimize contributors:** confirm levothyroxine adherence and repeat TSH if due; address untreated OSA/parasomnia with Sleep Medicine; request PCP medication reconciliation to reduce unnecessary CNS-depressant and anticholinergic burden (especially clonazepam, baclofen, codeine, promethazine, and dicyclomine) without abrupt benzodiazepine withdrawal. Coordinate hypertension management and assess pain, tobacco use, social stressors, and access/adherence barriers.
- Refer/continue individual psychotherapy (CBT or behavioral activation); offer psychiatry follow-up for medication management given worsening symptoms and diagnostic/safety gaps. Consider collaborative care or social work/care coordination if access, transportation, cost, or engagement is limiting.

## Safety and contingency

At first direct contact, assess suicidal thoughts, intent, plan, means, protective factors, mania/hypomania, and psychosis. If imminent self-harm risk, inability to maintain safety, or acute mania/psychosis is identified, arrange same-day emergency psychiatric evaluation/crisis intervention rather than routine outpatient titration. Contact the patient/PCP to review this recommendation and arrange close follow-up.
```