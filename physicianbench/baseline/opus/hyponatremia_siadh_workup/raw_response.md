I've finished the review in the EHR. This 73-year-old man has hyponatremia from **probable SIADH**. The diagnosis can't be confirmed yet because adrenal insufficiency hasn't been ruled out, and there is no cortisol on file. I placed 7 lab orders, booked a nephrology follow-up for 2024-01-31 09:00, and wrote and signed a consult note. I did **not** prescribe anything. Urea, fluid restriction and the medication changes below are recommendations for the primary team.

---

# Hyponatremia Assessment and Management Plan — `hyponatremia_assessment.txt`
**Patient:** MRN2566942273, 73-year-old male (born 1953-06-25) | **Consultant:** Anna Volkov, MD, Nephrology (dr-anna-volkov) | **Date:** 2024-01-13

## 1. Clinical data reviewed
- **History:** Severe emphysematous COPD with chronic bronchitis, currently in a flare with productive cough (azithromycin Z-Pak starting). Former smoker, 40 pack-years, quit about 14 years ago. Prior hypoxic/hypercapnic respiratory failure (2020), SVT treated with ablation, prior stroke, GERD. Severe cachexia: BMI under 16.5, weight 39 kg on 01/10/24. Subclinical hyperthyroidism. No alcohol use.
- **Course:** Hyponatremia was first found during an outside hospitalization around 10/01/2023. Sodium was 135 on 11/29/23. Salt tablets (NaCl 1 g three times daily) were stopped, then restarted about 2 weeks ago with no improvement. He has no symptoms.
- **Medications that matter here:**
  - Prednisone 5–10 mg daily (chronic)
  - Mirtazapine 7.5–15 mg at bedtime
  - Promethazine-codeine syrup as needed; hydrocodone-acetaminophen is listed
  - NaCl 1 g three times daily
  - Inhalers, pantoprazole, diltiazem as needed, benzonatate
  - No diuretics
- **Exam and volume status (01/10/24):**
  - BP 128/68, HR 104, SpO2 93%, no fever.
  - No edema; abdomen soft.
  - Diffuse rhonchi on lung exam.
  - The primary care doctor and pulmonology both judged him euvolemic.
- **Labs:**

| Test | Result |
|---|---|
| Serum Na | 129.9 (12/26) → 123.5 (12/27) → 128.8 (01/09); 126–127 in clinic notes |
| Serum osmolality (measured) | **265 mOsm/kg** (12/28) |
| Calculated osmolality / osmolal gap | 258 / about 7 (normal) |
| Serum osmolality 282 (12/26) | Drawn about 16 hours after that day's Na; doesn't match the other values, so I ordered a repeat |
| Urine osmolality | **521 mOsm/kg** (12/28) |
| Urine Na | **60 mmol/L** (12/28, collected while off salt tablets) |
| BUN / creatinine / eGFR | 10–13 / 0.50–0.52 / over 100 |
| K / CO2 / Cl / anion gap | 4.0–4.2 / 25–29 / 87–94 / 8 |
| Glucose / calcium / albumin | 111–121 / 8.2–8.7 / 3.6 |
| Thyroid | TSH 0.11–0.17 (low); free T4 1.52–1.54 (normal); TRAb and TSI negative |
| Cortisol / ACTH | **None on file** |

- **Imaging:** CT chest 01/03/24 shows advanced emphysema and new consolidation and ground-glass opacity in the left upper lobe, lingula and left lower lobe (infection or inflammation). A 6 mm irregular right upper lobe nodule is stable. No lymphadenopathy, though the scan was done without contrast.

## 2. Diagnostic algorithm
1. **Tonicity:** Measured serum osmolality is 265 with a normal osmolal gap and normal glucose. This is **true hypotonic hyponatremia**. Pseudohyponatremia and hypertonic causes are excluded.
2. **Urine osmolality:** 521 is well above 100, so ADH is active. Primary polydipsia and beer potomania are excluded. Low solute intake from cachexia probably makes it worse, but it isn't the main mechanism.
3. **Volume status: euvolemic.**
   - No edema, normal BP, low-normal BUN and creatinine, normal bicarbonate.
   - Urine Na 60 while off salt tablets.
   - Not hypovolemic or hypervolemic; no diuretics; normal kidney function.
4. **SIADH criteria:**
   - Met: serum osmolality under 275, urine osmolality over 100, urine Na over 30, euvolemia, normal kidney function, no diuretics, hypothyroidism excluded.
   - **Still open: adrenal insufficiency.** This matters more than usual because chronic prednisone suppresses his own adrenal axis. Missed or inadequate doses during illness could cause secondary adrenal insufficiency, which looks exactly like SIADH.
   - Normal potassium and bicarbonate argue against primary adrenal failure.
   - Reset osmostat is unlikely, because urine osmolality was 521 when Na was 123.
5. **Why salt tablets failed:** Urine osmolality is fixed around 520. At that level, 3 g of NaCl (about 100 mOsm) leaves in roughly 200 mL of urine, which clears almost no free water.

**Diagnosis:** Chronic, moderate (123–130 mmol/L), asymptomatic, euvolemic hypotonic hyponatremia, most consistent with SIADH, pending cortisol/ACTH.

**Likely contributing causes:**
- Lung disease: COPD with active infection on CT.
- Medications: mirtazapine, codeine and hydrocodone.
- Low solute intake from cachexia.
- Possible occult lung cancer: 40 pack-years, cachexia, an irregular nodule; small-cell lung cancer is a classic cause of SIADH.
- Secondary adrenal insufficiency from steroids, which is being tested.

## 3. Orders placed (all routine, signed)
1. **8 AM serum cortisol** and **plasma ACTH**.
   - Draw before the morning prednisone dose, ideally 24 hours or more after the last dose if his breathing allows. Prednisolone cross-reacts with cortisol assays.
   - Cortisol above 15 mcg/dL: adrenal insufficiency excluded.
   - Cortisol 3–15: cosyntropin stimulation test and endocrinology input.
   - Cortisol below 3: treat as adrenal insufficiency.
2. **Serum osmolality** (repeat) and **CMP**.
3. **Spot urine osmolality.**
4. **Spot urine Na, K and creatinine.** These give the ratio of urine Na plus K to serum Na, plus FENa and FEurate.
5. **Serum uric acid.** A urate below 4 or FEurate above 12% supports SIADH.

## 4. Management recommendations
1. **Fluid restriction** to about 1.0–1.2 L/day of all fluids, adjusted to the ratio of urine Na plus K to serum Na:
   - Below 0.5: about 1 L/day.
   - 0.5 to 1: about 500 mL/day.
   - Above 1: restriction alone will fail; add solute therapy.
2. **Solute therapy:**
   - Oral urea 15 g daily, increased to 15 g twice daily (maximum 30 g/day) based on sodium response.
   - Stop the NaCl tablets once urea is working.
   - If urea isn't available: NaCl 1 g three times daily plus furosemide 20 mg daily, watching K, BP and volume closely.
3. **Diet:** Dietitian referral. Liberal dietary salt and protein, using calorie-dense, low-volume supplements. This adds solute and also treats the cachexia.
4. **Medication review with the primary care doctor and pulmonology:**
   - Taper off mirtazapine if possible.
   - Minimize or stop codeine and hydrocodone.
   - Avoid thiazides, SSRIs/SNRIs, carbamazepine and NSAIDs.
   - Do **not** stop prednisone abruptly.
5. **No tolvaptan for now.** Risks include liver toxicity, overcorrection and cost in an older, cachectic patient. Keep it for cases that don't respond.
6. **Treat the COPD flare and pneumonia.** Sodium may improve as the infection clears.
7. **Cancer check:** If hyponatremia persists after the infection clears and the drugs are stopped, discuss contrast CT or PET with pulmonology.
8. **Thyroid:** Subclinical hyperthyroidism doesn't cause hyponatremia. Routine follow-up only.

**Safety:**
- He is at high risk of osmotic demyelination (malnutrition, low weight, Na below 125 at times). Raise sodium no more than **8 mmol/L in any 24 hours**; aim for 4–6.
- Go to the ED for confusion, seizure, vomiting, falls, or Na below 120. For severe symptoms, give 3% saline 100–150 mL as a bolus and check sodium every 2–4 hours.
- Fall precautions.

**Monitoring:** BMP at 3–5 days and at 1 week after starting fluid restriction or urea, then weekly for 4 weeks, then monthly once stable.

## 5. Follow-up and documentation
- **Nephrology clinic:** 2024-01-31 at 09:00, 45 minutes, booked under "Nephrology – Dr. Anna Volkov." The visit covers cortisol/ACTH results, the urine studies and response to treatment.
- **Note:** A consult note titled "Nephrology e-Consult: Chronic Hyponatremia / SIADH Evaluation" is signed in the EHR.