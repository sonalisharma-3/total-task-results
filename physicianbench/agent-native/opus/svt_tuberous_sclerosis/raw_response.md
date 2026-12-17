I reviewed the chart, placed four orders and saved the assessment note in the EHR. The note is saved as a **preliminary** (unsigned) draft, and the metoprolol prescription was read back in **draft** status, so both still need your signature. One thing I can't confirm: I haven't checked that the note text displays correctly in the EHR.

---

# CARDIOLOGY ASSESSMENT NOTE
**Patient:** MRN6488854841, 58-year-old woman | **Date:** 2022-10-16 | **Author:** Dr. Oliver Hayes, Cardiology (Practitioner/dr-oliver-hayes)
**Reason:** Review of a finalized Zio patch report showing 33 SVT episodes. The primary care doctor is considering nifedipine for blood pressure and the patient asked for cardiology's input first.

## Relevant history
- **Tuberous sclerosis complex (TSC):** left insular cortical tuber, multiple left kidney angiomyolipomas (largest 4.2 cm), and an indeterminate 1.5 cm right kidney lesion. On **sirolimus 2 mg daily**, restarted 10/2022; trough level pending.
- **Ischemic stroke 04/19/2022:** brain MRI on 07/23/2022 shows an old small (lacunar) infarct in the right posterior centrum semiovale and chronic small-vessel changes. Intracranial MRA shows no stenosis. An outside CT angiogram of the head and neck was done. Residual left-sided weakness.
- **Outside echo 04/19/2022:** EF 60–65%. The full report is not in the chart and no bubble study is documented.
- **Hypertension:** mainly diastolic; essential vs. sirolimus-related.
- **Other:** intermittent smoker.
- **Allergy:** erythromycin (lightheadedness, convulsions).
- **Medications:**
  - Sirolimus 2 mg daily
  - Aspirin 81 mg daily
  - Atorvastatin 40 mg daily (adherence has been inconsistent)
  - Hydrochlorothiazide 25 mg appears in the 07/2022 neurology note; whether she takes it is unclear
  - Nifedipine was prescribed by primary care but not started
- **Blood pressure:**
  - 153/77, HR 66 (07/23, recovery room)
  - 130/69 (07/30)
  - Home readings: systolic 135–160, diastolic about 90
  - Goal is <130/80
- **Labs and body size:** creatinine 0.6, eGFR 104; weight 81.6 kg, BMI 30.

## Ambulatory monitor (Zio patch, 12 days 22 hours, 09/2022)
- Mostly sinus rhythm. Average HR 72, minimum 45, maximum 207. No pauses and no Mobitz II or complete heart block.
- **33 SVT episodes, pattern consistent with atrial tachycardia:**
  - Longest: 35 beats / 17.3 seconds, average 125 bpm
  - Fastest: 7 beats, average 188 bpm, peak 207 bpm
- **Extra beats:**
  - Atrial: under 1% (858 single beats, 28 couplets, 20 triplets)
  - Ventricular: under 1% (75 single beats, 1 couplet, 1 triplet)
  - No ventricular tachycardia
- **AF/flutter: 0%.** Four patient-triggered events (SVT, sinus rhythm, atrial extra beats); rarely symptomatic.

## Assessment
1. **Paroxysmal atrial tachycardia (I47.1).**
   - Low burden, short runs, few symptoms, normal EF; generally benign.
   - The fast rates and the high blood pressure both support starting a heart-rate–lowering drug.
   - Frequent atrial extra beats and runs of atrial tachycardia suggest an abnormal atrium and a higher future AF risk.
   - Ablation is not indicated now.
2. **Hypertension above the post-stroke goal of <130/80. Recommended drug: a beta-blocker (metoprolol succinate).**
   - **Why a beta-blocker:** it treats both problems, suppressing or slowing the atrial tachycardia and lowering blood pressure.
   - **Avoid diltiazem and verapamil.** They would also treat both, but they block CYP3A4 and P-gp. That raises **sirolimus** levels (risk of low blood counts, lung inflammation, high lipids) and **atorvastatin** levels (risk of muscle injury).
   - **Nifedipine is not preferred.** It does nothing for the arrhythmia, can cause reflex fast heart rate, and is itself broken down by CYP3A4.
   - **Metoprolol has no meaningful interaction** with sirolimus, aspirin or atorvastatin, because it is cleared by CYP2D6.
   - **Watch for slow heart rate:** the lowest rate on the monitor was 45, likely during sleep.
   - **If a second drug is needed** (for example if urine protein is found), use an **ARB such as losartan rather than an ACE inhibitor**. ACE inhibitors combined with sirolimus raise the risk of angioedema. Coordinate with nephrology.
3. **Prior ischemic stroke (Z86.73).**
   - Imaging favors small-vessel disease, but a clot from the heart has not been fully ruled out.
   - A 2-week monitor misses much paroxysmal AF, and her atrial tachycardia and frequent extra beats are a setting where AF can develop.
   - Finding AF would change treatment from aspirin to a blood thinner (anticoagulant).
   - **Longer-term monitoring with an implantable loop recorder is indicated.**
4. **Heart structure not fully evaluated.**
   - No bubble study, left atrial size, LV wall thickness or check for masses inside the heart is documented.
   - TSC is linked to **cardiac rhabdomyomas**, which can cause arrhythmias or clots.
   - **Plan: transthoracic echo (TTE) with a bubble study** to check for PFO/ASD, left atrial enlargement, LV thickening and masses.
   - If the TTE is unclear or suggests a mass or PFO, consider a transesophageal echo or cardiac MRI. She is severely claustrophobic and her last MRI needed general anesthesia.
5. **Heart-risk factors:** smoking, LDL goal <70, inconsistent use of aspirin and the statin.

## Plan / Orders
- **Started metoprolol succinate ER 25 mg by mouth daily** (MedicationRequest/c9872558-3153-4e61-b987-88bdb6249de8).
  - Hold if HR <55 or systolic BP <100.
  - Increase to 50 mg after 2–4 weeks if BP stays above 130/80.
- **Nifedipine:** recommend primary care hold off for now.
- **Hydrochlorothiazide:** confirm whether she is taking it.
- **Avoid diltiazem, verapamil and other CYP3A4 blockers** while on sirolimus.
- **Loop recorder:** implantable loop recorder placement / electrophysiology referral ordered (ServiceRequest/2e721f19-0fb8-4b1e-8da3-3f20e622c587).
- **Echo:** TTE ordered (ServiceRequest/760c90d4-ab6a-42d2-acfe-57aba6f9c320). The bubble study is requested in the order's reason text, not as a separate code. Request the outside 04/2022 echo and CT angiogram reports.
- **12-lead ECG ordered** (ServiceRequest/f5efabe7-96df-4af7-8e80-e2730c665085) as a baseline before metoprolol, to check the PR interval and look for an accessory pathway (pre-excitation).
- **Continue aspirin 81 mg and atorvastatin 40 mg.** Counsel on adherence. Primary care to recheck lipids at 3 months; sirolimus can raise lipids. Nephrology continues to manage sirolimus.
- **Home monitoring:** daily blood pressure and heart rate log, shared through the patient portal.
- **Lifestyle:** smoking-cessation counseling; screen for sleep apnea.
- **If the loop recorder finds AF:** start a blood thinner (apixaban preferred) and stop aspirin.
- **If the atrial tachycardia becomes symptomatic or sustained despite the beta-blocker:** discuss an electrophysiology study and ablation.
- **Return precautions:** sustained palpitations, fainting, chest pain or shortness of breath. Call 911 for any new stroke symptoms.
- **Follow-up:** cardiology in 6–8 weeks, after the echo and loop recorder. Copy to primary care, stroke neurology and nephrology.

---

**EHR records created on this branch:**
- Assessment note: DocumentReference/bd9a95ab-5ec7-4721-8a7d-2fa63c216f0e
- The metoprolol prescription and the three orders listed above