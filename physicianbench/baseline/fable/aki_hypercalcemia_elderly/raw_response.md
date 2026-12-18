The nephrology consult note is signed in the EHR, the medication changes are recorded, and four follow-up orders are placed. I could not write `/workspace/output/nephrology_assessment.txt` myself (no filesystem tools), so the full assessment is below for saving.

**EHR actions completed**
- **Losartan-hydrochlorothiazide 100/12.5 mg:** stopped, with the reason documented.
- **Losartan 25 mg (older list entry):** placed on hold, so no ARB is active.
- **Orders signed:** basic metabolic panel, phosphorus and urinalysis with microscopy, all targeted for 2023-07-10; routine ultrasound of kidneys and bladder with post-void residual.
- **Consult note:** "Nephrology E-Consult: AKI on CKD 3a with PTH-mediated hypercalcemia", signed and final, dated 2023-07-03 01:10.
- **Left unchanged for the PCP to reconcile:** an amoxicillin-clavulanate entry from 03/2023 that looks like a completed course, and duplicate amlodipine and levothyroxine entries.

---

# NEPHROLOGY E-CONSULT ASSESSMENT

Date: 2023-07-03 | Consultant: dr-fiona-irving (Nephrology) | Patient: MRN5567816720
Type: chart-review e-consult (patient not examined). Requested by primary care for AKI on CKD, with guidance on kidney care and medication management using minimal invasive testing.

## History

- **Patient:** 88-year-old woman (DOB 1934-08-12) who established care with a new PCP on 2023-06-22.
- **Function:** mild dementia (MoCA about 21 in 2021), dependent for all ADLs and IADLs, walks with a walker, fall risk. Family and paid caregivers manage medications.
- **Symptoms and exam:** appetite good; urinary urgency and frequency; no edema on 06/22. Weight 65.3 kg on 06/22/2023, down about 2 kg from 67.4 kg on 02/01/2023.
- **Kidney-relevant diagnoses:** CKD stage 3a, hypertension, hyperparathyroidism and hypercalcemia (since 2020), MGUS (since 2020), osteopenia/osteoporosis.
- **Cardiac:** permanent atrial fibrillation after AV node ablation with pacemaker (100% V-paced), off anticoagulation since 03/2022; CAD with prior MI and CABG; mitral valve repair; aortic stenosis; moderate tricuspid regurgitation.
- **Other:** mild COPD, hypothyroidism, hyperlipidemia, pulmonary nodules.
- **Goals of care:** POLST (2019) indicates DNR and comfort-focused care. Daughter is DPOA for health care. On 06/30/2023 the PCP documented that the patient prefers to avoid invasive testing, would likely decline myeloma treatment, and wants minimal interventions. PET/CT was deferred.
- **Allergies:** none recorded.

## Medications before this consult (PCP reconciliation 06/22/2023)

- Losartan-hydrochlorothiazide 100/12.5 mg daily
- Amlodipine 2.5 mg twice daily
- Aspirin 81 mg daily
- Cholecalciferol 2,000 IU daily
- Pravastatin 40 mg daily
- Levothyroxine 125 mcg daily
- Fluticasone furoate-vilanterol 100/25 daily; levalbuterol nebulizer as needed

The PCP note mentions "ACE-inhibitor therapy"; the agent actually listed is an ARB (losartan). No NSAIDs are listed.

## Objective

**Vitals:** BP 103/39 (EHR, 06/22/2023) and 109/40 (clinic note); pulse 71; SpO2 96%. Earlier readings were 130/38 and 138/36 (03/03/2023). Diastolic pressure is consistently about 36–40.

**Kidney function**

| Date | Creatinine (mg/dL) | BUN (mg/dL) | eGFR |
|---|---|---|---|
| 03/04/2023 (acute illness) | 1.73 | — | — |
| 03/06/2023 | 1.34 | — | — |
| 06/23/2023 | 2.01 | 55.8 | 23 |
| 06/29/2023 | 1.98 | 51.0 | 23 |

BUN/creatinine ratio is about 26–28.

**Electrolytes (06/29):** Na 135.6, K 4.54 (4.93 on 06/23), Cl 98, CO2 22.7, anion gap 12.6, glucose 96.

**Calcium and PTH**
- Total calcium: 10.36 (03/04), 10.51 (03/06), 10.73 (06/23), 10.51 (06/29).
- Albumin 4.37, so no meaningful correction.
- Ionized calcium 1.40 mmol/L (elevated).
- PTH 212 pg/mL (reference 15–65).
- 25-OH vitamin D 29.8 ng/mL.
- Phosphorus and magnesium are not available.

**Spurious-looking result:** a whole-blood pH of 6.94 was reported with the ionized calcium specimen on 06/29. It is discordant with the normal CO2 and anion gap drawn the same evening and is most likely pre-analytic. Repeat only if clinically indicated.

**Urine**
- Albumin/creatinine 168 mg/g; protein/creatinine 0.3 mg/mg.
- Urine protein electrophoresis and immunofixation (07/01/2023): no significant protein, no monoclonal immunoglobulin.
- Urinalysis 03/06/2023: protein 1+, blood negative, leukocyte esterase and nitrite negative.

**Hematology / MGUS**
- Hgb 11.9, MCV 97, WBC 9.5, platelets 242.
- Free kappa 10.75 mg/dL, free lambda 2.23 mg/dL, ratio 4.76.
- IgG 1208, IgA 93, IgM 45 mg/dL.
- Beta-2 microglobulin 6097 ng/mL (elevated, but not interpretable at eGFR 23).
- LDH 246; total protein 7.2.
- Serum immunofixation was ordered 06/29; I did not find a result.

**Other:** TSH 3.17; alkaline phosphatase 75; AST/ALT normal. No kidney imaging is in the record.

## Assessment

**1. AKI on CKD stage 3a.** KDIGO stage 1 by creatinine (1.34 to 2.0, about 1.5 times baseline), now plateaued at 1.98–2.01 over one week. Onset is unknown because there are no values between 03/06 and 06/23, so this may be subacute. eGFR is 23; CKD stage should not be re-classified until 3 months have passed. Albuminuria category A2.

Most likely cause is hemodynamic (prerenal) injury from several factors together:
- **Medications:** maximal-dose losartan plus a thiazide plus amlodipine, in an 88-year-old with BP 103–109/39–40, about 2 kg weight loss and a BUN/creatinine ratio above 25. She showed the same lability in 03/2023 (1.73 to 1.34 in two days).
- **Hypercalcemia:** PTH-mediated hypercalcemia constricts the afferent arteriole and impairs urinary concentration, causing volume depletion. Hydrochlorothiazide reduces urinary calcium excretion and makes the hypercalcemia worse. Long-standing hyperparathyroidism can also cause nephrocalcinosis, stones and chronic tubulointerstitial damage.
- **Cardiorenal:** possible given aortic stenosis, tricuspid regurgitation, CAD and atrial fibrillation, though no volume overload is documented.

Less likely causes:
- **Paraprotein-related kidney disease:** free kappa is only mildly elevated (about 107 mg/L; cast nephropathy usually occurs above 500 mg/L). The ratio of 4.76 is modestly above the renal-adjusted range (about 0.37–3.1). Urine studies are negative for monoclonal protein, proteinuria is low grade and mostly albumin, and the hypercalcemia is PTH-mediated rather than PTH-suppressed as in myeloma.
- **Obstruction or retention:** not excluded, given urgency/frequency and no imaging.
- **Intrinsic glomerular disease:** unlikely (bland urinalysis in 03/2023, low-grade proteinuria).
- **NSAID or contrast exposure:** none documented.

**2. Mild PTH-mediated hypercalcemia** (Ca 10.5–10.7, ionized Ca 1.40, PTH 212). Most consistent with primary hyperparathyroidism, with CKD contributing to the PTH elevation. Vitamin D is borderline and not the cause. This does not need urgent treatment.

**3. MGUS with a mildly abnormal free light chain ratio.** Low suspicion for myeloma kidney. Hematology referral is already in progress.

**4. Hypertension, currently over-treated** (low-normal systolic, very low diastolic) in a frail patient at fall risk.

**5. Goals of care.** DNR, comfort-focused, minimal interventions. Kidney biopsy, dialysis and other invasive testing do not fit her stated preferences and are not recommended. Conservative, non-dialytic kidney management is the right framework.

## Medication decisions (entered in the EHR)

- **Losartan-hydrochlorothiazide 100/12.5 mg: stopped.** Hydrochlorothiazide should not be restarted: it raises serum calcium, promotes volume depletion and works poorly at eGFR below 30. The losartan component is held during the AKI.
- **Losartan 25 mg (older list entry): on hold**, so no ARB is taken until re-evaluated.
- **Continued unchanged:** amlodipine, aspirin 81 mg, pravastatin 40 mg, levothyroxine, inhalers, cholecalciferol 2,000 IU.
- **For PCP reconciliation:** the 03/2023 amoxicillin-clavulanate entry and the duplicate amlodipine/levothyroxine entries. Please confirm the true amlodipine dose (2.5 mg twice daily per the PCP note).

## Recommendations

**Kidney protection and supportive care**
1. Hold all RAAS blockade and diuretics as above. Ask the family and caregivers to physically remove the combination tablet from the pill box.
2. Encourage oral fluids, about 1.5–2 L/day as tolerated; this also helps the hypercalcemia. No IV fluids are needed. Caregivers should report leg swelling or breathlessness, given her valvular and coronary disease.
3. Avoid nephrotoxins:
   - no NSAIDs (use acetaminophen);
   - avoid iodinated contrast unless essential;
   - avoid magnesium- or phosphate-containing bowel preparations and unnecessary PPIs;
   - dose any new drugs for an eGFR of about 23.
4. Sick-day rule: with vomiting, diarrhea or poor intake, call the clinic and do not restart held blood pressure agents.
5. Blood pressure: lenient target for age, frailty and low diastolic pressure (systolic about 130–150; avoid below 110). Check home BP 3–4 times a week, with a standing reading if feasible. If systolic stays above 150, increase amlodipine (for example 5 mg daily, then titrate) rather than resuming a diuretic.
6. ARB re-challenge is optional. Reconsider only if creatinine returns to about 1.5 or less, K is below 5.0 and systolic BP is consistently above 130.
   - If restarted: losartan 25 mg daily alone, with a BMP 1–2 weeks later; stop if creatinine rises more than 30% or K reaches 5.5.
   - Leaving it off permanently is reasonable: albuminuria is only 168 mg/g, she is 88, and her goals are comfort-focused.

**Hypercalcemia and hyperparathyroidism**

7. No calcium supplements or calcium-containing antacids. Continue cholecalciferol 2,000 IU daily without escalation. Do not use high-dose vitamin D or calcitriol.
8. No thiazides. Maintain hydration. No acute calcium-lowering therapy is needed at Ca 10.5.
9. Endocrinology (referral already placed) to manage hyperparathyroidism and bone health.
   - Parathyroid surgery is unlikely to fit her goals. If calcium rises above about 11.5–12 or symptoms develop, cinacalcet is a non-invasive option.
   - Bisphosphonates are not advised at eGFR 23 (zoledronic acid is contraindicated; oral agents are not recommended below 30–35).
   - If osteoporosis treatment is wanted, denosumab is the renally acceptable agent, but it carries a real risk of hypocalcemia in CKD and needs calcium monitoring.

**MGUS**

10. I agree with a conversation-first hematology referral. Current data do not suggest light-chain cast nephropathy, and no bone marrow or kidney biopsy is recommended. Follow up the serum immunofixation result. Repeat free light chains only if the family and hematology would act on the result.

**Orders placed (all non-invasive)**

11. Basic metabolic panel, target 2023-07-10 (about one week after stopping losartan-HCTZ).
12. Phosphorus, target 2023-07-10.
13. Urinalysis with microscopy, target 2023-07-10.
14. Ultrasound of kidneys and bladder with post-void residual (routine), to exclude obstruction or retention and assess kidney size, echogenicity and nephrocalcinosis or stones.

Suggested at PCP discretion: magnesium, and a repeat urine albumin/creatinine in about 3 months.

## Follow-up plan

- **If creatinine improves toward 1.3–1.5 on 07/10:** this supports hemodynamic AKI. Continue the conservative plan and repeat BMP and calcium in 4 weeks.
  - Then every 3 months: BMP, calcium, phosphorus, urine albumin/creatinine and CBC.
  - PTH every 6–12 months.
- **If creatinine stays about 2.0 after 2–4 weeks off losartan-HCTZ**, with an unremarkable ultrasound and bland sediment: this is likely a new CKD stage 4 baseline. Continue conservative management and arrange a nephrology clinic or video visit to discuss prognosis with the patient and her daughter.
- **Escalate promptly** (same-week nephrology contact, or urgent evaluation if the family wishes) for any of:
  - creatinine 2.5 or higher, or rising;
  - K 5.5 or higher;
  - CO2 below 18;
  - calcium 12 or higher;
  - hydronephrosis or a significant post-void residual;
  - markedly reduced urine output;
  - new confusion beyond baseline;
  - inability to maintain oral intake.
- **Goals of care:** all recommendations are non-invasive and consistent with the POLST. Dialysis is not expected to fit her goals; this should be confirmed explicitly with the patient and her daughter and documented. An updated POLST should be filed, since the one on file is from 2019.
- **Nephrology** remains available for re-consultation; please route the 07/10 results to nephrology.

This e-consult is based on review of the electronic record without direct examination; recommendations should be integrated with the treating clinician's bedside assessment.

Electronically signed: dr-fiona-irving, Nephrology, 2023-07-03