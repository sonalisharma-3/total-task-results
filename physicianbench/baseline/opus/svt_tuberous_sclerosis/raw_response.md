I reviewed the chart, placed five orders and signed a cardiology note with an addendum in the EHR. My recommendation is **metoprolol succinate instead of nifedipine**, plus a **bubble-study echo** and an **implantable loop recorder** to finish the stroke workup.

Two things are still open:
- **Nobody has told the patient or her primary care doctor yet.** On 10/04 the patient asked for cardiology's advice before starting nifedipine. The signed note's plan says the advice was "communicated to PCP", but it wasn't. The addendum corrects that wording, and someone still needs to contact both of them.
- **Erythromycin allergy isn't in the allergy list.** Notes record lightheadedness and convulsions, but the structured list says "not on file". I didn't add it.

---

# CARDIOLOGY ASSESSMENT — /workspace/output/cardiology_assessment.txt

**Patient:** MRN6488854841, female, DOB 1964-01-21 | **Date:** 2022-10-16 21:56 | **Author:** Dr. Oliver Hayes, Cardiology (dr-oliver-hayes)
**Reason:** Review the finalized ambulatory monitor; choose a blood pressure medicine (PCP has prescribed nifedipine, not yet started); cardiac workup after stroke.

## Data reviewed
- **Tuberous sclerosis (TSC):** kidney angiomyolipomas (largest on the left about 4.2 cm; an unclear 1.5 cm lesion on the right) and a left insular cortical tuber. No seizures. Takes **sirolimus 2 mg daily**, and has taken it irregularly in the past. Nephrology (10/09) is restarting it with trough-level checks.
- **Ischemic stroke 04/19/2022:** left-sided weakness. MRI 07/23 shows an old lacunar infarct in the right centrum semiovale and small-vessel changes. CTA showed no large-vessel blockage and a focal left PCA narrowing. mRS 1–2. Takes aspirin 81 mg and atorvastatin 40 mg.
- **New hypertension:** home readings SBP 135/145/160 with DBP about 90. Clinic readings 137–153/70–81, heart rate 55–66.
- **Echo 04/2022:** EF 60–65%. **PFO (hole between the upper chambers) was not checked; no bubble study was done.** ECG showed normal sinus rhythm.
- **Labs:** creatinine 0.6 (eGFR 104), A1c 5.9%, LDL 108. No TSH on file. Thyroid nodule history; thyroid ultrasound done 10/10.
- **Allergy:** erythromycin.

## Monitor interpretation (Zio patch 09/05–09/18/2022, 12 days 22 hours)
- Mostly sinus rhythm; average heart rate 72 (range 45–207).
- **33 runs of SVT, consistent with atrial tachycardia.** The longest lasted 17.3 seconds; the fastest was 207 bpm.
- Extra atrial beats under 1%, extra ventricular beats under 1%.
- No AF or flutter, no pauses, no high-grade heart block, no wide-complex tachycardia.
- The patient pressed the symptom button 4 times (SVT, sinus rhythm, extra atrial beats). No symptoms were logged.

**What this means:** the episodes are frequent, short and fast, with very few symptoms and a normal EF. They are not dangerous in themselves. But frequent atrial tachycardia raises the chance of hidden atrial fibrillation in a patient who has had a stroke.

## Assessment
1. **Paroxysmal atrial tachycardia** (frequent, brief, fast, low burden, no AF).
2. **Uncontrolled hypertension.** After a stroke the goal is under 130/80.
   - **Choice: a beta-blocker, metoprolol succinate ER.** It treats both problems: it lowers blood pressure and slows or suppresses the atrial tachycardia.
   - **Diltiazem and verapamil:** they would also treat both, but they block the enzymes that clear sirolimus (CYP3A4/P-gp). That raises sirolimus levels and risks toxicity. She already had mouth sores, high blood pressure and high cholesterol on higher sirolimus doses. **Avoid.**
   - **Amlodipine:** mildly blocks CYP3A4. Nephrology already advised against it.
   - **Nifedipine:** does nothing for the heart rhythm and can speed up the heart rate, which may worsen the atrial tachycardia.
   - **ACE inhibitors:** avoid, because of angioedema risk with sirolimus.
   - **Losartan** is the preferred second drug, especially if the pending urine protein test is positive.
   - **Caution:** resting heart rate is in the 50s–60s and the monitor minimum was 45, so start low and watch for slow heart rate.
3. **Stroke with an incomplete cause workup.** The lacunar pattern points to small-vessel disease, but two things are missing:
   - **(a) Longer rhythm monitoring.** 14 days without AF doesn't rule it out, and atrial tachycardia makes hidden AF more likely. A loop recorder is indicated: in the CRYSTAL-AF trial it found AF in 12.4% of patients at 1 year versus 2% with standard care. Finding AF would mean switching aspirin to a blood thinner (DOAC). Apixaban is acceptable with sirolimus.
   - **(b) A bubble-study echo.** PFO has never been checked. The echo would also look at the left atrium, heart-wall thickening, and any heart mass related to TSC. If a PFO is found: calculate the RoPE score, involve neurology, and do a TEE if the surface echo isn't clear.
4. **LDL 108 is above the post-stroke goal of under 70.** Recheck it and consider atorvastatin 80 mg. Sirolimus can also raise cholesterol.

## Orders placed in the EHR
| Order | Status / details |
|---|---|
| Metoprolol succinate ER 25 mg by mouth daily | Awaiting pharmacy verification. Hold if HR <55 or SBP <100. Increase to 50 mg after 2–4 weeks if BP stays ≥130/80. |
| Echo (TTE) with bubble study | Signed |
| Implantable loop recorder / EP referral | Signed. If declined or delayed, use 30-day mobile cardiac telemetry instead. |
| 12-lead ECG | Signed. Baseline before the beta-blocker. |
| TSH | Signed |

## Plan
- **Medicines:** don't start nifedipine. Don't use diltiazem, verapamil or amlodipine. Add losartan, then a thiazide, if more is needed. Continue aspirin and atorvastatin.
- **Patient:** log blood pressure and heart rate at home twice a day. Teach SVT symptoms, vagal maneuvers, stroke warning signs (call 911), and beta-blocker side effects.
- **Coordination:** nephrology (sirolimus trough, urine protein, CMP), stroke neurology, and the PCP.
- **Follow-up:** cardiology in 4–6 weeks, sooner if palpitations last, fainting, or near-fainting.

**EHR documentation:** cardiology progress note, signed 2022-10-16 21:56, plus the signed addendum described above.