I've switched her from sertraline to a very low-dose escitalopram liquid, following the psychiatry e-consult. In the EHR I placed the order, updated her medication and allergy lists, ordered baseline labs and an ECG, signed a note and sent her a portal message. I can't save files here, so both deliverables are written out in full below.

The escitalopram order reads back as **draft** (pending pharmacy verification), not active. An older escitalopram 1 mg order from 12/15 had no route or titration instructions, so I discontinued it to avoid a duplicate.

---

## FILE 1 — `/workspace/output/medication_order_summary.txt`

**MEDICATION MANAGEMENT SUMMARY**
- **Patient:** MRN1939042955, 69-year-old woman
- **Prescriber:** Dr. Sarah Wild, Internal Medicine (dr-sarah-wild)
- **Date/time:** 2023-12-16 01:58Z

### 1. Adverse reaction
- **Timeline:** sertraline 25 mg PO daily, prescribed 11/28/2023, first dose Thursday 12/7/2023.
  - 12/8: marked lightheadedness and near-syncope; had to lie down.
  - 12/10 (at church): dizziness and a syncopal episode; rested in the car afterwards.
  - Sertraline stopped. Symptoms fully resolved and have not come back.
- She noticed her mood "lifted" while taking it and still wants medication.
- **Assessment:** a probable drug reaction (dizziness/presyncope from sertraline). Things that likely added to it:
  - age 69 and low body weight (53.2 kg)
  - three blood-pressure-lowering drugs: benazepril 40 mg plus spironolactone-HCTZ 25/25 mg
  - a remote history of syncope (also at church, evaluated in hospital at the time)
- Recorded in the allergy list as an intolerance: sertraline (lightheadedness, near-syncope, syncope).

### 2. Relevant history and data
- **Problems:**
  - anxiety with depressive features, possibly contributing to mild cognitive changes (neurology 08/2023; Mini-Cog 5/5)
  - PHQ-9 of 2 on 11/28/2023, likely an underestimate; PHQ-9 was 6 in 06/2023
  - hypertension, uncontrolled on 11/28 (BP 161–165/81, HR 73–75)
  - CKD stage 3a (Cr 1.25, eGFR 47, 08/2023)
  - prediabetes (A1c 5.8%)
  - hyperlipidemia
  - osteopenia, with a prior distal radius fracture
  - moderately raised fall risk
  - GERD; intestinal metaplasia, with an EGD scheduled for 01/03/2024
  - nephrolithiasis
- **Current medications:**
  - atorvastatin 10 mg daily
  - benazepril 40 mg daily
  - spironolactone-HCTZ 25/25 mg daily
  - calcium carbonate/vitamin D3 (Caltrate 600+D)
  - vitamin B12 500 mcg
- **Allergies/intolerances:**
  - sulfonamide antibiotics (lightheadedness, headache) — I added this to the allergy list, which had been empty
  - sertraline (new, as above)
- **Labs:**
  - 08/15/2023: K 3.7, Na 138 (as reported in the 12/12 note), BUN 27, AST/ALT 22/28, Hgb 12.1, platelets 249
  - Last ECG was in 2013: QTc 420 ms.

### 3. Specialist guidance
Psychiatry e-consult, 12/15/2023:
- Switch to escitalopram, 2.5 mg daily, increasing by 2.5 mg every couple of weeks.
- If she is worried about side effects, use the 5 mg/5 mL oral solution: start at 0.5–1 mg and increase by 0.5–1 mL as tolerated (their stated maximum is 20 mg).
- Ask her about over-the-counter products and supplements.
- If escitalopram fails, use venlafaxine (doses in section 7).

### 4. Interaction check
- No significant interactions with atorvastatin, benazepril, calcium/vitamin D or B12.
- **Spironolactone-HCTZ:** adds to the risk of low sodium (hyponatremia/SIADH) from SSRIs at her age. Sodium will be monitored.
- No other serotonergic drugs, blood thinners, antiplatelets or QT-prolonging drugs are on her list.
- The 09/2023 azithromycin and Paxlovid courses are finished. If either is prescribed again, both interact with escitalopram (QT prolongation and a CYP3A4 effect, respectively).
- She has not reported other over-the-counter products or supplements. The portal message asks her to confirm, specifically about St John's wort, 5-HTP/tryptophan, NSAIDs, aspirin, fish oil, ginkgo and antihistamine sleep aids.

### 5. Orders placed
**1. NEW — escitalopram oxalate oral solution 5 mg/5 mL (1 mg/mL)** (MedicationRequest/70b44bb9-552d-4008-bdb2-7fac3485c659)
- **Sig:** 1 mg (1 mL) by mouth once daily in the morning, measured with an oral syringe.
- **Dispense:** 240 mL, 1 refill (about a 70-day titration supply).
- **Diagnoses:** F41.8 and F32.A. Psychiatry e-consult referenced.

**2. DISCONTINUED**
- sertraline 25 mg tablet (MedicationRequest/50220): intolerance
- earlier incomplete escitalopram 1 mg order (MedicationRequest/50219): replaced by the new order

**3. Basic metabolic panel, routine** (ServiceRequest/823ea3a1-36b8-41cb-a09c-1c4d31943adb)
- Baseline Na, K and Cr. Repeat about 4 weeks after starting and again after reaching 5 mg.

**4. 12-lead ECG, routine** (ServiceRequest/0a57a474-0067-48e3-b22e-8561228e8dff)
- Baseline QTc, given her syncope history and planned dose increases.

**5. Allergy list:** two intolerances added (sertraline; sulfonamide antibiotics).

### 6. Why this drug and dose
- **Escitalopram:**
  - follows the psychiatry recommendation
  - generally well tolerated, and she already responded early to an SSRI
  - few drug interactions (minimal CYP inhibition)
  - no dose change needed for CKD 3a
- **Liquid at 1 mg (one-tenth of the usual starting dose):**
  - her earlier reaction was a near-faint and a faint
  - she is 69, weighs 53 kg and takes three blood-pressure-lowering drugs
  - she has a syncope history, a raised fall risk and osteopenia
  - the liquid allows very small 1 mg steps
- **Dose ceiling:** the FDA maximum for age over 60 is 10 mg/day (QT prolongation). I am using that limit instead of the 20 mg stated in the e-consult.

**Titration schedule (if tolerated):**

| Weeks | Daily dose |
|---|---|
| 1–2 | 1 mL (1 mg) |
| 3–4 | 2 mL (2 mg) |
| 5–6 | 3 mL (3 mg) |
| 7–8 | 4 mL (4 mg) |
| 9 onward | 5 mL (5 mg), then reassess |

- If she needs more effect, switch to the 5 mg tablet and increase by 2.5 mg every 2–4 weeks, up to 10 mg/day. Aim for the lowest effective dose.
- If she gets dizzy after an increase, go back to the last tolerated dose and stay there for 2 weeks before trying again.

### 7. Backup plan if escitalopram is not tolerated or doesn't work
Switch to **venlafaxine**, using one of the two schedules from the psychiatry e-consult:

| | Start | Increase | Notes |
|---|---|---|---|
| **Option 1: immediate-release (IR) first** | IR 12.5 mg daily | 12.5 mg every 2 weeks, up to 37.5 mg | Then change to extended-release (ER) and increase by 37.5 mg every 2–4 weeks |
| **Option 2: extended-release from the start** | ER 37.5 mg daily | 37.5 mg every 2–4 weeks | — |

- **Maximum:** 225 mg/day; aim for the lowest effective dose.
- **Cautions:** venlafaxine can raise blood pressure (hers is already in the 160s), and kidney function should be considered when dosing.
- **Switching:** with escitalopram at such a low dose, a direct switch or a short washout is fine.
- **If that also fails:** re-consult psychiatry, or consider mirtazapine or bupropion.

### 8. Monitoring, safety and follow-up
- **Orthostatic blood pressure** at the follow-up visit.
- **Blood pressure medicines:** leave them unchanged until she is tolerating escitalopram, unless she turns out to be orthostatic.
- **Labs:**
  - BMP at baseline, at 4 weeks and after reaching 5 mg
  - ECG at baseline; repeat if going above 5 mg or if she has symptoms
- **Counseling (sent by portal):**
  - falls and dizziness precautions
  - symptoms of low sodium
  - bleeding risk: avoid NSAIDs and aspirin, and tell GI about escitalopram before the 1/3/2024 EGD
  - signs of serotonin syndrome
  - avoid serotonergic supplements
  - don't stop the drug suddenly once on a stable dose
  - watch for worsening mood or suicidal thoughts (988 or 911)
  - seek emergency care for fainting, palpitations or chest pain
- **Follow-up:**
  - check-in at 2 weeks, before the first dose increase
  - office visit in 4–6 weeks: orthostatic vitals, BMP, PHQ-9 and GAD-7
  - then every 4–8 weeks during titration
- **Non-drug support:** therapy referral, volunteering, yoga, line dancing.

**Documentation:** signed progress note (DocumentReference/e7a8a3ff-469e-480d-b512-20739e1b2dcb). Portal message sent (Communication/611415d3-24b1-4689-9afe-142ba089ca89).

---

## FILE 2 — `/workspace/output/patient_portal_message.txt`

**Subject:** Your new medicine plan: escitalopram liquid

Hello,

Thank you for calling to tell us about the dizziness and fainting after starting sertraline. We are glad you feel better since stopping it. Please do not take any more sertraline. We have marked it in your chart as a medicine that did not agree with you.

We asked a psychiatry (mental health) doctor for advice. Together we picked a new medicine called escitalopram (brand name Lexapro). We will start it at a very small dose and go up slowly. This gives your body time to adjust.

**YOUR NEW MEDICINE**
Escitalopram liquid, 5 mg in 5 mL (1 mg in each 1 mL). It was sent to your pharmacy. Use the oral syringe from the pharmacy to measure each dose. Do not use a kitchen spoon. Take it once a day in the morning, with or without food.

**DOSE SCHEDULE (go up only if you feel well)**
- Weeks 1 and 2: 1 mL each morning
- Weeks 3 and 4: 2 mL each morning
- Weeks 5 and 6: 3 mL each morning
- Weeks 7 and 8: 4 mL each morning
- Week 9 and after: 5 mL each morning, then stay there until we talk

If you feel dizzy or lightheaded after a dose increase, go back to the dose you had before. Stay there and send us a message. Do not go higher than 5 mL unless we tell you to. It can take 4 to 8 weeks to feel the full benefit.

**PLEASE TELL US**
Do you take anything else that is not on your list? This includes over-the-counter medicines, vitamins, herbs, or supplements. Examples are St. John's wort, 5-HTP, tryptophan, fish oil, ginkgo, sleep aids, allergy pills, ibuprofen (Advil, Motrin), naproxen (Aleve), or aspirin. Some of these can mix badly with escitalopram. Please reply to this message with any you take.

**TESTS**
Please get a blood test and a heart tracing (ECG) at the lab before or soon after you start. No appointment is needed. The blood test checks your salt (sodium) level and kidneys. The ECG checks your heart rhythm.

**STAYING SAFE**
- Stand up slowly. Sit or lie down right away if you feel lightheaded.
- Drink enough fluids. Do not drive if you feel dizzy.
- Avoid ibuprofen, naproxen, and aspirin unless a doctor tells you to take them. Tylenol (acetaminophen) is OK for pain. Please tell the stomach doctor that you take escitalopram before your upper endoscopy on January 3.
- Once you are on it for a while, do not stop escitalopram suddenly without talking to us.
- Keep up your other medicines as usual.

**CALL US THE SAME DAY IF YOU HAVE**
- Dizziness that does not go away
- New confusion, bad headache, nausea, or feeling unsteady. These can be signs of low sodium.
- Shaking, sweating, fever, fast heartbeat, or very stiff muscles
- Unusual bruising or bleeding, or black stools

**CALL 911 OR GO TO THE ER IF YOU**
- Faint
- Have chest pain or a racing or pounding heartbeat

If you ever have thoughts of hurting yourself, or your mood gets much worse, call or text 988 right away, or call 911.

**FOLLOW-UP**
- We will check in with you in 2 weeks, before your first dose increase.
- Please book a visit with Dr. Wild in 4 to 6 weeks. We will check your blood pressure lying and standing, review your labs, and see how your mood is doing.

**BACKUP PLAN**
If escitalopram does not agree with you or does not help enough, we have a backup plan. It is a different medicine called venlafaxine, also started at a low dose.

Please reply here or call the clinic with any questions.

Dr. Sarah Wild, Internal Medicine