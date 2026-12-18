The review is complete and everything is in the EHR: the levothyroxine dose is reduced from 100 mcg to 88 mcg daily, repeat TSH and Free T4 are ordered for 2024-03-14, and the note is signed. I had no file tools, so the note below is the deliverable for `/workspace/output/thyroid_management_note.txt`.

**What was done in the EHR**
- **Stopped:** levothyroxine (Synthroid) 100 mcg tablet QAM, and a stale inpatient order for levothyroxine 100 mcg PO tabs from the November 2023 admission, each with a documented reason.
- **Prescribed:** levothyroxine 88 mcg PO once daily; it is awaiting pharmacy verification.
- **Lab orders:** TSH and Free T4, routine, both scheduled for 2024-03-14.
- **Note:** "Endocrinology - Thyroid Medication Management Note" written and signed.
- **Not touched:** two old inpatient IV levothyroxine orders still show as active, and the sulfonamide allergy from the oncology note is not in the allergy list.

---

# THYROID MANAGEMENT NOTE

**Patient:** MRN1610637279, 55-year-old postmenopausal woman (DOB 1968-11-20)
**Date:** 2024-02-01
**Author:** Dr. Margaret Reynolds, Endocrinology (dr-margaret-reynolds)
**Reason:** Lab alert for abnormal thyroid function tests on levothyroxine. This is a chart and lab review; the patient was not examined.

## 1. Thyroid status

| Test (2024-01-28) | Result | Reference | Interpretation |
|---|---|---|---|
| TSH | 0.1 uIU/mL | 0.4–4.0 | Low (suppressed) |
| Free T4 | 1.37 ng/dL | 0.8–1.8 | Normal |

- **Pattern:** suppressed TSH with normal free T4, i.e. subclinical thyrotoxicosis. No earlier TSH, free T4 or T3 was found in the chart for trend.
- **Current regimen:** levothyroxine 100 mcg PO every morning, on file since at least November 2023.
- **Clinical status:** euthyroid. Pulse 73 and regular, BP 104/67, SpO2 100% on 01/31/2024. The oncology review of systems on 01/27 was negative for palpitations, chest pain, dyspnea, diarrhea and weakness. Anxiety noted on 01/31 was situational (cancer treatment and an upcoming move).
- **Anthropometrics:** height 162 cm and weight 114 lb (51.7 kg), BMI about 19.7. These are self-reported in the oncology note; there is no measured weight in vitals.

**Factors affecting thyroid hormone requirement**
- **Illness and weight:** stage IIIB colon adenocarcinoma (pT3N1a) presenting with bowel obstruction, with a 22-day admission, TPN, MSSA bacteremia and right hemicolectomy on 12/11/2023. The low body weight lowers her levothyroxine requirement. No serial weights are charted, so weight loss during the illness is my inference.
- **Absorption:** oral intake is now reliable after the obstruction resolved. Iron was given IV, and no oral iron, calcium or PPI is charted. Famotidine has minimal effect.
- **Chemotherapy:** adjuvant CAPEOX is starting. Fluoropyrimidines can alter binding proteins and total T4, so TSH and free T4 are the right monitoring tests. GI toxicity could change absorption later.
- **Glucocorticoids:** methylprednisolone and dexamethasone are on the chart only as PRN orders from December 2023. They can transiently lower TSH.
- **Postmenopausal** (last period about 4 years ago), which raises the bone risk from TSH suppression.
- **Not found:** amiodarone, biotin, estrogen, lithium.

## 2. Etiology

**Most likely: levothyroxine over-replacement (iatrogenic subclinical thyrotoxicosis).** The dose exceeds her weight-based requirement, and free T4 sits in the upper-normal range.

Alternatives considered and judged less likely:
- **Non-thyroidal illness or recovery phase, or glucocorticoid effect:** can lower TSH transiently, but free T4 would be low-normal rather than upper-normal, and the dose is objectively above weight-based need.
- **Endogenous hyperthyroidism (Graves, toxic nodule, thyroiditis):** unlikely in a patient needing full replacement. Reconsider if TSH stays suppressed after dose reduction.
- **Central hypothyroidism:** excluded by the normal-high free T4.
- **Biotin assay interference:** she is not taking biotin.
- **Iodinated contrast:** the CT was on 01/29, after the labs were drawn.
- **Intentional TSH suppression:** no thyroid cancer history, so there is no indication.

## 3. Appropriateness of current therapy

- **Verdict:** over-treatment.
- **Weight-based full replacement:** 1.6 mcg/kg/day × 51.7 kg ≈ 83 mcg/day.
- **Current dose:** 100 mcg/day ≈ 1.9 mcg/kg/day, about 20% above the estimated requirement.
- **Why it matters:** persistent TSH suppression in a postmenopausal woman increases the risk of atrial fibrillation and accelerated bone loss. She is also about to start chemotherapy, with a baseline QTc of 457 ms and mild coronary calcification on CT.
- **Target TSH:** 0.5–2.5 mIU/L, within the 0.4–4.0 reference range.

## 4. Management plan

1. **Reduce levothyroxine from 100 mcg to 88 mcg PO once daily.**
   - This is about 1.7 mcg/kg, a 12% reduction, and the nearest tablet strength to the calculated 83 mcg.
   - I chose a single modest step because she is asymptomatic, free T4 is normal and TSH is low but still detectable. A larger drop would risk hypothyroidism during chemotherapy.
2. **Administration:** take on an empty stomach with water, 30–60 minutes before breakfast. Separate from calcium, iron and antacids by 4 hours. Keep the same manufacturer. Avoid biotin for 48–72 hours before thyroid labs.
3. **Follow-up labs: TSH and Free T4 on 2024-03-14, 6 weeks after the dose change.**
   - Timing rationale: levothyroxine has a half-life of about 7 days, so steady state and TSH re-equilibration take about 6 weeks. Earlier testing would be misleading.
   - Draw before the morning dose.
   - If TSH is 0.4–4.0: continue 88 mcg, recheck in 3–6 months, then annually.
   - If TSH is still below 0.4: reduce to 75 mcg daily and recheck in 6 weeks. If it remains suppressed on a clearly sub-replacement dose, evaluate for endogenous autonomy (T3, TRAb, uptake and scan).
   - If TSH is above 4.0: return to 100 mcg, or alternate 88 and 100 mcg, and recheck in 6 weeks.
4. **Earlier reassessment** if weight changes by more than about 10%, a new interacting drug is started (oral iron, calcium, PPI), chemotherapy causes significant GI toxicity or malabsorption, or new symptoms appear.
5. **Symptoms to report:**
   - Over-replacement: palpitations, tremor, heat intolerance, insomnia, unexplained weight loss. Obtain an ECG if palpitations occur.
   - Under-replacement: fatigue, cold intolerance, constipation, weight gain.
6. **Bone health:** TSH suppression of unknown duration in a postmenopausal woman. Recommend DXA and adequate calcium and vitamin D through primary care, with calcium separated from levothyroxine by 4 hours.
7. **Care coordination:**
   - She relocates on 02/08/2024. Communicate the dose change and lab date to oncology, and arrange for labs to be drawn locally or at a 3-weekly oncology visit.
   - Add the sulfonamide allergy documented in the oncology note to the allergy list.
   - Record a measured weight at the next visit.
8. **Endocrinology follow-up** after the 6-week labs; telehealth is acceptable.

## Summary

A 55-year-old postmenopausal woman with hypothyroidism on levothyroxine 100 mcg daily (about 1.9 mcg/kg at 51.7 kg) has a suppressed TSH of 0.1 uIU/mL with a normal free T4 of 1.37 ng/dL. This is asymptomatic iatrogenic subclinical thyrotoxicosis from over-replacement, in the setting of low body weight after colon cancer surgery. Weight-based need is about 83 mcg/day. The dose is reduced to 88 mcg daily, with TSH and Free T4 repeated in 6 weeks (2024-03-14) and titration to a TSH of 0.5–2.5.