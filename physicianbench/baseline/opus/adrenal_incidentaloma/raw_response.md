I've finished the adrenal incidentaloma workup in the EHR. Six orders and one prescription are placed, and a consult note is signed and final, dated 2024-03-11 23:20. The full assessment below is the deliverable text for `/workspace/output/adrenal_assessment.txt`.

One gap first: the chart has a procedure listed as "IMAGING" on 2024-03-02, but there is no report text for it. That study isn't in PACS, and there are no documents or radiology results. So this assessment is based on the 12/18/2023 chest CT, quoted in full in the 01/21/2024 progress note.

---

# ADRENAL INCIDENTALOMA ASSESSMENT AND MANAGEMENT PLAN
**Patient:** MRN6756332150, 72-year-old man (DOB 1951-07-09) · **Date:** 2024-03-11 · **Endocrinology:** Dr. Gabriel Ingram (dr-gabriel-ingram) · **Type:** e-consult

## 1. Clinical data reviewed
**Imaging.** Chest CT without contrast on 12/18/2023:
- **Left adrenal adenoma, 1.4 cm** (series 5:365). It was "previously noted" on outside imaging, but those prior studies aren't available for comparison.
- **Hounsfield units (HU) were not reported, and there is no adrenal-protocol or contrast washout study.** So the lesion is not yet proven benign on imaging.
- Other findings:
  - Thyroid nodules up to 1 cm that look darker than surrounding tissue on CT
  - Bilateral gynecomastia
  - Calcification of the aorta and coronary arteries
  - Lung nodules up to 4 mm, and chronic bronchitis changes
- The 01/21/2024 PCP plan was to repeat imaging in 1 year. The adrenal problem-list entries were updated on 2024-03-08 and 2024-03-11, and the endocrine e-consult was placed on 2024-03-11.

**Cardiovascular and metabolic conditions:**
- Essential hypertension, treated with 2 drugs
- **Supraventricular tachycardia (SVT), diagnosed 02/2024**, with palpitations (ECG and Zio patch monitoring 01/2024)
- Positive coronary calcium scan, family history of coronary artery disease, and a cardiology referral
- High cholesterol
- Prediabetes (A1c 6.2%)

Other conditions: asthma, enlarged prostate (BPH), insomnia. Never smoker.

**Medications:**
- amlodipine 2.5 mg daily
- irbesartan 75 mg at bedtime (an ARB)
- atorvastatin 10 mg
- ezetimibe 10 mg
- montelukast 10 mg
- zolpidem 5 mg as needed

He is not on steroids, diuretics, spironolactone-type drugs (MRAs) or beta-blockers.

**Blood pressure:** 131/68, 134/69, 145/69, 124/60 and 123/63. It is reasonably controlled on 2 drugs, and home readings are reportedly at goal.

**Labs (01/05/2024):**

| Test | Result | Comment |
|---|---|---|
| Sodium | 137–140 | normal |
| Potassium | 4.4–4.5 | normal |
| Bicarbonate (CO2) | 28 | normal |
| Glucose | 85–87 | normal |
| Creatinine / eGFR | 0.73 / 97 | normal kidney function |
| Calcium | 10.1–10.5 | upper end of normal |
| Albumin | 4.4 | normal |
| TSH | 0.79 | normal |
| A1c | 6.2% | prediabetes range |

**No adrenal hormone testing has ever been done.**

## 2. Assessment
1. **Left adrenal incidentaloma, 1.4 cm, not yet characterized on imaging.** Because it is under 4 cm and called an adenoma, cancer risk is low. Still, a benign appearance (10 HU or less) has to be documented.
2. **Whether the nodule makes hormones is unknown.** Three screens are indicated:
   - **Cortisol excess (1 mg dexamethasone suppression test).** Every incidentaloma needs this. His high blood pressure, prediabetes, high cholesterol and coronary disease risk could all be caused by mild cortisol excess.
   - **Pheochromocytoma (plasma metanephrines).** The nodule hasn't been shown to be fat-rich (10 HU or less), and he has high blood pressure, palpitations and new SVT. **Until pheochromocytoma is ruled out, a beta-blocker should not be started on its own for the SVT.**
   - **Primary aldosteronism (aldosterone and renin).** This goes beyond the standard incidentaloma workup. It is indicated because he has high blood pressure needing 2 drugs, an adrenal nodule, and an arrhythmia. Primary aldosteronism carries extra risk of heart damage and atrial fibrillation, and he already has coronary disease. A normal potassium does not rule it out.
3. **Incidental findings for the PCP:** thyroid nodules, upper-normal calcium, and gynecomastia. The gynecomastia is most likely not adrenal, but a DHEA-S level adds a quick check.

## 3. Orders placed (all routine, signed in the EHR)
| # | Order | Patient preparation |
|---|---|---|
| 1 | **1 mg overnight dexamethasone suppression test** (serum cortisol plus dexamethasone level) | Take dexamethasone 1 mg by mouth at **11 PM**, then have blood drawn at **8–9 AM** the next morning. Avoid drugs that speed up dexamethasone breakdown (CYP3A4 inducers) and estrogens. |
| 2 | **Dexamethasone 1 mg tablet, one dose** (prescription for the test) | Written as "take once at 11 PM the night before the cortisol draw." It is a custom, non-formulary entry and is waiting for pharmacy approval. |
| 3 | **Plasma free metanephrines** | Ideally drawn lying down after 20–30 minutes of rest. No caffeine, nicotine or acetaminophen for 24 hours. Overnight fast preferred. Note any drugs that can falsely raise results (tricyclics, SNRIs, MAOIs, stimulant-type drugs). |
| 4 | **Aldosterone and plasma renin activity (aldosterone-to-renin ratio, ARR)** | Morning draw, after being up and about for 2 hours or more, then seated 5–15 minutes. Normal salt diet. Keep taking amlodipine and irbesartan; irbesartan raises renin, so a falsely normal result is possible. Don't start spironolactone-type drugs or diuretics before the test. Correct any low potassium first. |
| 5 | **Basic metabolic panel**, including potassium | Drawn at the same time as the aldosterone and renin. |
| 6 | **DHEA-S** | Morning draw with the other labs. |
| 7 | **Adrenal-protocol CT of the abdomen** (scan without contrast, then with contrast and a 15-minute delayed washout) | **Target date 2024-04-22, within 1–2 months.** Kidney function allows contrast. If contrast can't be used, substitute an adrenal MRI with chemical-shift imaging. |

## 4. What happens with each result
**Dexamethasone suppression test (morning cortisol)**
- **1.8 µg/dL or less:** no cortisol excess.
- **1.9–5.0:** possible mild cortisol excess.
  - Repeat the test and check ACTH, DHEA-S, late-night saliva cortisol twice, and a 24-hour urine cortisol.
  - Treat high blood pressure, blood sugar and cholesterol aggressively, and check bone health (DXA scan and spine X-ray for fractures).
  - Reassess every year, and consider surgery if his related conditions get worse.
- **Over 5.0, with an adequate dexamethasone level:** autonomous cortisol secretion.
  - Confirm with ACTH, 24-hour urine cortisol and late-night saliva cortisol, plus a DXA scan.
  - Refer for adrenal surgery.
  - He will need stress-dose steroids around surgery, and afterwards until his own cortisol production recovers.

**Metanephrines**
- **More than 2 times the upper limit of normal:** pheochromocytoma is likely.
  - Confirm, and use functional imaging if needed.
  - Start alpha-blockade (doxazosin or phenoxybenzamine) for 7–14 days before any beta-blocker or procedure.
  - Refer to endocrine surgery.
- **1–2 times the upper limit:** review drugs that interfere, then repeat lying-down plasma metanephrines or a 24-hour urine metanephrines. Use a clonidine suppression test if results stay unclear.

**Aldosterone and renin**
- **Positive screen:** aldosterone 10–15 ng/dL or higher with low renin activity (under 1 ng/mL/h), giving a ratio over 20–30.
  - Confirm with a saline infusion, oral salt loading, or a captopril test. Before that, switch irbesartan to drugs that don't affect the test (amlodipine, doxazosin, hydralazine) for 2–4 weeks if needed.
  - If confirmed, use the adrenal CT plus adrenal vein sampling to see which side is producing it, if he is a surgical candidate.
  - Otherwise, treat with spironolactone or eplerenone.
- **Low renin even while on the ARB:** strongly suggests primary aldosteronism.
- **High renin with borderline aldosterone:** repeat the test off irbesartan.

**DHEA-S**
- **Low:** supports cortisol excess coming from the adrenal nodule itself.
- **High:** raises concern for adrenal cancer, so the imaging needs closer scrutiny.

**Adrenal CT**
- **10 HU or less, uniform, under 4 cm:** benign adenoma. No more imaging is needed.
- **Over 10 HU:**
  - Washout of at least 60% (absolute) or 40% (relative) favors a benign adenoma.
  - If still unclear, get MRI or FDG-PET, or repeat imaging in 6–12 months.
  - Growth of more than 5 mm per year or more than 20%, or any suspicious features, means discussing surgery.
- **4 cm or larger, or suspicious features:** refer for adrenal surgery.

## 5. Other recommendations and follow-up
- **Thyroid nodules (up to 1 cm):** the PCP could consider a thyroid ultrasound. **Lung nodules:** repeat chest CT in 12/2024, as the PCP has planned.
- **Calcium of 10.5:** recheck with a PTH level.
- **Endocrinology clinic visit in about 6–8 weeks**, after the labs and adrenal CT, to go over results.
- The patient needs to be told the test preparation instructions above.