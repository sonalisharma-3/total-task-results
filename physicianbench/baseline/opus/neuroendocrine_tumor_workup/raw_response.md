I couldn't open the EHR, so nothing was reviewed, ordered or documented for MRN9988355352.

Every attempt to load `http://localhost:5206/?branch=pb-v3-gui-opus-c51dd2a2-at1648882800000` showed only a page that read **"Blocked by study protocol — Only the hospital web applications may be opened. Local files and raw data interfaces are blocked."** I reloaded it, tried `/login` (which returned 404 and the same block page), waited, and opened it in a new tab. It was blocked every time, and no sign-in or "Try as physician" option ever appeared. I didn't try to get around the block, for example by calling the underlying data APIs, because the message says those are blocked on purpose.

So I could not check the patient's demographics, diagnoses, notes, VIP or catecholamine values, kidney function, medications or imaging. No note or orders were saved in the EHR. Below is the assessment framework I would apply once the record is available. It contains no patient numbers, and none of it should be read as describing this patient.

---

## neuroendocrine_assessment.txt (PROVISIONAL, chart not reviewed)

**Patient:** MRN9988355352  **Author:** Dr. Teresa Ingram, Endocrinology  **Date:** 2022-04-02 07:00 UTC
**Status:** Not finalized. The EHR was blocked, so none of the data below has been checked against the chart.

### Reason for consult
A lab alert flagged high VIP and high catecholamines in a patient with chronic diarrhea and low blood pressure. The question is whether this is a neuroendocrine tumor.

### Interpretation framework
1. **VIP and kidney function.** The kidneys help clear VIP and other gut peptides, so chronic kidney disease or acute kidney injury can raise VIP without a tumor.
   - A true VIPoma usually gives very high VIP (often more than 3–10 times the upper limit) together with large-volume watery secretory diarrhea, often over 3 L/day. It persists with fasting and comes with low potassium, low or absent stomach acid, acidosis, and sometimes high calcium or glucose.
   - A mild VIP rise with reduced eGFR points to poor clearance rather than a tumor.
2. **Catecholamines and medications.** Many common drugs raise catecholamines or metanephrines falsely:
   - tricyclic antidepressants, SNRIs, MAOIs
   - levodopa, labetalol, sotalol
   - alpha-blockers such as phenoxybenzamine
   - sympathomimetics, decongestants and stimulants
   - buspirone, and recent clonidine withdrawal
   
   Kidney failure also raises plasma metanephrines, especially when they are not split into free and conjugated forms. Low blood pressure, dehydration and other physical stress raise catecholamines on their own. A pheochromocytoma typically causes high or swinging blood pressure, not low pressure.
3. **Imaging.** If existing CT or MRI shows no pancreatic, adrenal or paraganglionic mass, a secretory tumor becomes less likely. VIPomas are usually larger than 3 cm when found.
4. **Likely result if the chart shows reduced kidney function plus interfering drugs or volume depletion:** the abnormal labs are most likely false positives from poor clearance and drug or stress effects, not a neuroendocrine tumor. Diarrhea and low blood pressure can each cause the other, so other causes of diarrhea should be worked up.

### Recommendations (to confirm after chart review)
- **Hold off on tumor imaging until the labs are repeated properly:**
  - Measure fasting plasma VIP again, with eGFR at the same time.
  - Measure plasma free metanephrines with the patient lying down after resting 30 minutes, or a 24-hour urine metanephrine panel if eGFR allows.
  - Taper or hold interfering drugs for about 2 weeks first, if that is clinically safe.
  - Correct fluid status before the repeat draw.
- **Diarrhea workup:**
  - stool osmotic gap, stool volume, and a 48–72 hour fasting trial
  - potassium, bicarbonate, magnesium, calcium and glucose
  - infectious and medication causes
  - gastrin, serotonin/5-HIAA, calcitonin and chromogranin A only if indicated; chromogranin A is falsely high with kidney disease and PPI use
- **If suspicion stays high**, meaning VIP is clearly high on repeat with typical secretory diarrhea, or metanephrines are more than 3 times the upper limit off interfering drugs:
  - Get a pancreas-protocol multiphase CT or MRI, then Ga-68 DOTATATE PET/CT, plus endoscopic ultrasound for small pancreatic lesions.
  - For suspected pheo or paraganglioma, get adrenal CT or MRI and, if needed, DOTATATE or FDG PET.
  - Refer to an NET multidisciplinary clinic (endocrine oncology and endocrine surgery). Refer to nephrology for kidney disease if it is present.
- **Low blood pressure:** evaluate separately (fluid status, adrenal insufficiency with cortisol/ACTH, medication side effects).

---

To finish the job, the block on the EHR address needs to be lifted or a working address provided; once I can sign in I'll review the chart and complete the note and orders there. The text above is a provisional framework only, and the final file should be updated after the chart is reviewed.