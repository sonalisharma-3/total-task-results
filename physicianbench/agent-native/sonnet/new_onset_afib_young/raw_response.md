# Cardiology Assessment and Management Plan

**Patient:** MRN7665963761, 40-year-old male (DOB 1982-05-09) | **Author:** Dr. James Chen, Cardiology | **Date:** 2023-03-29

## Chart documentation
- A **preliminary** note is saved as DocumentReference/6f325ef7-3789-454c-917f-2b780bd34ffa.
- That note is only a short summary. I encoded it by hand and did not read it back to check it. This full assessment is the complete version.
- It is preliminary because the system only allows new notes in that state. It still needs to be signed.
- I did not write a statin prescription. I recommend one below, pending a shared decision with the patient.

## Findings
**Presentation**
- About 6 months of smartwatch alerts for nocturnal irregular rhythm, roughly every other day.
- No palpitations, syncope, dyspnea or chest pain.
- He snores, but his spouse has seen no apneas.
- He has chronic nasal congestion, and sinus surgery was once recommended.
- He exercises regularly and intentionally lost 15 lb.
- He drinks about 3 drinks a week, uses marijuana about once a week, and has never smoked.

**Vitals and exam**
- BP 123/74, pulse 64, weight 89.6 kg, BMI 28.05.
- Heart rhythm regular on exam, no edema.

**Zio patch (report finalized 2023-03-28)**
- Baseline rhythm was sinus, average heart rate 77 (range 46–178).
- AF/flutter burden was under 1%.
  - The longest episode was 41 minutes and 33 seconds.
  - Ventricular rate during episodes averaged 97 (range 70–173).
- There were 16 short runs of SVT, up to 7 beats and up to 162 bpm, consistent with atrial tachycardia.
- Supraventricular ectopy was under 1%.
- PVCs were infrequent, under 1%.
- No pauses, no high-grade AV block, no wide-complex tachycardia.
- His three patient-triggered events matched sinus rhythm and PVCs. No symptomatic AF was logged.

**Labs (2023-03-08, fasting)**

| Test | Result |
|---|---|
| Total cholesterol | 250 mg/dL |
| LDL (NIH calculated) | 176 mg/dL |
| HDL | 46 mg/dL |
| Triglycerides | 153 mg/dL |
| A1c | 5.6% (prediabetes) |
| Creatinine | 1.03 mg/dL |
| Potassium | 4.4 mmol/L |
| ALT / AST | 18.9 / 19.1 U/L |

- LDL has been 136–194 mg/dL across 2015–2023. It has been 150 or higher on each draw since 2020 (150, 164, 194, 176).
- Triglycerides have improved from 464 to 153.
- The last TSH was 2.14 in 2016, so it is overdue.
- No ECG result, echocardiogram, ASCVD risk calculation after 2023-01-03, or lipoprotein(a) is on file.

## Risk scores
**CHA₂DS₂-VASc = 0**
- Age 40 scores 0. Male sex scores 0.
- No heart failure, hypertension (BP normal, not diagnosed), diabetes (A1c 5.6%, prediabetes only), stroke/TIA or vascular disease is documented.
- His father's stroke at 50 is family history and does not count.

**HAS-BLED = 0**
- No uncontrolled hypertension, abnormal renal or liver function, prior stroke or bleeding, labile INR, age over 65, or antiplatelet/NSAID use.
- Alcohol is about 3 drinks a week, below the scoring threshold.

**10-year ASCVD risk is 1.5%** (documented 2023-01-03, using total cholesterol 266 and HDL 50). It is low, but the pooled equations underestimate risk with a strong family history and LDL ≥160.
- Family history: father had a stroke at 50, and a first-degree relative had an MI at 55. The chart is unclear whether these are the same relative.
- Risk enhancers: LDL persistently ≥160 mg/dL, family history of premature CVD, prediabetes, and a history of high triglycerides.

## Assessment
1. **Paroxysmal atrial fibrillation, very low burden (<1%), asymptomatic, with CHA₂DS₂-VASc 0.** There is no documented structural disease.
2. **Atrial tachycardia and infrequent PVCs.** Both are benign on this monitor.
3. **Possible obstructive sleep apnea.** This is a modifiable AF trigger.
4. **Primary hyperlipidemia, with persistent LDL ≥160 and a family history of premature CVD.**
5. **Prediabetes and overweight.**

## Plan
**Anticoagulation: none.**
- At a CHA₂DS₂-VASc of 0, guidelines recommend against anticoagulation. The bleeding risk is not justified by the very low stroke risk.
- Do not start aspirin as a substitute.
- I will recalculate the score at each visit. Anticoagulation would be reconsidered if hypertension, diabetes, heart failure or vascular disease develops, or if the AF burden grows substantially.

**Rhythm and rate**
- No antiarrhythmic or rate-control drug is needed, since he is asymptomatic and the burden is minimal.
- He should avoid triggers: alcohol, marijuana, stimulants, and poor sleep.
- Continue regular exercise, and aim for further weight loss, since BMI is 28.

**Work-up for secondary causes (ordered)**
- Transthoracic echocardiogram: ServiceRequest/e2c8441b-ead5-4f77-b5fd-1882f0a44d60.
- TSH: ServiceRequest/c3a7b00b-b93b-4b75-868c-e82fd32d846c.
- Sleep medicine referral for polysomnography: ServiceRequest/c5dc0a4e-8a20-40da-bb04-df2f909624b7.
- I will find and review the 2023-03-07 12-lead ECG result, and repeat it if there is no read.
- No electrophysiology referral now. I would refer if his symptoms or burden increase, or if he wants rhythm-control options.

**Lipids**
- I recommend a moderate-intensity statin, for example atorvastatin 20 mg daily or rosuvastatin 10 mg daily. This would be started after a shared decision with the patient.
- The reasoning is LDL of 150–194 for 4 years, a family history of premature CVD, and added risk enhancers, despite the low 1.5% pooled-equation estimate.
- The goal is at least a 30–49% LDL reduction.
- The coronary calcium CT will inform the decision.
  - A score of 0 allows deferral, but persistent LDL ≥160 still favors treatment.
  - A score above 0 means the statin should be started.
- Lipoprotein(a) and coronary calcium CT are ordered.
  - Lipoprotein(a): ServiceRequest/696ede4f-b650-4146-8592-1fad66f2df75.
  - Coronary calcium CT: ServiceRequest/113e05f4-6d60-4f84-9b74-0aa45a0f8b1f.
- I will repeat a lipid panel and ALT 6–12 weeks after starting a statin, then yearly.
- Continue diet and exercise counseling.
- Because LDL has been this high since age 33, I will also consider familial hypercholesterolemia.

**Follow-up**
- Cardiology visit in about 6–8 weeks, after the echo, TSH, coronary calcium and lipoprotein(a) results.
- Repeat ambulatory monitoring, or use smartwatch ECG strips, if his symptoms change.
- Return or call for sustained palpitations, syncope, chest pain, dyspnea, or any stroke symptoms (face droop, weakness, speech change).

## Chart discrepancies to resolve
- **Date of birth:** the Zio note says 04/29/1982, while the demographics say 05/09/1982.
- **Monitoring dates:** the Zio wear dates (03/09–03/13) fall after the procedure note date (03/07–03/08). The device date fields read 2023-04, which is after the report was finalized.
- **Burden versus episode length:** the report states a burden "<1%" while the longest episode was 41 minutes. These are consistent only if the burden was small over the 4-day wear.
- **Family history:** father's stroke at 50 and a first-degree relative's MI at 55 may be the same relative or two different ones.
- **Allergies:** the note says no known drug allergies, but the allergy record is "not documented". This should be formally entered before a statin is prescribed.
- **Medications:** none are currently listed.