# Cardiology Assessment: SVT and Stroke Workup in Tuberous Sclerosis
Patient MRN6488854841, 58-year-old woman. Date 2022-10-16. Dr. Oliver Hayes, Cardiology.

I recommend metoprolol succinate 25 mg daily, a 30-day event monitor and a TTE with bubble study. The EHR holds the orders and a short preliminary note. The chart-based assessment below is the full version. The `/workspace/output/cardiology_assessment.txt` deliverable should be this response, since I have no local file tools.

## Data reviewed
- **Zio patch, 09/05–09/18/2022 (12 days 22 hours, fair quality):**
  - Rhythm was predominantly sinus. Mean heart rate 72, minimum 45, maximum 207.
  - There were 33 supraventricular tachycardia (SVT) runs, up to 17.3 seconds, with a fastest rate of 207. The morphology fits atrial tachycardia.
  - No atrial fibrillation or flutter. No pauses and no high-grade AV block.
  - Supraventricular and ventricular ectopy were each under 1%, with no wide-complex tachycardia.
  - Four patient-triggered events captured SVT, sinus rhythm and ectopic beats. No symptoms were logged.
- **Diagnoses:**
  - Tuberous sclerosis complex (TSC) with renal angiomyolipomas. The right renal mass is indeterminate, and the left kidney has multiple fat-containing lesions up to 4.2 cm.
  - Right centrum semiovale lacunar infarct from 04/2022, with residual left-sided weakness. MRI 07/23 showed small-vessel change and a left insular tuber. MRA showed no flow-limiting stenosis.
  - Hypertension and current smoking. Allergy: erythromycin (lightheadedness, convulsions), which is not coded in the allergy list.
- **Medications:**
  - Sirolimus 2 mg daily. The patient took it inconsistently before and resumed 10/09, and nephrology is awaiting a trough level.
  - Aspirin 81 mg and atorvastatin 40 mg daily. Adherence has been intermittent.
  - Nephrology has proposed nifedipine or losartan.
- **Blood pressure and labs:**
  - Clinic readings were 150/76 and 153/77, and 130/69 on 07/30.
  - Home systolic readings were 135, 145 and 160, with diastolic around 90. The target is under 130/80.
  - Creatinine was 0.6 and eGFR about 104 on 07/23. There is no potassium result or weight in the record I retrieved.

## Assessment
1. **Atrial tachycardia, low burden.** The runs are brief and rarely symptomatic. The peak rate of 207 and the minimum of 45 bpm both matter when choosing a drug.
2. **Hypertension, uncontrolled.** This is a major driver of her small-vessel stroke risk, and sirolimus may be contributing.
3. **Prior ischemic stroke, attributed to small-vessel disease.** Atrial tachycardia can precede atrial fibrillation, and the monitor was only about 13 days. Occult paroxysmal atrial fibrillation is therefore not excluded.
4. **TSC.** Cardiac rhabdomyomas and conduction or structural disease are possible, and no echocardiogram is on file.

## Antihypertensive choice: beta-blocker
A beta-blocker treats both the atrial tachycardia (rate control and suppression) and the hypertension.
- **Nifedipine:** it is a CYP3A4 substrate and sirolimus is also handled by CYP3A4/P-gp, so levels may shift in a patient whose trough is not yet established. A dihydropyridine also does nothing for the atrial tachycardia, and reflex tachycardia is possible. Diltiazem and verapamil would treat the rhythm but are moderate-to-strong CYP3A4/P-gp inhibitors that raise sirolimus levels significantly, so I would avoid them.
- **Losartan:** it has no antiarrhythmic benefit. It can raise potassium and affect renal function alongside mTOR-inhibitor kidney effects. Angiotensin blockade combined with sirolimus carries an angioedema signal, which is documented mainly for ACE inhibitors. It is still a reasonable renal-protective second-line add-on later if urine protein is elevated.
- **Beta-blocker:** it has minimal sirolimus interaction.
- **Dose:** I chose a low dose of metoprolol succinate 25 mg daily because her minimum heart rate was 45. I did not choose atenolol because it is renally cleared.
- **Titration and hold parameters:** titrate every 2 to 4 weeks to a goal of under 130/80, with resting heart rate above 55. Hold if heart rate is under 50 or systolic pressure is under 100.
- **Precautions:** counsel on fatigue and bradycardia. Watch for masked hypoglycemia, though she is not diabetic. She has no known asthma, but a smoker should be asked about wheeze.
- **Coordination:** communicate with nephrology and the PCP so only one new agent is started. The nephrology plan of nifedipine or losartan should be replaced by the beta-blocker, with a second agent added only if needed.

## Further cardiac workup
- **Extended rhythm monitoring: yes.** A 30-day event monitor is ordered. If it is negative and the stroke is judged cryptogenic or recurs, consider an implantable loop recorder. If atrial fibrillation is found, anticoagulation would replace aspirin. Her TSC kidney angiomyolipomas bleed, so that decision needs shared planning with nephrology and neurology.
- **Structural evaluation: yes.** A transthoracic echocardiogram with agitated-saline bubble study is ordered. It looks for left atrial size, ejection fraction, wall motion, valve disease, cardiac rhabdomyoma, and a PFO or other shunt.
- **ECG:** a baseline 12-lead ECG would be reasonable. I did not order one, and none is on file.

## Orders placed
- ServiceRequest `aab9d98e-0616-41a4-91f1-bae79cc5e551`: transthoracic echocardiogram with bubble study, routine.
- ServiceRequest `74275e1d-4282-418c-a947-09a10697c058`: 30-day extended ambulatory event monitor, routine.
- MedicationRequest `66a30942-938a-4cbe-bb13-a5ab3b259965`: metoprolol succinate ER 25 mg orally daily. The system saved it with status draft, so it still needs release or verification.
- DocumentReference `08c2350a-2d88-4945-a556-d42a936505d3`: a brief note saved as preliminary, because the system rejected final status on creation. It is not signed.

## Follow-up and other points
- Review in 4 weeks with blood pressure and heart rate logs and an ECG.
- Continue aspirin and atorvastatin. Recheck LDL, with a goal under 70.
- Smoking cessation counseling.
- Follow the nephrology sirolimus trough and potassium results.
- The monitor note is dated 08/26–09/23, so the dates are inconsistent. The monitor report itself documents the 09/05–09/18 wear.
- The date of birth also differs between the pre-op note (01/11/1964) and the chart (01/21/1964). This is minor.
- Add the erythromycin allergy to the allergy list, since the record has no coded allergy entry.
- Return precautions: call 911 for stroke symptoms, sustained palpitations, syncope or chest pain.