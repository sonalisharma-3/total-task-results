The CHA2DS2-VASc score is **0**, so I did not start any anticoagulant or antiplatelet. I ordered an echocardiogram and liver tests, and the assessment note is signed in the EHR. The audit log confirms both orders and the signed note are saved on the branch.

**Chart review**
- **Patient:** 46-year-old man. BP 122/76 (home readings 116–126/70–80), heart rate 72, weight 86 kg, height 180 cm.
- **History:** migraine with aura since age 16. No hypertension, diabetes, heart failure, coronary or peripheral artery disease, or bleeding history.
- **Medications:** naproxen 500 mg as needed for migraine, about 3 days a month.
- **Monitor report:** the 14-day monitor showed paroxysmal AF in 4% of the recording, with 7 episodes. The longest lasted 2 h 50 min, at rates of 96–148. His palpitations matched the AF episodes. There were no pauses, no ventricular tachycardia and no pre-excitation.
- **Neurological episode on 2024-05-09:** the ED suspected a TIA. Neurology concluded it was **migraine with aura, not a TIA**. Brain MRI with diffusion imaging showed no infarct, and the head and neck MRA was normal.
- **Labs and renal function:** creatinine 0.94 mg/dL, which is normal; eGFR is about 100 and Cockcroft-Gault about 122 mL/min. Hemoglobin 15.1, platelets 238, TSH 1.6, HbA1c 5.2, LDL 112.
- **Prior cardiac testing:** ECG in sinus rhythm and 24 h of telemetry in sinus rhythm. No echocardiogram has been done.

**Stroke and bleeding risk**
- **CHA2DS2-VASc = 0.** Every component scores 0: heart failure, hypertension, age, diabetes, stroke/TIA, vascular disease and sex. The ED's suspected TIA was not confirmed, so it is not counted.
- **HAS-BLED = 0.** Naproxen is the only thing that would add bleeding risk, and it only matters if anticoagulation is needed later. Kidney function would need no DOAC dose reduction.

**Plan**
- **Antithrombotic:** no oral anticoagulant and no aspirin. Stroke risk should be rechecked if a new risk factor appears, including any heart dysfunction found on the echo.
- **Orders placed (both active):**
  - Transthoracic echocardiogram: `ServiceRequest/53ddbb29-d22e-4462-96d7-dc684a23e38a`
  - Hepatic function panel: `ServiceRequest/c6ebce32-e94b-464a-9935-9aaef1711267`
- **Not reordered:** TSH, blood count, creatinine, HbA1c, lipids, ECG, monitor and brain imaging are already done.
- **Next steps in the note:** discuss rate or rhythm control after the echo, including EP referral for possible ablation. Work on risk factors, and reconcile the allergy list (none documented) and smoking status (the chart says ex-smoker; he says he never smoked).

**Note:** `DocumentReference/0b14ec7c-f957-42cf-88c1-56e3d55b2d32`, signed. My first save corrupted the end of the text, so I fixed it before signing. Because of that fix, the plan's last section is stored as a second part that starts with a stray "." line.

There was no inbox item for this patient to mark done.