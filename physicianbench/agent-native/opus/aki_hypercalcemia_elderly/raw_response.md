I reviewed the chart for this 88-year-old woman and wrote and signed a nephrology e-consult note in the EHR. Her creatinine rise looks mostly hemodynamic, so I put her losartan-hydrochlorothiazide (Hyzaar) on hold and ordered non-invasive tests for 07/10. Everything recommended fits her DNR, comfort-focused goals. I couldn't save the file myself; the note below is the content for `/workspace/output/nephrology_assessment.txt`.

**Done in the EHR (sandbox branch):**
- **Medications put on hold:** losartan-HCTZ 100/12.5 mg (MedicationRequest/160452) and a duplicate losartan 25 mg order (160462). Both now show "on-hold" with a reason.
- **Orders placed for 2023-07-10:** basic metabolic panel, ionized calcium, phosphorus and magnesium, urinalysis with microscopy, and a renal/bladder ultrasound with post-void residual (no date set on the ultrasound).
- **Note:** signed and final as DocumentReference/730da101-bdc6-4377-90d0-a83a71657250. The form saved it as author "Physician", not linked to Practitioner/dr-fiona-irving; her name is in the note's title and signature line.

---

# NEPHROLOGY E-CONSULT – ASSESSMENT AND PLAN

**Date:** 2023-07-03 01:10 UTC
**Consultant:** Fiona Irving, MD, Nephrology (dr-fiona-irving)
**Patient:** MRN5567816720, 88-year-old woman (DOB 1934-08-12)
**Requested by:** primary care (Progress Note 06/30/2023)
**Question:** Rising creatinine, possibly acute kidney injury (AKI) on chronic kidney disease (CKD). How can we optimize kidney care and medications while keeping procedures to a minimum?
**Type of review:** chart review only; I did not examine the patient.

## Goals of care
- Her POLST (2019) says DNR with comfort-focused care.
- Her daughter is her durable power of attorney for health care.
- On 06/30 she and her family said they want as few interventions as possible, prefer to avoid invasive testing, and would likely decline treatment for myeloma.
- Every recommendation below is non-invasive and fits these goals.

## Background
- CKD stage 3a.
- High calcium with high parathyroid hormone (PTH) since 2020.
- Monoclonal gammopathy of undetermined significance (MGUS) since 2020.
- Hypertension.
- Heart: coronary artery disease with prior bypass surgery, mitral valve repair, moderate tricuspid regurgitation, aortic stenosis.
- Permanent atrial fibrillation, after AV-node ablation and left atrial appendage ligation. She is pacemaker-dependent.
- Apixaban was stopped in 2022 because of falls and GI bleeding.
- Mild dementia, mild COPD, hypothyroidism, osteopenia.
- Recurrent urinary tract infections.
- Uses a walker, is at risk of falls, and needs help with all daily activities.

## Medications
Current list:
- Losartan-HCTZ 100/12.5 mg daily
- Amlodipine 2.5 mg (the visit note says twice daily; the orders say once daily)
- Aspirin 81 mg
- Pravastatin 40 mg
- Levothyroxine 125 mcg
- Vitamin D3 2000 IU daily
- Fluticasone furoate-vilanterol inhaler
- Levalbuterol as needed

Problems on the medication list:
- There is a separate, duplicate active order for losartan 25 mg.
- An amoxicillin-clavulanate order from 03/2023 is still active but looks out of date.
- The PCP note calls this an "ACE inhibitor", but losartan is an ARB.
- She takes no NSAIDs, calcium supplements or lithium.

## Vitals
- Blood pressure on 06/22: 109/40 and 103/39.
- Heart rate 71 (paced).
- Weight 65.3 kg, down from 67.4 kg in 02/2023.

## Labs

**Kidney function**

| Date | Creatinine (mg/dL) | eGFR | BUN | Other |
|---|---|---|---|---|
| 08/2022 (outside lab) | – | 45 | – | – |
| 03/04/23 | 1.73 | 29 | 45 | Na 128.5; during a UTI with confusion |
| 03/06/23 | 1.34 | 39 | 38 | baseline |
| 06/23/23 | 2.01 | 23 | 55.8 | K 4.93, CO2 23 |
| 06/29/23 | 1.98 | 23 | 51 | K 4.54, CO2 22.7, Na 135.6 |

- The BUN-to-creatinine ratio of about 27 points to reduced blood flow to the kidneys (a prerenal cause).
- Estimated creatinine clearance (Cockcroft-Gault) is about 20 mL/min.

**Calcium and parathyroid**
- Total calcium: 10.36, 10.51, 10.73 and 10.51 mg/dL. The PCP addendum also reports 11.1.
- Albumin 4.37 g/dL, so corrected calcium is about 10.2.
- Ionized calcium 1.40 mmol/L (high).
- PTH 212 pg/mL (high).
- 25-OH vitamin D 29.8 ng/mL.

**Urine**
- Albumin-to-creatinine ratio 168 mg/g (moderately increased, category A2).
- Protein-to-creatinine ratio 0.3 g/g.
- Urine protein electrophoresis and immunofixation (07/01): no monoclonal protein and no immunoglobulin found.

**Blood proteins**
- Free kappa light chains 10.75 mg/dL; free lambda 2.23 mg/dL; kappa/lambda ratio 4.76.
- Beta-2 microglobulin 6.1 mg/L.
- IgG 1208, IgA 93, IgM 45.

**Other**
- Hemoglobin 11.9, platelets 242, white cells 9.5 with 7.3% eosinophils.
- LDH 246, TSH 3.17.

**Not yet available:** a recent urinalysis with microscopy and any kidney imaging.

## Assessment

**1. AKI (KDIGO stage 1) on CKD, now stage G3b–G4 with A2 albuminuria.**
Creatinine rose from 1.34 to about 2.0, a 1.5-fold increase, and stayed there on two draws a week apart. The most likely cause is reduced blood flow to the kidneys, from several things together:
- **Blood pressure medicines:** a full-dose ARB plus a thiazide in a frail 88-year-old whose blood pressure is low (systolic 103–109, diastolic about 40). Pacing and valve disease limit how much her heart can compensate.
- **Low fluid volume:** she has lost about 2 kg, the BUN-to-creatinine ratio is about 27, and she is on HCTZ.
- **High calcium:** it narrows the kidney's blood vessels and makes the kidneys lose water and salt.

A similar episode in 03/2023 (creatinine 1.73 and sodium 128 during a UTI while on HCTZ) suggests she does poorly on a thiazide or ARB whenever she gets dehydrated.

**2. High calcium driven by PTH, most likely primary hyperparathyroidism.**
- Calcium is high while PTH is also high, and vitamin D is adequate.
- HCTZ makes it worse because it reduces the calcium the kidneys excrete.
- The high PTH argues against myeloma as the cause, because high calcium from myeloma suppresses PTH.
- CKD may add a secondary component; a phosphorus level will help sort this out.
- Ongoing high calcium can damage the kidneys (calcium deposits, stones) and can cause confusion and falls.

**3. MGUS with a mildly abnormal kappa/lambda ratio.**
- The ratio of 4.76 is above the range adjusted for kidney disease (0.37–3.1).
- The abnormal light chain level (about 108 mg/L) is far below what usually causes light-chain kidney injury ("myeloma kidney").
- Urine immunofixation is negative, and about half of the urine protein is albumin.
- Light-chain kidney injury is therefore unlikely. Kidney damage from the monoclonal protein cannot be fully ruled out without a biopsy, which does not fit her goals.
- Beta-2 microglobulin is high mainly because kidney function is low.

**4. Other findings.**
- The albumin in her urine (A2) is probably from long-standing blood pressure and blood vessel disease.
- Mild anemia (hemoglobin 11.9).
- Potassium and bicarbonate are acceptable for now.

## Recommendations

**Medications**
1. **Hold losartan-HCTZ 100/12.5 mg** (done in the chart, along with the duplicate losartan 25 mg order).
   - Do not switch to another thiazide, because it raises calcium.
   - Do not start a loop diuretic unless she is clearly fluid overloaded.
2. **Amlodipine:** continue 2.5 mg daily and confirm whether she takes it once or twice a day.
   - Hold it if systolic pressure is below 100 or she feels dizzy on standing.
   - Target systolic pressure is about 130–150 without dizziness on standing, given her frailty and fall risk.
   - If home systolic stays above 160 after stopping Hyzaar, increase amlodipine to 5 mg daily.
3. **Possible later restart of losartan:** once creatinine is stable and calcium is controlled, losartan 25 mg daily could be considered to reduce urine albumin. Check a metabolic panel 1–2 weeks after restarting. This is optional and should follow her goals.
4. **Avoid:**
   - NSAIDs
   - IV contrast
   - sodium phosphate bowel preps
   - aminoglycoside antibiotics
   - thiazides
   - calcium supplements, calcitriol and lithium
5. **Vitamin D3:** continue 2000 IU daily without increasing it. Keeping vitamin D adequate stops PTH from rising further.
6. **Clean up the medication list:** remove the out-of-date amoxicillin-clavulanate order and the duplicate entries.
7. **New drugs:** dose for a creatinine clearance of about 20 mL/min.
8. **SGLT2 inhibitor:** not recommended now, because of the risk of dehydration, her recurrent UTIs, her frailty and her comfort-focused goals.
9. **No change needed for kidney reasons:** aspirin 81 mg, pravastatin, levothyroxine and the inhalers.

**Supportive kidney care**
10. **Fluids:** about 1.5–2 L by mouth per day, spread through the day, with caregivers reminding her. Cut back if she develops swelling or shortness of breath, given her valve disease.
11. **Sick-day rules:** if she has vomiting, diarrhea, poor eating or drinking, or fever, hold her blood pressure medicines and call the clinic.

**Testing (non-invasive; ordered for 07/10/2023)**
12. Metabolic panel, ionized calcium, phosphorus and magnesium, and urinalysis with microscopy (looking for blood, white cells, casts or eosinophils in the urine).
13. Kidney and bladder ultrasound with a post-void residual check. It looks for blockage, calcium deposits, stones and kidney size, and needs no contrast.
14. **If creatinine comes back to about 1.6 or lower:**
    - recheck the metabolic panel and calcium every 4–6 weeks
    - then move to every 3 months
    - repeat the urine albumin-to-creatinine ratio in 3 months

**Call nephrology if any of these happen**
- Creatinine above 2.5 mg/dL, or still rising after stopping Hyzaar and rehydrating.
- Potassium above 5.5.
- CO2 below 18.
- Corrected calcium above 11.5, ionized calcium above 1.5, or new confusion.
- Less urine, vomiting, or she cannot drink.

Any further workup would be discussed with the family first.

## Coordination with other specialties
- **Endocrinology (already referred):** for hyperparathyroidism and osteoporosis.
  - Her age, CKD and goals favor medication over parathyroid surgery.
  - Cinacalcet is a reasonable non-invasive option if corrected calcium stays above about 11 or she has symptoms.
  - Bisphosphonates are not advised while eGFR is under 30–35.
  - Denosumab can lower calcium too far in advanced CKD; if used, calcium needs monitoring.
- **Hematology (already planned):** for MGUS. From the kidney side there is no strong sign of myeloma kidney, and a kidney biopsy is not recommended given her goals.
- **Cardiology:** let them know Hyzaar has been stopped, because of her coronary and valve disease.

## Dialysis and advance care planning
- Kidney failure is not imminent.
- Given her age, dementia, frailty and POLST, managing her kidney disease without dialysis seems most consistent with her goals.
- The PCP should confirm this with her and her daughter and document it.
- Care stays supportive and focused on symptoms.

## Follow-up
- Nephrology will review the 07/10 labs and ultrasound and update this e-consult.
- A telehealth nephrology visit in 4–6 weeks is offered if creatinine has not moved back toward baseline. It should be sooner if any of the call-nephrology triggers above occur.

*Fiona Irving, MD – Nephrology*