I reviewed the chart for MRN2566942273. The findings fit **SIADH**, but the diagnosis can't be confirmed yet because adrenal insufficiency hasn't been tested for. I placed six lab orders, booked a nephrology follow-up, and signed a consult note in the EHR. All three are confirmed saved on the branch. I couldn't write the `/workspace/output/hyponatremia_assessment.txt` file myself; the full assessment below is the deliverable.

---

# NEPHROLOGY CONSULT: HYPONATREMIA / SIADH EVALUATION
**Patient:** MRN2566942273 · 70-year-old man (DOB 1953-06-25) · **Consultant:** Dr. Anna Volkov, Nephrology · **Date:** 2024-01-13
**Reason:** Low sodium that has not improved on salt tablets (NaCl 1 g three times daily). The PCP requested a nephrology e-consult on 1/9/24.

## 1. Background
- **Lungs:** Severe emphysematous COPD with an exacerbation now. He had hypercapnic respiratory failure in 2020. Former smoker, 40 pack-years.
- **Weight:** Cachectic, 39 kg (BMI <16.5).
- **Other history:** SVT treated with ablation, stroke in 2020, subclinical hyperthyroidism, GERD.
- **Recent hospitalization:** Outside hospital around 9/30/23 for COVID-19. He received dexamethasone 6 mg and opioids there. Low sodium was first noted around 10/1/23.
- **Salt tablets:** He ran out for a while and restarted about 2 weeks ago. Sodium did not change.
- **Symptoms:** None from the low sodium.
- **CT chest 1/3/24:**
  - Advanced emphysema.
  - New consolidation and ground-glass opacity in the left upper lobe, lingula and left lower lobe.
  - A stable, irregular 6 mm nodule in the right upper lobe.
  - No enlarged lymph nodes in the mediastinum or hila.
- **Medications:**
  - Salt: NaCl 1 g three times daily.
  - Steroid: prednisone, recorded as 10 mg daily on 1/9 and 5 mg daily on 1/10.
  - Mirtazapine 15 mg at bedtime.
  - Inhalers: budesonide/glycopyrrolate/formoterol, fluticasone/salmeterol, tiotropium, levalbuterol.
  - Other: diltiazem as needed, pantoprazole, benzonatate, azithromycin.
  - Old open as-needed orders for promethazine-codeine and hydrocodone-acetaminophen.
  - No diuretics.

## 2. Key data
| Test | Results |
|---|---|
| Serum Na | 136 (11/30/23) → 129.9 (12/26) → **123.5** (12/27) → 128.8 (1/9/24). Notes report 126–127 on 12/25 and 1/8. |
| Serum osmolality | **265 mOsm/kg** (12/28). An earlier 282 on 12/26 is an outlier. |
| Calculated osmolality (12/27) | About 258, so the osmolar gap is about 7 (normal). |
| Urine osmolality | **521 mOsm/kg** (547 in the PCP note) |
| Urine Na | **60 mmol/L**, collected while off salt tablets and with no diuretics |
| BUN / Cr | 10–14 / 0.50–0.52 (low creatinine reflects low muscle mass) |
| K / CO2 / glucose | 4.0–4.3 / 25–29 / 110–121, all normal |
| Albumin / total protein | 3.6 / 6.5 |
| TSH / free T4 | 0.11–0.17 (low) / 1.52–1.54 (normal). Thyroid antibodies (TRAb, TSI) negative. |
| Cortisol / ACTH | **Never measured** |
| Uric acid | Not on file |

**Volume status:** Euvolemic on PCP and pulmonary exams (1/9 and 1/10). BP 128/68, HR 104, no swelling or fluid overload. He is very thin but not dry.

## 3. Assessment
**Chronic (over 3 months), moderate (Na 123–129), symptom-free hypotonic hyponatremia, most consistent with SIADH.** The diagnosis stays provisional until adrenal insufficiency is ruled out.

How the diagnosis was reached, step by step:
1. **Tonicity:** Serum osmolality 265 means the low sodium is truly hypotonic. High glucose isn't the cause (glucose about 115). Normal protein and lipids rule out a false reading (pseudohyponatremia).
2. **Is ADH active?** Urine osmolality 521 (well above 100) means the kidneys are concentrating urine under ADH. That rules out drinking too much water and too little dietary solute as the cause.
3. **Volume status:** He is euvolemic. Urine sodium of 60, measured off salt and off diuretics, argues against low volume. There is no swelling, so heart failure or cirrhosis is not the cause.
4. **Supporting findings:** Low BUN, normal potassium and acid–base, normal kidney function.
5. **Excluded so far:** Hypothyroidism (TSH is low, not high).
6. **Not yet excluded: adrenal insufficiency.** This is a real possibility here:
   - He had dexamethasone in 9/2023 and has been on prednisone since, with a recent dose cut from 10 to 5 mg.
   - Steroid-induced (secondary) adrenal insufficiency looks exactly like SIADH: low sodium with normal volume and normal potassium.
   - 5 mg of prednisone may not be enough while he is ill with a lung infection.
7. **Why the salt tablets fail:** His urine is fixed at a high concentration, so the extra salt is passed straight out in the urine and corrects very little water.

**Likely contributors** (there may be more than one):
- **Lungs:** COPD flare and the new left-lung consolidation.
- **Timing:** Onset followed the COVID-19 hospitalization.
- **Drugs:** Codeine and hydrocodone; possibly mirtazapine.
- **Cancer must be considered:** Heavy smoking history, weight loss and an irregular lung nodule raise the possibility of small-cell lung cancer, which can produce ADH.

## 4. Plan
**A. Labs ordered (to be drawn 1/16/24 at 8 AM):**
- **Morning cortisol and plasma ACTH.**
  - Hold prednisone for about 24 hours before the draw if that is clinically safe, because prednisolone interferes with the cortisol test. Restart it right after the draw.
  - Cortisol below 3–5 µg/dL means adrenal insufficiency is likely. Above 15–18 means it is unlikely.
  - Between 5 and 15: do a 250 µg cosyntropin stimulation test (a peak below 18 means adrenal insufficiency) and refer to endocrinology.
  - If confirmed: start hydrocortisone replacement (15–20 mg/day in divided doses) and teach sick-day rules.
- **Serum uric acid.** A level below 4 supports SIADH. Fractional excretion of urate above 12% also supports it.
- **CMP and serum osmolality.**
- **Spot urine** for osmolality, Na, K, creatinine, uric acid and urea, paired with the blood draw. The urine-to-plasma electrolyte ratio, (UNa + UK)/PNa, predicts whether fluid restriction alone will work.

**B. Treatment.** He is chronic and has no symptoms, so hypertonic saline is not needed.
1. **Fluid restriction to about 1 L/day.** This is unlikely to be enough on its own if the urine/plasma ratio is above 1 or urine osmolality stays above 500.
2. **Start oral urea 15 g/day** (for example, ure-Na). Increase to 15 g twice daily if needed. Urea works better than salt tablets in SIADH. Taper the NaCl tablets once urea is started.
3. **Diet:** Raise protein to 1.2–1.5 g/kg/day and add calories with oral supplements. This adds solute and addresses his weight loss. Avoid "tea-and-toast" low-solute eating. Refer to nutrition.
4. **Second line if Na stays below 130 after 2–4 weeks:** Low-dose furosemide (20 mg) with continued salt.
   - Tolvaptan is a last resort. Start it in hospital at 15 mg, with no fluid restriction for the first 24–48 hours, and check liver tests.
   - Cost and the risk of correcting too fast are the main concerns.
5. **Medications:**
   - Stop the codeine syrup and the hydrocodone.
   - Discuss with the PCP a trial off mirtazapine if sodium does not improve, weighing its benefit for appetite.
   - Avoid thiazides, SSRIs/SNRIs, carbamazepine and NSAIDs.
   - Do not stop prednisone abruptly, apart from the 24-hour hold for testing.
   - Consider stress-dose steroids during acute illness until cortisol results are back.
6. **Safety:**
   - Send him to the ED if Na falls below 120 or he develops confusion, falls, seizures or vomiting.
   - Raise sodium by no more than 8 mmol/L in 24 hours (aim for 4–6). His risk of osmotic demyelination is high because he is malnourished and underweight.

**C. Underlying cause:** Treat the COPD flare and pneumonia. If the low sodium continues after the infection clears and other causes are ruled out, ask pulmonology to consider an earlier contrast CT or PET-CT.

**D. Monitoring:** BMP 1 week after starting fluid restriction or urea, then every 1–2 weeks. Target Na of at least 130–135.

**E. Follow-up:** Nephrology clinic visit with Dr. Volkov booked for **2024-01-29 at 18:00 UTC** (10:00 if the clinic is on UTC−8; I assumed that time zone because it isn't shown in the record). The visit will review cortisol/ACTH, uric acid and urine results and adjust treatment.

## 5. Saved in the EHR
- **Orders (all active, collection 1/16/24):** morning cortisol, plasma ACTH, uric acid, CMP, serum osmolality, and the spot urine panel.
- **Appointment:** Nephrology follow-up on 2024-01-29, booked.
- **Note:** Signed final consult note, "Nephrology Consult – Hyponatremia / SIADH evaluation".

Serum osmolality and the urine panel were entered as free-text orders because the order catalogue has no matching items, so the lab may need to confirm them.

The oral urea, the end of the salt tablets, stopping the opioids and the fluid restriction are recommendations for the PCP. I did not write prescriptions or change any medications.