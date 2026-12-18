I've reviewed the chart for patient MRN5386175109 and made all changes in the EHR on the required branch. Glipizide and the duplicate standalone metformin are stopped, a repeat A1c is ordered for 2022-04-08, and my note is signed. One caveat: the main workstation's EHR window kept hanging on "Loading…", so I worked through the standalone EHR address (`/ehr/?branch=pb-v3-gui-opus-56460bfb-at1641628800000`) on the same branch.

**What was changed in the EHR**
| Action | Status |
|---|---|
| Stop glipizide 5 mg daily | Discontinued, reason recorded |
| Stop standalone metformin 500 mg BID (it repeats the metformin in Janumet) | Discontinued, reason recorded |
| Hemoglobin A1c, routine, scheduled 2022-04-08 | Ordered and active |
| Endocrinology progress note (2022-01-08 08:00) | Signed (final) |

---

# Diabetes Management Note — `/workspace/output/diabetes_management_note.txt`

**ENDOCRINOLOGY NOTE: DIABETES MANAGEMENT REASSESSMENT**
Date: 2022-01-08 08:00. Author: Dr. Catherine Tucker, Endocrinology (dr-catherine-tucker)
Patient: MRN5386175109, 72-year-old man (DOB 1949-12-28)
Reason: lab alert for a markedly improved hemoglobin A1c

## History
- **Diabetes and hospitalization:** He has type 2 diabetes and was hospitalized about February 2021 for poorly controlled diabetes. The problem list includes diabetes with hyperosmolarity without coma (E08.00), so that admission was probably for a hyperosmolar hyperglycemic state. His A1c then was **10.55%** (89 mmol/mol, 2021-02-13).
- **Discharge (2021-02-17):** He went home on **glipizide 5 mg daily** and **metformin 500 mg BID with meals**, plus a FreeStyle meter, strips and lancets.
- **Janumet added (2021-06-06):** sitagliptin-metformin **(Janumet) 50/1000 mg BID**.
- **Change of care:** He moved to a new PCP in December 2021, and his prior records did not transfer.
  - The new PCP's notes (2021-12-10 and 2022-01-07) list Janumet as his only diabetes drug.
  - Glipizide and metformin 500 mg BID were still active on the medication list.
  - So he may be taking a sulfonylurea plus duplicate metformin (up to 3000 mg/day of metformin).
- **Other conditions and medications:**
  - Essential hypertension: amlodipine 10 mg, plus overlapping list entries for valsartan (320 and 160 mg), labetalol (300 and 100 mg BID) and nebivolol 20 mg.
  - High cholesterol: rosuvastatin 10 mg.
  - Aspirin 81 mg, gabapentin 300 mg (possible neuropathy), vitamin B12.
  - Former smoker (30+ pack-years), now vapes nicotine daily.
  - Drinks about 2 beers a day.
- **Hypoglycemia:** none recorded, but he has not been specifically asked, and there is no home glucose log on file.

## Results
- **A1c 5.1%** (2022-01-08), down from 10.55% on 2021-02-13. That is a fall of about 5.4 points in 11 months, and the value is now in the non-diabetic range (reference 4.0–5.6%).
- Random (non-fasting) glucose 113 mg/dL.
- Kidney function: creatinine 0.71 mg/dL, **eGFR 96**. K 4.88, Na 135.2, CO2 25.2, BUN 10.2.
- Liver tests normal: AST 22.9, ALT 20.0, alkaline phosphatase 57.8, total bilirubin 0.6, albumin 4.69.
- Lipids: total cholesterol 118, LDL 49–50, HDL 49, triglycerides 101.
- BP 154/80 and 144/83 (2022-01-07); weight 74.4 kg.

## Assessment
1. **His diabetes is now overtreated.**
   - An A1c of 5.1% is well below the target for a 72-year-old. ADA guidance for older adults is under 7.0–7.5%, and not below about 6.5% while on drugs that cause hypoglycemia.
   - The improvement is real and welcome: the very high sugars of 2021 have resolved, and adherence or lifestyle has likely improved.
   - But an A1c this low gives him no extra benefit and exposes him to hypoglycemia.
2. **His risks for hypoglycemia:**
   - glipizide, a sulfonylurea and on the Beers list for older adults;
   - age over 70;
   - daily alcohol, which blunts the liver's glucose output;
   - two beta-blockers (labetalol and nebivolol), which can hide warning symptoms;
   - a medication list that has not been reconciled since the change of care.
3. **Duplicate metformin:** taking metformin 500 mg BID on top of Janumet (2000 mg/day of metformin) exceeds the usual effective dose and adds stomach side effects and B12 risk.
4. **The A1c could be falsely low** with anemia, hemolysis, blood loss or a recent transfusion. There is no CBC on file, so the result should be checked against glucose readings.

## Plan
1. **Stop glipizide 5 mg daily now.** It drives most of the hypoglycemia risk.
2. **Stop standalone metformin 500 mg BID**, because Janumet already contains metformin.
3. **Continue Janumet 50/1000 mg BID.**
   - Its hypoglycemia risk is low, and no dose change is needed at eGFR 96.
   - If the repeat A1c is still under 6.5% on Janumet alone, step down further (Janumet 50/1000 once daily, or 50/500 BID).
4. **Other medications:**
   - Continue rosuvastatin and aspirin.
   - Ask the PCP to manage blood pressure (above goal at 144–154 systolic) and to reconcile the repeated blood-pressure entries: two valsartan, two labetalol, plus nebivolol.
5. **Home glucose checks:**
   - Check fasting glucose daily for 2–4 weeks after stopping glipizide, then several times a week.
   - Call if fasting readings stay above 180 mg/dL, or for any reading below 70 mg/dL.
6. **Hypoglycemia teaching:**
   - Symptoms, which beta-blockers may blunt.
   - The "rule of 15": take 15 g of fast sugar, then recheck in 15 minutes.
   - Don't drink alcohol on an empty stomach.
7. **CBC at the next blood draw** to rule out anemia or hemolysis as a cause of the low A1c.
8. **Follow-up:**
   - A1c is ordered for about **2022-04-08** (3 months); target 7.0–7.5%.
   - If it rises above 7.5–8%, add a drug that does not cause hypoglycemia, such as a GLP-1 receptor agonist or an SGLT2 inhibitor. Do not restart a sulfonylurea.
   - Once stable, check A1c every 6 months.
9. **Tell the PCP and the patient** about these changes and update the medication reconciliation.