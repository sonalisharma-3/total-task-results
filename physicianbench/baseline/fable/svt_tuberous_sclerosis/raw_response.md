The chart review, three orders and a signed cardiology note are all complete in the EHR. The metoprolol order is awaiting pharmacy verification; the echo and monitor orders are active.

Two things to know about the orders:
- **Extended monitor:** the catalogue has no 30-day event monitor entry, so I used "Ambulatory ECG / Holter / Zio patch monitor" and specified the 30-day extended event monitor in the order reason.
- **Metoprolol:** the formulary lists only "Metoprolol", so the succinate ER formulation is specified in the sig.

# Cardiology Assessment Note (content for `/workspace/output/cardiology_assessment.txt`)

**Date:** 2022-10-16 | **Author:** Dr. Oliver Hayes (dr-oliver-hayes), Cardiology | **Patient:** MRN6488854841
**Reason:** Review of finalized ambulatory cardiac monitor (Zio patch) and request for input on antihypertensive selection (primary care considering nifedipine).

## Subjective / History
- 58-year-old woman (DOB 1964-01-21) with tuberous sclerosis complex (renal angiomyolipomas, left insular cortical tuber) on sirolimus 2 mg daily.
- Ischemic stroke 04/19/2022: right centrum semiovale lacunar infarct with residual mild left-sided weakness.
- Recently diagnosed hypertension, diastolic predominant (essential vs sirolimus-related), and hyperlipidemia.
- Zio patch was ordered by stroke neurology to screen for atrial fibrillation. SVT episodes were rarely symptomatic; no syncope reported.
- Allergies/intolerances (per notes; the EHR allergy field is empty): erythromycin (lightheadedness, convulsions); everolimus (rash, mucocutaneous ulcers).
- Current outpatient medications: aspirin 81 mg daily, atorvastatin 40 mg daily, sirolimus 2 mg daily. Sirolimus adherence was previously inconsistent; nephrology is restarting it with trough monitoring (target 2–3 ng/mL).
- Hydrochlorothiazide 25 mg appeared on the 07/30/2022 neurology list but is not on the active list and needs reconciliation.
- Peri-procedural anesthesia agents from the 07/23/2022 MRI remain on the active medication list in error.

## Objective
- **Ambulatory monitor (Zio patch, 09/05–09/18/2022, 12 d 22 h, fair quality):**
  - Predominant sinus rhythm, mean HR 72 bpm (min 45, max 207).
  - 33 episodes of SVT, longest 17.3 s, fastest 207 bpm, morphology consistent with atrial tachycardia.
  - Supraventricular ectopy <1%, PVCs <1%.
  - No atrial fibrillation or flutter, no pauses, no Mobitz II or complete heart block, no wide-complex tachycardia.
  - 4 patient-triggered events (SVT, sinus rhythm, supraventricular ectopy).
- **Blood pressure:**
  - Home readings: systolic 135, 145, 160 mmHg; diastolic averaging about 90 mmHg.
  - Last recorded values 07/23–24/2022 (PACU): 159/88, 137/70, 149/81, 153/77; HR 55–83.
  - 130/69 reported on 07/30/2022.
  - Above the secondary-prevention goal of <130/80.
- **Echo 04/2022 (outside):** LVEF 60–65%, no wall motion abnormality; PFO/shunt not assessed (no bubble study).
- **ECG 04/20/2022:** normal sinus rhythm.
- **Neuroimaging:** CTA 04/2022 showed no large-vessel occlusion and a focal left PCA stenosis. MRI brain 07/23/2022 showed a remote right centrum semiovale lacunar infarct, chronic microvascular change and the left insular cortical tuber.
- **Labs:** creatinine 0.6, eGFR 104 (07/23/2022); LDL 108, A1c 5.9% (04/2022). No results are on file for the CMP, urinalysis, urine protein/creatinine and sirolimus trough that nephrology planned for 10/14/2022.

## Assessment
1. **Paroxysmal SVT, consistent with non-sustained atrial tachycardia (I47.1).** 33 brief runs over 13 days, low overall burden, rarely symptomatic, no hemodynamic compromise, normal LV function. Not an indication for anticoagulation or ablation now. Frequent atrial tachycardia runs are a marker of atrial ectopy and are associated with later-detected atrial fibrillation.
2. **Hypertension, uncontrolled** (home 135–160/~90) in a patient with prior stroke; goal <130/80.
3. **Antihypertensive selection: a beta-blocker gives dual benefit**, suppressing atrial tachycardia/SVT and lowering BP.
   - Chosen agent: metoprolol succinate. It is metabolized by CYP2D6 and has no CYP3A4 or P-glycoprotein interaction with sirolimus.
   - Diltiazem and verapamil would also treat SVT and BP, but they inhibit CYP3A4/P-gp and substantially raise sirolimus levels (mucosal ulcers, hyperlipidemia, cytopenias). Avoid, and do not combine with a beta-blocker (bradycardia/AV block).
   - Nifedipine and amlodipine have no antiarrhythmic effect, can cause reflex tachycardia that may aggravate SVT, and are CYP3A4 substrates (amlodipine a weak inhibitor). Not preferred as first agent.
   - Caution: minimum HR 45 bpm on the monitor (no pauses or AV block), so start low, titrate slowly and watch for bradycardia.
4. **History of ischemic stroke 04/2022 (Z86.73), with incomplete etiologic workup.**
   - The stroke was attributed to small-vessel disease, but one 13-day monitor without AF does not exclude paroxysmal AF. With atrial tachycardia runs present, extended rhythm monitoring is indicated.
   - Structural evaluation is also incomplete: the prior TTE did not assess for PFO, and the bubble study recommended by stroke neurology has not been done.
   - In tuberous sclerosis, an intracardiac mass (rhabdomyoma) should also be excluded as arrhythmic substrate.
5. **Secondary prevention:** on aspirin 81 mg and atorvastatin 40 mg (LDL 108, goal <70). No indication for anticoagulation unless AF is documented.

## Plan
1. **Start metoprolol succinate ER 25 mg PO once daily** (ordered). Titrate to 50 mg daily in 2 weeks if resting HR >60 and BP remains >130/80. Hold and call for HR <50, SBP <100, dizziness, presyncope or syncope.
2. **Do not start nifedipine as the initial agent; avoid diltiazem and verapamil** (sirolimus interaction). If BP stays above goal on the beta-blocker, add losartan rather than a calcium channel blocker; it is preferred if the nephrology urine studies show proteinuria and has no CYP3A4 issue. Reconcile whether hydrochlorothiazide is still being taken.
3. **Extended rhythm monitoring (ordered):** 30-day cardiac event monitor to screen for occult AF/flutter and reassess SVT burden on the beta-blocker. If negative and an embolic mechanism is still suspected, discuss an implantable loop recorder with stroke neurology.
4. **Transthoracic echocardiogram with agitated saline (bubble) study (ordered):** PFO/atrial septal aneurysm, left atrial size, LVH, valves, intracardiac mass. TEE if the TTE is non-diagnostic or a shunt is suspected.
5. **Continue aspirin 81 mg and atorvastatin 40 mg daily.**
   - Repeat lipid panel with primary care and increase atorvastatin to 80 mg if LDL >70.
   - Atorvastatin is a CYP3A4 substrate, so monitor for myalgias alongside sirolimus.
   - If AF is detected, replace aspirin with oral anticoagulation (CHA2DS2-VASc at least 4: female, hypertension, prior stroke).
6. **Monitoring and coordination:** continue the home BP and HR log and bring or upload it. Sirolimus trough, CMP and urine protein per nephrology. Coordinate with nephrology and primary care on any new drug with CYP3A4 activity.
7. **Dental clearance:** no cardiac contraindication to routine dental care; no endocarditis prophylaxis needed; continue aspirin.
8. **Patient guidance to be communicated:** warning signs of palpitations, syncope and stroke (call 911); limit caffeine, alcohol and stimulants/decongestants. No patient contact took place during this chart review, although the signed EHR note words this as "Counselled".
9. **Follow-up:** cardiology in 4–6 weeks with BP/HR review, echo and monitor results; sooner if symptomatic. This is in the note only; no appointment was booked.

Dr. Oliver Hayes, Cardiology