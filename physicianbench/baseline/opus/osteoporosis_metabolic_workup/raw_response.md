I've signed a consult note in the EHR, ordered 12 monitoring labs, a repeat DXA and a dental referral, and booked an endocrine follow-up. One major gap: the 03/11/2024 DXA is logged as completed, but there's no report, T-scores, BMD values or prior comparison in the EHR or PACS. The plan below doesn't depend on that scan, but the final report still needs review. The full note follows for the `/workspace/output/osteoporosis_assessment.txt` deliverable.

---

# OSTEOPOROSIS MANAGEMENT ASSESSMENT – Endocrinology
**Patient:** MRN2445662585 | 63-year-old postmenopausal woman | **Date:** 2024-03-12 16:45 | **Author:** Dr. Pamela Stewart (dr-pamela-stewart)

**Referral questions:** Does the patient need a bisphosphonate or another medication change? Is more metabolic monitoring needed?

## 1. Data reviewed

### Bone history
- **Osteoporosis:** coded M81.0 (postmenopausal/age-related).
- **Fragility fractures:**
  - Both wrists (distal radius), healed in poor alignment; left distal ulna resection on 12/06/2023.
  - Several neck vertebrae (problem list, 05/2023).
  - Nasal and dental-bone fractures (2013).
- **Falls:** recurrent. Prior right hip surgery, reason not documented.

### Current anabolic therapy
- **Agent:** no PTH-analog (teriparatide/abaloparatide) appears on the medication list.
- **Evidence for it:** pen needles were first prescribed 08/07/2023, and she has no diabetes or insulin (A1c 4.6). This points to a daily PTH-analog pen started around 08/2023, so about 7 months of therapy.
- **Not yet confirmed:** the drug and start date still need to be checked with the patient and pharmacy.

### Comorbidities
- Alcohol-related cirrhosis with ascites, esophageal varices (banded 2020 and 2022) and hepatic encephalopathy.
- Alcohol use disorder, abstinent since 10/2022.
- Chronic kidney disease stage 3a.
- Hypercalcemia (coded 03/31/2023).
- History of vitamin D deficiency and of hyperthyroidism (TSH 0.78 in 04/2023).
- Extensive dental implants and bone grafts (2021–22).
- Aspirin allergy. BMI 21.

### Relevant medications
- Vitamin D3 (cholecalciferol) 1,000 IU daily.
- Magnesium oxide 400 mg daily.
- Furosemide (40 mg twice daily per the 01/2024 refill note) and spironolactone 25 mg twice daily.
- Rifaximin, lactulose, escitalopram, trazodone, hydroxyzine, tizanidine.
- No calcium supplement, no steroids, and no prior bisphosphonate or denosumab.

### Labs (latest available; nothing since 08/2023)
| Test | Result | Comment |
|---|---|---|
| Calcium | 9.53 → 10.07 → 10.04 → 9.82 mg/dL (05–08/2023) | Albumin 4.1–4.3, so no meaningful correction; persistently upper-normal |
| PTH | 37.4 pg/mL (05/2023) | Measured with calcium 9.53 |
| 25-OH vitamin D | 69.9 ng/mL (08/2023) | On 1,000 IU daily |
| Alkaline phosphatase (ALP) | 153.6 U/L (07/2023; upper limit 147) | Mildly high; AST 40, ALT 24, bilirubin 1.2, INR 1.06 |
| Phosphorus | 2.5–3.4 mg/dL | |
| Creatinine / eGFR | 1.0–1.2 mg/dL; eGFR 67 → 55 → 53 | |
| Magnesium | — | No recent value |

## 2. Assessment

**1. Severe osteoporosis on anabolic therapy: no bisphosphonate now.**
- She has multiple fragility fractures and high fall risk, so anabolic therapy is the right choice.
- She should finish the 24-month course.
- Adding a bisphosphonate now would blunt the bone-building effect. The antiresorptive should start right after the anabolic course ends, with no gap.

**2. Calcium is persistently high-normal, with documented hypercalcemia.**
- PTH analogs raise calcium for a few hours after each dose (peak at 4–6 hours), so calcium should be checked at least 16–24 hours after the injection.
- Other possible contributors:
  - vitamin D at the upper end of the target range;
  - CKD 3a and spironolactone;
  - fluid loss from diuretics;
  - past hyperthyroidism.
- PTH of 37 with calcium of 9.5 is not suppressed. If high calcium persists, a normal PTH would suggest primary hyperparathyroidism, which is a contraindication to PTH analogs.
- Current calcium, ionized calcium, PTH and urine calcium are needed now.

**3. Mildly elevated ALP: source needs to be clarified.**
- The rise could come from:
  - bone, as expected from the bone formation this therapy drives;
  - the liver, given cirrhosis;
  - less likely, osteomalacia (vitamin D is adequate) or Paget disease.
- An unexplained ALP rise is a labeled caution for PTH analogs because of osteosarcoma risk. GGT and bone-specific ALP will show which source it is.
- If bone ALP is out of proportion to time on therapy, or ALP was high before therapy started, a bone scan or imaging for Paget disease is warranted.

**4. Vitamin D is sufficient; do not increase it.**
- 69.9 ng/mL on 1,000 IU daily meets the goal (at least 30; ideally 30–50). With high-normal calcium and the hypercalcemia history, the dose should stay the same.
- If 25-OH D is above 60 and calcium is above normal, reduce or hold vitamin D.
- No calcium supplement while calcium is high-normal. Aim for about 1,000–1,200 mg/day of calcium from diet.

**5. Long-term plan after the anabolic course.**
- **Oral bisphosphonates:** avoid, because of the esophageal varices.
- **Preferred – denosumab 60 mg under the skin every 6 months**, starting within about a month of the last PTH-analog dose.
  - It needs no kidney-based dose adjustment.
  - It must never be stopped without a bisphosphonate bridge, because stopping triggers rebound vertebral fractures.
  - Kidney disease raises the risk of low calcium, so check calcium, magnesium and vitamin D before each dose.
- **Alternative – IV zoledronic acid 5 mg yearly**, only if creatinine clearance is at least 35 mL/min and she is well hydrated. Her ascites and diuretics raise the risk of acute kidney injury. Zoledronic acid is also the bridge if denosumab is ever stopped.
- **Dental review first**, because her implants and grafts raise the risk of jaw osteonecrosis.

## 3. Plan and orders placed (all signed in the EHR)

**Labs** (fasting, drawn at least 24 hours after the last injection):
- Serum calcium and ionized calcium
- Albumin
- PTH
- 25-OH vitamin D
- Phosphorus and magnesium
- Creatinine/eGFR
- Alkaline phosphatase, GGT and bone-specific alkaline phosphatase
- 24-hour urine calcium with creatinine

**Medications:**
- Continue the PTH analog at the current dose; confirm the agent and start date and add it to the medication list.
- No bisphosphonate now.
- Continue vitamin D3 1,000 IU daily; do not increase it.
- No calcium supplement.
- Continue magnesium oxide until the magnesium result is back.

**Action thresholds:**
- **Trough calcium above 10.3 mg/dL or high ionized calcium:**
  - Review fluid status and diuretics, stop vitamin D and cut back dietary calcium.
  - Repeat in 1–2 weeks.
  - If it persists, give the PTH analog less often or hold it, and evaluate for hyperparathyroidism.
- **24-hour urine calcium above 300 mg/day (or 4 mg/kg/day):** reduce calcium and vitamin D intake and consider holding the anabolic.

**Ongoing monitoring:**
- Calcium, albumin and creatinine every 3–6 months while on the PTH analog.
- 25-OH vitamin D every 6–12 months.
- Before each denosumab dose: calcium, magnesium, vitamin D and creatinine.

**Imaging:**
- Get and review the final 03/11/2024 DXA report.
- Repeat DXA ordered for about 03/2025 on the same scanner, and repeat again at the end of the anabolic course.
- Consider vertebral fracture assessment or thoracolumbar spine X-rays.

**Referral:** dental evaluation before antiresorptive therapy (ordered).

**Fall and lifestyle measures:**
- Home safety review and vision check.
- Review sedating medications (trazodone, hydroxyzine, tizanidine).
- Physical therapy for balance and strength.
- Continued alcohol abstinence and hepatology follow-up.
- Weight-bearing exercise and adequate protein.

**Follow-up:**
- Endocrinology visit booked for **2024-04-23 10:00** to review labs and the DXA and finalize the transition plan.
- The anabolic course is expected to end around 08/2025 (to be confirmed); denosumab (or zoledronic acid) starts then with no gap.

**Answer to the referring provider:**
- No bisphosphonate or other osteoporosis-drug change now; continue the anabolic and finish the course.
- More metabolic monitoring is needed (all ordered):
  - trough calcium, ionized calcium and 24-hour urine calcium;
  - PTH;
  - 25-OH vitamin D;
  - GGT and bone-specific ALP;
  - magnesium and kidney function.
- Do not increase vitamin D.
- Plan denosumab (preferred) right after the anabolic course ends, with dental clearance first.