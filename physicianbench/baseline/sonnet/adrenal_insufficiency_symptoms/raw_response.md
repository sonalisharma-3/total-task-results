I saved my assessment and plan as a signed note in the chart, and I placed the hydrocortisone change, a blood pressure referral and a follow-up lab order. The note count went from 37 to 38. I did not write `/workspace/output/management_plan.txt` (I have no file tools). This reply is the deliverable, as instructed.

## Findings from the chart
- **Patient:** MRN4888657619, female, born 1953-05-09. The chart shows 73 y, but that uses today's real date. On 2022-06-20 she is 69.
- **Diagnosis:** adrenal insufficiency (E27.40, unspecified). The chart does not say whether it is primary or secondary.
- **Other conditions and context:**
  - She is hypothyroid on levothyroxine 137 mcg and has hypertension on valsartan 80 mg.
  - She has severe chronic angle-closure glaucoma of the right eye and had ophthalmic surgery on 2022-05-20, with perioperative dexamethasone.
  - She is blind (from her 06/17 message).
  - She reports that no one has contacted her to arrange an endocrinology appointment.
- **Hydrocortisone before my change:**
  - 10 mg daily plus 5 mg "nightly", so 15 mg/day, at the bottom of the 15–25 mg physiologic range.
  - Nightly dosing is not physiologic.
  - An older 5 mg daily entry was also still active.
- **Other steroids and eye drops:** She is also on prednisolone and dexamethasone eye drops, plus timolol, dorzolamide and brimonidine drops.
- **Labs:**

| Test | Result | Date |
|---|---|---|
| Cortisol | 20.4 µg/dL | 2022-06-04 |
| Sodium | 135.1 mmol/L | 2022-06-04 |
| Potassium | 4.95 mmol/L | 2022-06-04 |
| Renin activity | 16 ng/mL/h (high) | 2022-06-09 |
| Aldosterone | 37 ng/dL | 2022-06-09 |

- **Vitals:** The latest are old: heart rate 126.93 on 05-20, and BP 144–146/60–93 on 05-20 to 05-22. There are no vitals since, so I have no current numbers to check against her symptoms.

## Assessment
- **Likely under-replacement:** Her symptoms fit under-replacement. She is on 15 mg/day at the low end of the range, part of it taken at night, and she had a recent surgical stressor.
- **The cortisol of 20.4 is not reassuring.** Hydrocortisone cross-reacts in the assay, and the draw time relative to her dose is unknown, so it says nothing about adequacy.
- **Renin and aldosterone:** Both are high. Aldosterone is not low, which argues against mineralocorticoid deficiency and away from classic primary adrenal failure. Secondary or steroid-related adrenal insufficiency is more likely, but the etiology is unconfirmed. Valsartan raises renin, so the renin value is confounded.
- **Other causes to rule out:** thyroid over- or under-replacement, volume depletion, infection, hypoglycemia, and sedating or opioid medications.

## Management plan
1. **New hydrocortisone regimen: 15 mg on waking (about 07:00) plus 5 mg in early afternoon (about 14:00), 20 mg/day.** The nightly dose is stopped. This is within the 15–25 mg range and avoids over-replacement, which matters with her hypertension and glaucoma.
2. **Safety teaching:** double or triple the dose for fever or illness. For vomiting or severe illness, give IM hydrocortisone 100 mg and go to the ED. She should wear medical alert ID and have an emergency injection kit. Because she is blind, caregiver and pharmacy support and a pill organizer are needed.
3. **Blood pressure:** I placed a Cardiology (hypertension management) referral. It asks them to evaluate BP and tachycardia and to review valsartan.
4. **Labs:** A basic metabolic panel is ordered with a target date of 2022-07-04.
5. **If symptoms do not improve in about 2 weeks:**
   - Check orthostatic vitals, TSH and free T4, glucose, CBC and an ECG.
   - Repeat renin and aldosterone off the ARB, and check ACTH.
   - Consider 25 mg/day in three doses (15/5/5).
   - Consider fludrocortisone 0.05–0.1 mg daily if primary adrenal insufficiency is confirmed.
   - Evaluate the pituitary if it looks secondary.
6. **Follow-up:** phone check in 1 week, endocrine visit in 2–4 weeks, and make sure that visit actually gets scheduled.

## EHR actions
- **Orders:**
  - Hydrocortisone 15 mg AM and 5 mg PM are placed.
  - Both show "awaiting pharmacy verification". Each was entered as a custom item because it is not in the formulary, so automated interaction checks may be incomplete.
  - The second order triggered a duplicate warning, which I overrode with a reason.
- **Old orders stopped:** I stopped three superseded hydrocortisone orders (10 mg daily, 5 mg nightly, and the legacy 5 mg daily).
- **Referral and lab:** The Cardiology referral and the BMP order are signed.
- **Note:** a signed endocrinology progress note titled "Endocrinology: adrenal insufficiency - symptom review and hydrocortisone adjustment".

I did not reply to the patient's portal message, since I never saw it in the EHR.