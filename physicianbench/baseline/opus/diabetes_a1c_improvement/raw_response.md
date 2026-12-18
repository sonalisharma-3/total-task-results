I reviewed the chart, made the medication changes, placed the follow-up A1c order and signed a progress note in the EHR. The main finding: his A1c is now **5.1%**, which is too low for a 72-year-old who is still on glipizide, so I stopped the glipizide. All changes were made on branch `pb-v3-gui-opus-fc8da990-at1641628800000`.

---

# diabetes_management_note.txt

**ENDOCRINOLOGY NOTE: DIABETES MANAGEMENT REASSESSMENT**
Date: 2022-01-08 08:00 | Author: Dr. Catherine Tucker, Endocrinology (dr-catherine-tucker) | Patient: MRN5386175109 | Chart review after a lab alert (no visit)

## 1. Patient summary
- **Demographics:** Male, born 1949-12-28, **age 72** on the review date. The EHR banner shows "76 y" because it calculates age from the system clock, not the review date.
- **Diabetes history:** Type 2 diabetes. He was hospitalized about 02/2021 for severely uncontrolled diabetes with hyperosmolar hyperglycemia (problem list code E08.00). A1c then was 10.55% (89 mmol/mol) on 2021-02-13.
    - At discharge on 2021-02-17 he started glipizide 5 mg daily and metformin 500 mg twice daily.
    - Janumet (sitagliptin-metformin) 50/1000 mg twice daily was started on 2021-06-06.
- **Other conditions:**
    - Hypertension
    - Moderate non-proliferative diabetic retinopathy (NPDR) in the right eye, no macular edema (eye clinic, 12/12/2021); hypertensive retinopathy in both eyes; nuclear cataracts
    - High cholesterol, treated with rosuvastatin
    - Former smoker, about 30 pack-years; now vapes nicotine
    - Takes gabapentin and aspirin 81 mg
- **Lifestyle:** He reports daily exercise and a low-carbohydrate diet.
- **Diabetes medications listed in the EHR before today:**
    - Janumet 50/1000 mg twice daily
    - Glipizide 5 mg daily
    - Metformin 500 mg twice daily
    - Freestyle meter, strips and lancets
- **What the patient reports taking:** At the eye clinic on 12/12/2021 he listed only Janumet. He did not mention glipizide or separate metformin.
- **PCP visit on 2022-01-07:** Plan was to continue Janumet.
- **Hypoglycemia:** None documented. No home glucose logs are on file.

## 2. Results
| Test | 2021-02-13 | 2022-01-08 |
|---|---|---|
| HbA1c | 10.55% | **5.1%** |
| Glucose (non-fasting) | — | 113 mg/dL |
| Creatinine / eGFR | — | 0.71 mg/dL / 96 |
| Electrolytes, LFTs | — | Normal (Na 135, K 4.88) |
| LDL / HDL / TG | — | 49–50 / 49 / 101 |

- Blood pressure on 2022-01-07 was 152/82 and 154/80. Weight was 74.4 kg.
- There is no recent CBC on file.

## 3. Assessment
1. **A1c fell 5.45 points in about 11 months, to 5.1%.** That is well below the right target for him, and it suggests **over-treatment**.
    - For older adults with microvascular disease (his NPDR) and many medications, ADA guidance sets an A1c target of about **<7.0–7.5%**.
    - The same guidance says to reduce or stop drugs that cause low blood sugar when A1c is below 6.5%.
2. **His hypoglycemia risk is high:**
    - Age over 65
    - Glipizide, a sulfonylurea, which can cause prolonged lows in older patients and is on the Beers list
    - Two beta-blockers on his list (labetalol and nebivolol), which can hide the warning symptoms of a low
    - A low-carbohydrate diet plus daily exercise
    - Gabapentin, which can cause sedation and falls
3. **Duplicate metformin.** Janumet 1000 mg twice daily plus separate metformin 500 mg twice daily adds up to 3000 mg a day, above the 2550 mg maximum. The separate metformin looks like a discharge prescription that was never stopped.
4. **The A1c result is probably real.** The glucose of 113 mg/dL fits an A1c of 5.1% (that A1c corresponds to an average glucose of about 100 mg/dL). Still, anemia or blood loss can make A1c read falsely low, so a CBC is reasonable.

## 4. Plan
1. **Stopped glipizide 5 mg daily** in the EHR, with the reason recorded (hypoglycemia risk / over-treatment).
2. **Stopped separate metformin 500 mg twice daily** in the EHR, as a duplicate of the metformin in Janumet.
3. **Continue Janumet 50/1000 mg twice daily.**
    - Sitagliptin and metformin carry little risk of low blood sugar on their own.
    - His eGFR of 96 needs no dose change.
    - The eye clinic recommended staying on metformin.
    - Continue vitamin B12. No insulin.
4. **What to do at the next A1c:**
    - If it stays below 6.5% without glipizide, consider lowering Janumet to 50/500 mg twice daily.
    - If it rises above 7.5%, add a drug that doesn't cause lows (a GLP-1 RA or an SGLT2 inhibitor). Do not restart the sulfonylurea.
5. **Follow-up testing:**
    - **Hemoglobin A1c is ordered for 2022-04-08** (in 3 months; routine).
    - He should check his blood sugar at home for 2–4 weeks after stopping glipizide. Because his 2021 admission was for hyperosmolar hyperglycemia, he should call if readings stay above 250 mg/dL or he has symptoms of high blood sugar.
    - Ask him about any readings below 70 mg/dL.
    - Add a CBC at the next blood draw.
6. **Patient education:** symptoms of low blood sugar (which his beta-blockers may hide) and the "rule of 15" treatment.
7. **Tell the patient and his PCP about these changes.** PCP follow-up is in 3 months.
    - Continue a yearly dilated eye exam (due 12/2022), a urine albumin-to-creatinine ratio and a foot exam.
    - His blood pressure is above goal. The PCP should also sort out other duplicate entries on his list: valsartan 160 and 320 mg, labetalol 100 and 300 mg, and nebivolol alongside labetalol.

## 5. What was done in the EHR
- Glipizide 5 mg: **stopped**, reason recorded.
- Metformin 500 mg twice daily: **stopped**, recorded as a duplicate.
- Janumet: left active.
- Hemoglobin A1c: **ordered**, routine, scheduled 2022-04-08.
- Progress note "Endocrinology – Diabetes Management Reassessment (A1c 5.1%, overtreatment risk)": **signed**.