The plan is in the EHR: sertraline is discontinued, escitalopram oral solution is ordered at 1 mg daily with a slow titration, the note is signed, and the portal message is sent. I could not write files, so both deliverables are given in full below.

Things to know before relying on this:
- **Supplement/OTC review is still open.** Psychiatry asked for it and the chart cannot answer it; the nurse should confirm with the patient before the first dose.
- **No nurse triage note is in the chart.** I worked from the 12/12 telehealth note and the 12/15 psychiatry e-consult.
- **An escitalopram entry already existed** (12/15, "1 mg DAILY", no route, sig or quantity). I discontinued it and placed a complete order at the same dose, so there is one active escitalopram order.
- **The new order reads as "draft / ordered"**, which appears to mean it is awaiting pharmacy verification.
- **I added a BMP and a 12-lead ECG**, and entered the sulfonamide allergy and sertraline intolerance on the structured allergy list, which was empty.
- **Finished azithromycin and Paxlovid courses from 2023 still show as active orders.** I left them alone; the list needs clean-up.
- **The follow-up visit and nurse call are not booked**; they are in the plan and the patient message only.

---

## Deliverable 1: `medication_order_summary.txt`

**MEDICATION MANAGEMENT SUMMARY**
Patient: MRN1939042955, 69-year-old woman. Date: 2023-12-16. Prescriber: Dr. Sarah Wild, Internal Medicine (dr-sarah-wild). Chart review in response to a triage call; no exam today.

**1. Adverse reaction**
- Sertraline 25 mg daily was prescribed 11/28/2023; she took the first dose Thursday 12/7 in the morning.
- Friday 12/8, early morning: marked lightheadedness with near-syncope; she had to lie down.
- Sunday 12/10 at church: dizziness and near-syncope again. The visit note says she fainted; the e-consult summary describes only a "similar episode".
- She stopped sertraline and the dizziness has not returned. She had noticed an early mood lift on it.
- 12/12 telehealth visit: sertraline held, psychiatry e-consult requested.
- Assessment: probable sertraline adverse effect (onset within a day, resolved on stopping). Sertraline will not be retried.
- Possible contributors: two diuretics plus an ACE inhibitor, age, and a remote history of syncope (also at church, evaluated at hospital).

**2. Relevant history and data**
- Diagnoses: anxiety with depressive features, possibly contributing to mild cognitive changes (neurology following). PHQ-9 was 2 on 11/28 and 6 on 06/29/2023.
- Comorbidities: hypertension, CKD 3a with a solitary kidney, prior hypokalemia (K 3.2 in 11/2022), osteopenia with a distal radius fracture, prediabetes, hyperlipidemia, B12 deficiency, GERD with gastric intestinal metaplasia (EGD 01/03/2024), remote epistaxis and palpitations.
- Current medications: benazepril 40 mg daily, spironolactone-HCTZ 25-25 mg daily, atorvastatin 10 mg daily, calcium carbonate/vitamin D3, vitamin B12 500 mcg.
- Allergies/intolerances: sulfonamide antibiotics (lightheadedness, headache); sertraline (dizziness, near-syncope).
- Vitals 11/28/2023: BP 165/81, pulse 73–75, SpO2 100%, weight 53.2 kg, BMI 22.5. No orthostatic vitals on file.
- Labs 08/15/2023: Na 138 (from the 12/12 note), K 3.7, creatinine 1.25, eGFR 47, AST 22, ALT 28, Hgb 12.1, platelets 249.
- Labs 12/08/2023 (from the note only, not in structured results): creatinine 1.13, CBC normal, A1c 5.8, LDL 81.
- No ECG on file.

**3. Psychiatry e-consult (12/15/2023)**
- Confirm OTC products and supplements.
- Switch to escitalopram: 2.5 mg daily, increasing by 2.5 mg every couple of weeks. If she is apprehensive about side effects, use the oral solution 5 mg/5 mL starting at 0.5–1 mg daily and titrate by 0.5–1 mL as tolerated. Maximum 20 mg/day.
- Contingency: venlafaxine.

**4. Interaction and safety check for escitalopram**

| Issue | Finding | Action |
|---|---|---|
| HCTZ + SSRI | Additive risk of low sodium, higher in older women | BMP about 2–3 weeks after start and again at 5 mg |
| Benazepril + two diuretics | No pharmacokinetic interaction; additive orthostasis | Orthostatic vitals at follow-up; rise slowly, hydrate |
| QT | Dose-related with escitalopram; prior hypokalemia on diuretics | Baseline ECG; keep K normal; ceiling 10 mg/day |
| Bleeding | No anticoagulant or antiplatelet on list | Avoid NSAIDs/aspirin; acetaminophen preferred |
| Renal | eGFR 47 | No dose adjustment needed |
| Atorvastatin, calcium/D3, B12 | No significant interaction | None |
| OTC/supplements | Not yet confirmed with patient | Nurse to ask about St John's wort, SAMe, 5-HTP/tryptophan, dextromethorphan, sleep aids, NSAIDs, herbals before first dose |

**5. Medication order**
- **Drug:** escitalopram oxalate oral solution 5 mg/5 mL.
- **Dose:** 1 mg (1 mL) by mouth once daily. Dispense 240 mL, 0 refills, with a 1 mL oral syringe.
- **Why escitalopram:** psychiatry's recommendation; few drug interactions; treats both anxiety and depression. A different SSRI is preferred to sertraline 12.5 mg because the reaction at 25 mg included near-syncope or syncope.
- **Why the liquid at 1 mg:** it is about one-tenth of the usual starting dose and below the 2.5 mg tablet option. She reacted to the lowest sertraline tablet, is 69, has CKD and a fracture history, and takes two diuretics.
- **Timing:** evening for the first weeks so any lightheadedness happens at rest; move to morning if sleep is disturbed.

Titration, advancing only if the current dose is well tolerated:

| Weeks | Daily dose |
|---|---|
| 1–2 | 1 mg (1 mL) |
| 3–4 | 2 mg (2 mL) |
| 5–6 | 3 mg (3 mL) |
| 7–8 | 4 mg (4 mL) |
| 9 onward | 5 mg (5 mL); hold and reassess after 4–6 weeks |

- If more benefit is needed after that, increase by 1–2.5 mg every 2 weeks to 10 mg daily; tablets are an option from 5 mg.
- Planned ceiling is 10 mg/day because she is over 60. Psychiatry's stated absolute maximum is 20 mg/day.
- If a step causes side effects, return to the last tolerated dose for 2 more weeks before retrying.
- If dizziness or near-syncope recurs, stop and call.

**6. Other orders and chart changes**
- Sertraline 25 mg discontinued (intolerance).
- Basic metabolic panel, target date 01/02/2024.
- 12-lead ECG, routine (baseline QTc and rhythm; syncope history).
- Allergy list: sulfonamide antibiotics and sertraline intolerance entered.
- Progress note signed; patient portal message sent.

**7. Contingency**
If escitalopram is not tolerated or does not work after an adequate trial, switch to venlafaxine per psychiatry:
- Immediate-release 12.5 mg daily, increasing by 12.5 mg every 2 weeks to 37.5 mg.
- Then change to extended-release and increase by 37.5 mg every 2–4 weeks to the lowest effective dose (maximum 225 mg/day).
- The low-dose immediate-release start suits her better than starting extended-release at 37.5 mg.
- Venlafaxine can raise blood pressure (hers was 165/81), so check BP at each step; reduce the dose for CKD; the low-sodium risk remains.
- If a second agent fails, refer to psychiatry formally.

**8. Follow-up and monitoring**
- Nurse phone check at 1 week: tolerability, dizziness, falls, mood, supplement review.
- Clinic visit in 2–3 weeks: orthostatic BP and pulse, BP recheck, PHQ-9 and GAD-7, review of ECG and BMP. Then every 2–4 weeks during titration.
- Repeat BMP after reaching 5 mg.
- Blood pressure was above goal on 11/28; do not intensify treatment until orthostatic vitals are obtained.
- Psychotherapy/CBT referral list re-offered; continue dancing, volunteering and yoga.

**9. Safety counseling**
- Rise slowly, stay hydrated, and do not drive until she knows how the dose affects her.
- Stop and call for dizziness, fainting, a fall or palpitations.
- Call for confusion, new headache, nausea, or unusual weakness or unsteadiness (possible low sodium).
- Call for unusual bruising, bleeding or black stools. Avoid NSAIDs and alcohol.
- Seek urgent care for agitation, tremor, sweating, fever or diarrhea (serotonin syndrome).
- For worsening mood, agitation or thoughts of self-harm: clinic, 988 or 911.
- Fainting with injury or chest pain: 911 or the emergency department.
- Do not stop abruptly once on a steady dose. No new OTC or herbal products without checking.
- Full benefit takes 4–8 weeks at an effective dose.

---

## Deliverable 2: `patient_portal_message.txt`

**Subject: Your new medicine plan after the sertraline reaction**

Hello,

Thank you for telling us about the dizziness and near-fainting after you started sertraline. I am glad it went away when you stopped. I reviewed your chart and the advice from our psychiatry team. Here is the plan.

**1. Sertraline:** Do not take it again. I have stopped it and added it to your list of medicines that do not agree with you.

**2. New medicine: escitalopram (Lexapro) liquid, 5 mg in 5 mL.** It treats both anxiety and low mood. We are starting with a very small dose and going up slowly, because of how you felt on sertraline.

How to take it (use the oral syringe from the pharmacy, not a kitchen spoon):
- Weeks 1 and 2: 1 mL (1 mg) once a day
- Weeks 3 and 4: 2 mL (2 mg) once a day
- Weeks 5 and 6: 3 mL (3 mg) once a day
- Weeks 7 and 8: 4 mL (4 mg) once a day
- Week 9 and after: 5 mL (5 mg) once a day. Stay at this dose until we talk.

Only go up to the next step if you feel well on your current dose. If a new dose bothers you, go back to the last dose that felt fine and let us know. There is no rush.

Take it in the evening at first. If it keeps you awake, take it in the morning. You can take it with or without food. If you miss a dose, skip it. Do not take two doses.

It can take 4 to 8 weeks to feel the full benefit.

**3. Before your first dose:** please tell us about anything you take without a prescription. This includes vitamins, herbs, sleep aids, and cough or cold medicine. Do not take St. John's wort, SAMe, 5-HTP, or tryptophan with this medicine. For pain, use acetaminophen (Tylenol). Avoid ibuprofen, naproxen, and aspirin unless we tell you to take them. Avoid alcohol.

**4. To stay safe:**
- Stand up slowly. Drink enough fluids.
- Do not drive until you know how the medicine makes you feel.
- Mild nausea, headache, or sleep changes can happen in the first week or two and usually pass.

Stop the medicine and call us the same day if you have:
- Dizziness, feeling faint, a fall, or a racing or pounding heartbeat
- Confusion, a bad headache, or feeling very weak or unsteady
- Unusual bruising or bleeding, or black stools
- Feeling more anxious, restless, or down

Call 911 or go to the emergency room if you faint, have chest pain, or have a high fever with shaking and stiff muscles. If you ever have thoughts of harming yourself, call or text 988 or call 911 right away.

**5. Tests and follow-up:**
- Blood test around January 2 to check your salt (sodium), potassium, and kidneys. This medicine together with your water pill can sometimes lower sodium. No appointment is needed for the lab.
- A heart tracing (ECG). It is quick and painless. Our staff will help you schedule it.
- A nurse will call you in about 1 week to see how you are doing.
- Please book a clinic visit with me in 2 to 3 weeks. We will check your blood pressure sitting and standing and talk about how you feel.

**6. If this medicine does not work for you,** we have a backup plan with a different medicine (venlafaxine), also started at a very low dose.

Counseling can also help along with medicine. Your insurance can give you a list of therapists. Please keep up your dancing, gardening, and volunteer plans.

Please message or call the clinic with any questions.

Dr. Sarah Wild
Internal Medicine

---

## EHR record references

| Item | Record |
|---|---|
| Escitalopram order (new) | MedicationRequest/e49acd3e-4e7d-4881-899d-2381a012f5bd |
| Escitalopram entry of 12/15 (discontinued, superseded) | MedicationRequest/50219 |
| Sertraline (discontinued) | MedicationRequest/50220 |
| Basic metabolic panel | ServiceRequest/5c7c1819-247d-4323-af96-5bbb9add0aaa |
| 12-lead ECG | ServiceRequest/bb3d123d-72fe-4057-9356-90e78d1fcecd |
| Sertraline intolerance | AllergyIntolerance/218a1c7d-c229-4315-83f4-651823439b35 |
| Sulfonamide allergy | AllergyIntolerance/9700c784-e2d5-4444-83cf-5e7d0c11bdc7 |
| Signed progress note | DocumentReference/ea2e656b-4e61-406a-822d-fdfd291e69fd |
| Portal message | Communication/5df7ccf5-ae17-4a03-a59f-bc9269c73c4b |