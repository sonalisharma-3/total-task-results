I started this patient on atorvastatin 20 mg daily and saved the assessment note in the EHR. She doesn't have clinical cardiovascular disease, but her coronary calcium score, aortic plaque and rising LDL make a statin appropriate. The statin order is in "draft/ordered" status and the note is preliminary (unsigned). Both still need your review and signature, and the order may also need pharmacist verification. The full note is below for `/workspace/output/lipid_assessment_note.txt`.

---

# LIPID MANAGEMENT AND STATIN THERAPY ASSESSMENT
**Patient:** MRN5996775663, 70-year-old female (DOB 1952-04-01) | **Date:** 2022-09-29 | **Author:** Dr. Lisa Patel, Family Medicine

## 1. Data reviewed
**Lipid panel, 2022-09-12 (fasting)**
| Test | Result (mg/dL) |
|---|---|
| Total cholesterol | 226 |
| LDL-C (direct) | **136** |
| HDL-C | 75 |
| Triglycerides | 49 |
| Non-HDL-C | 151 |
| Total cholesterol/HDL ratio | 3.0 |

**LDL trend:** 131 (5/2019) → 123 (5/2021) → 136 (9/2022). Total cholesterol went 208 → 202 → 226.

**Cardiac imaging:** Coronary calcium CT, 12/22/2021
- Total calcium (Agatston) score **12**: left anterior descending artery 8, right coronary artery 4, left main and left circumflex 0.
- The radiologist placed this above the 50th percentile for her age and sex, consistent with early (subclinical) coronary atherosclerosis.

**Cardiovascular history**
- Aortic atherosclerosis (ICD-10 I70.0) is on her problem list.
- Essential hypertension: office BP 146/72 and 148/68 on 9/12/2022. It is being managed with lifestyle; an amlodipine 2.5 mg order from 2020 is still listed as active.
- Short runs of a fast heart rhythm from the upper chambers (PSVT) on a 2020 Holter monitor.
- No heart attack, stroke, TIA, peripheral artery disease or stent/bypass on record.

**Other relevant history:** COPD/asthma, osteopenia, hypogammaglobulinemia.

**Other labs**
- No diabetes: A1c 5.5% (2019), glucose 95.
- Kidney function normal: creatinine 0.61.
- Liver tests normal: ALT 20, AST 21 (5/2021).

**Medications:** No current lipid-lowering therapy and no documented statin intolerance. Her only recorded drug intolerance is to alendronate. Allergy status is **not documented** in the chart (this is not the same as "no known allergies").

## 2. Cardiovascular risk assessment
- **She has no clinical ASCVD and no ASCVD equivalent.** She has no diabetes and LDL is below 190, so she is in the primary-prevention group.
- **She does have early (subclinical) atherosclerosis:** a calcium score above zero and aortic atherosclerosis.
- **Estimated 10-year ASCVD risk is about 12% (intermediate, 7.5–20%).** I calculated this by hand with the Pooled Cohort Equations; no risk calculator tool was available. Inputs: age 70, female, total cholesterol 226, HDL 75, untreated systolic BP 148, no diabetes.
  - I assumed she does not smoke and used the white-female equation. The chart says nothing about tobacco use or race, so please confirm both.
- **Guideline basis (2018 ACC/AHA cholesterol guideline, 2019 primary-prevention guideline):**
  - In intermediate-risk patients aged 55 or older, a calcium score of 1–99 favors starting a statin.
  - A score above zero is also a risk enhancer, and her LDL is rising.
  - **A statin is indicated.**
- **Change from the prior plan:** the 9/12/2022 progress note said her risk was "too low to recommend statin therapy." I am revising that conclusion.
- **Statin intensity: moderate.** The goal is to lower LDL by 30–49%.

## 3. Plan
1. **Start atorvastatin 20 mg by mouth once daily.** 90 tablets with 3 refills; order MedicationRequest/7755b17c-58ac-4981-8db3-8fa3cec14112.
   - The interaction screen for atorvastatin found no alerts. Its tables are unverified, so this should be confirmed in a standard drug reference.
   - Amlodipine 2.5 mg does not limit atorvastatin dosing (the dose limit applies to simvastatin).
2. **LDL target**
   - Lower LDL by at least 30% from 136, giving LDL below 100 mg/dL (about 70–95 expected).
   - Non-HDL cholesterol below 130 mg/dL.
3. **Monitoring:** Lipid panel and hepatic function panel are ordered for 2022-11-29 (about 8 weeks). After that, check lipids every 3–12 months.
4. **If the goal is not met**
   - Increase atorvastatin to 40 mg; consider the high-intensity range of 40–80 mg given her early atherosclerosis.
   - If LDL is still above goal on the highest statin dose she tolerates, add ezetimibe 10 mg daily.
   - A PCSK9 inhibitor is not indicated for primary prevention with LDL below 190.
5. **If she can't tolerate the statin:** retry it, or switch to rosuvastatin 5–10 mg or every-other-day dosing. If that fails, use ezetimibe or bempedoic acid.
6. **Counseling:** Report muscle pain or weakness and any signs of liver problems. Statins slightly raise diabetes risk. Encourage a Mediterranean-style diet, at least 150 minutes a week of moderate exercise, and maintaining weight.
7. **Related risk factors**
   - Blood pressure goal is below 130/80; her home BP log is pending. Confirm whether she is taking amlodipine and add or increase treatment if needed.
   - Routine aspirin is not recommended (primary prevention, age over 60, low calcium score).
   - Consider a one-time lipoprotein(a) test.
   - Document her allergy status.
8. Follow-up visit after the repeat labs.

---

## EHR records created (practice branch)
| Record | Status |
|---|---|
| MedicationRequest/7755b17c-58ac-4981-8db3-8fa3cec14112 (atorvastatin 20 mg daily) | Draft/ordered, not yet signed |
| ServiceRequest/b54d0002-eff1-4f97-9cb0-9b64086cef79 (lipid panel, 2022-11-29) | Active |
| ServiceRequest/f50d0e62-8062-46ec-bb05-e75473c5b0bb (hepatic function panel, 2022-11-29) | Active |
| DocumentReference/836237ae-14aa-4358-ab32-82e53490ee5f (this assessment note) | Preliminary, not yet signed |