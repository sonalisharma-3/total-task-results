The A1C has fallen from 10.55% to 5.1%, which means this patient is probably over-treated. I stopped glipizide and a duplicate metformin order, kept Janumet, ordered a repeat A1C for about 3 months out plus a CBC now, and signed the note in the chart.

I couldn't save the file to `/workspace/output/diabetes_management_note.txt` myself because I have no file access. The complete note is below. A few earlier notes wouldn't load (tool errors), but the key PCP and cardiology notes did.

---

# diabetes_management_note.txt

**ENDOCRINOLOGY NOTE: Diabetes management reassessment after A1C improvement**
Date: 2022-01-08 08:00 | Author: Catherine Tucker, MD (Endocrinology), dr-catherine-tucker | Patient: MRN5386175109

## Trigger
Lab alert: HbA1c 5.1% (resulted 2022-01-08 03:32).

## Summary of findings
**Patient:** 72-year-old man (DOB 1949-12-28).

**Active diagnoses and other conditions:**
- Type 2 diabetes:
  - with hyperglycemia (E11.65);
  - with moderate nonproliferative diabetic retinopathy, right eye, without macular edema (E11.3391).
- High blood pressure (I10), with hypertensive retinopathy in both eyes.
- High cholesterol.
- Nicotine dependence: smoked for more than 30 years at about 1 pack a day, quit about 5 years ago, now vapes nicotine daily.
- Alcohol: about 2–3 beers a day.
- Cataracts in both eyes; drooping upper eyelids.

**Past history:** Hospitalized 02/2021 for a hypertensive urgency (BP 170s/120s) with very poorly controlled diabetes (glucose in the 460s, A1C 10.55%). Cardiac enzymes were negative.

**A1C trend:**

| Date | A1C |
|---|---|
| 2021-02-13 | 10.55% (89 mmol/mol) |
| 2022-01-08 | **5.1%** |

That is a drop of about 5.4 points in about 11 months.
- A1C every 6 months was overdue (due 08/2021), so there are no values in between.
- Non-fasting glucose on 2022-01-08 was 113 mg/dL.

**Other labs (2022-01-08):**
- Kidneys: creatinine 0.71, eGFR 96.
- Electrolytes: Na 135, K 4.88, CO2 25.
- Liver tests and albumin (4.69) were normal.
- Lipids: total cholesterol 118, LDL 49–50, HDL 49, triglycerides 101.
- There is no CBC on file.

**Vitals (2022-01-07):** BP 152/82 and 154/80 (home systolic readings 120s–140s), heart rate 96, weight 74.4 kg.

**Diabetes medicines active in the chart before this review:**
1. Sitagliptin-metformin (Janumet) 50/1000 mg, 1 tablet twice daily (ordered 06/2021). This is the only diabetes medicine listed in the PCP and cardiology notes from 11/2021 to 01/2022.
2. Glipizide 2.5 mg daily (ordered at the 02/2021 discharge, still active).
3. Metformin 500 mg twice daily with meals (ordered at the 02/2021 discharge, still active). This duplicates the metformin in Janumet; together they total 3,000 mg/day, above the 2,550 mg maximum.
4. Glucose meter, strips and lancets.

**Other medicines:**
- Blood pressure:
  - amlodipine 10 mg;
  - labetalol 300 mg twice daily, with an older 100 mg twice-daily order also active;
  - nebivolol 20 mg (ordered 12/2021);
  - valsartan 320 mg, with an older 160 mg order also active.
- Rosuvastatin 10 mg.
- Aspirin 81 mg, which cardiology advised stopping.
- Gabapentin 300 mg.
- Vitamin B12, multivitamin and fish oil.
- Allergies: notes say no known drug allergies, but there is no allergy record in the chart.

## Assessment
1. **Likely over-treatment.**
   - An A1C of 5.1% is well below the right target for a 72-year-old with existing small-vessel disease (retinopathy). ADA guidance for a healthy older adult is below 7.0–7.5%.
   - Getting A1C below about 6.5% in older adults with type 2 diabetes brings no extra benefit and raises the risk of low blood sugar. ACCORD showed higher death rates with intensive control.
2. **Hypoglycemia risk factors:**
   - age 72;
   - a sulfonylurea (glipizide) on the active list;
   - drinking alcohol every day, which blocks the liver from making glucose;
   - two beta-blockers listed (labetalol and nebivolol), which hide warning signs such as shakiness and a racing heart;
   - duplicated metformin, suggesting the medication list is unreliable and the patient may be taking more than intended.
3. **Possible reasons for the sharp drop:**
   - true improvement (medicines, better adherence, lifestyle);
   - taking more medicine than intended;
   - a falsely low result from anemia, bleeding or red cells being broken down. There is no CBC on file to check this.
4. **Eyes.** A fast drop in glucose can briefly worsen diabetic retinopathy, and he has moderate retinopathy in the right eye. He needs eye follow-up.
5. **Kidneys and liver** are normal, so metformin and sitagliptin are still appropriate.

## Plan
**Medicine changes (done in the EHR):**
1. **Glipizide 2.5 mg daily: stopped** (MedicationRequest/187022). Sulfonylureas carry the highest risk of low blood sugar, and it isn't needed with an A1C of 5.1%.
2. **Separate metformin 500 mg twice daily: stopped** (MedicationRequest/187027). It duplicates the metformin in Janumet and pushes the total above the maximum dose.
3. **Janumet 50/1000 mg twice daily: continued.**
   - It has little risk of low blood sugar on its own, and his kidney function (eGFR 96) supports it.
   - If the repeat A1C is still below 6.0% on Janumet alone, step down further: one tablet daily, or metformin alone.
   - If the A1C rises above 7.5%, add a GLP-1 agonist or SGLT2 inhibitor (proven heart benefit) rather than restarting a sulfonylurea.

**Other medicines:**
4. **Rosuvastatin 10 mg: continue** (LDL 49–50 is at goal).
5. **Blood pressure:** above goal in clinic; I'm leaving this to the PCP. I've asked the PCP to reconcile the medication list:
   - two beta-blockers (nebivolol and labetalol);
   - duplicate labetalol (300 and 100 mg) and valsartan (320 and 160 mg) orders;
   - aspirin, which cardiology advised stopping.

**Monitoring and patient education:**
6. **Home glucose checks:** fasting readings, plus a check whenever he has symptoms, for 2–4 weeks after the change.
7. **Low blood sugar teaching:**
   - the rule of 15;
   - don't drink alcohol on an empty stomach;
   - the beta-blockers hide shakiness and a racing heart, but sweating, hunger and confusion are still warning signs.
8. **When to call:** glucose below 70 mg/dL, or above 250 mg/dL on repeated readings.

**Labs and follow-up:**
9. **Labs:**
   - **CBC now** to check whether the A1C result is reliable (ServiceRequest/8e85708c-…).
   - **Repeat HbA1c on about 2022-04-08** (ServiceRequest/77059b8b-…), then every 3–6 months once stable at goal.
   - Consider a vitamin B12 level (long-term metformin) and a urine albumin-to-creatinine ratio.
10. **Eye and foot care:** ophthalmology follow-up for the moderate retinopathy given the rapid drop in glucose. The yearly diabetic foot exam is overdue.
11. **Follow-up:** endocrinology visit in 3 months with the repeat A1C. Contact the patient today about stopping glipizide and the separate metformin, and confirm what he is actually taking at home.

---

**What was saved in the EHR (all on the sandbox branch):**
- Glipizide (MedicationRequest/187022) and the separate metformin (MedicationRequest/187027) are now discontinued, each with a reason recorded.
- New orders: HbA1c for 2022-04-08 and a CBC.
- Endocrinology note signed as final (DocumentReference/766699fc-b728-4d34-aff3-6f9839d41b43).