I've recommended a 2-liter split-dose generic PEG prep (generic MoviPrep), placed the prescription and pre-prep labs, and saved and signed the note in the chart (DocumentReference/3b478df1-4a2b-4c43-a296-6eb893fd5499). I have no file tools, so the deliverable is the full note below.

**Two gaps to check first:**
- **Colonoscopy timing:** the positive FIT was ~6.5 months ago. Colonoscopy after a positive FIT should be done within about 6 months, so the procedure needs to be expedited.
- **Prior colonoscopies:** the chart lists several colonoscopy entries but no reports or prep scores. Prior prep quality is unknown, and the chart doesn't document what went wrong with past preps; the intolerance history comes from the inquiry.

**Orders placed:**
- BMP (ServiceRequest/c97bda43…), routine.
- CBC (ServiceRequest/a626182f…), routine.
- Ferritin (ServiceRequest/35cbfe5a…), routine.
- Bowel prep prescription (MedicationRequest/90e67001…), status "ordered" and still pending pharmacy verification.

---

# bowel_prep_recommendation.txt

**GASTROENTEROLOGY CLINICAL RECOMMENDATION – LOW-VOLUME BOWEL PREPARATION**
Date: 2024-02-07 | Oscar Yang, MD (Gastroenterology, dr-oscar-yang) | Patient: MRN5710360983, 68-year-old male (DOB 1955-03-21)
Reason: The patient is scheduled for diagnostic colonoscopy and reports difficulty tolerating standard high-volume bowel prep.

## 1. Chart review
- **Indication:** diagnostic colonoscopy for a **positive FIT on 07/21/2023**, referred the same day.
  - He also had iron deficiency anemia in 08/2022 (Hgb 11.7, TSAT 10%, iron 36).
  - It has since resolved: Hgb 13.9 and TSAT 48% in 12/2022; Hgb 13.9 and MCV 86 in 07/2023.
  - The FIT was about 6.5 months ago. Colonoscopy should ideally follow within 6 months, and outcomes are worse after 9–10 months, so the procedure should be expedited.
- **Prior prep:** 4 L PEG-electrolyte solution (TriLyte 420 g) was prescribed in 02/2015.
  - Colonoscopy entries or referrals appear in 2015, 2021 (×2), 2022 (×2) and 07/2023.
  - No procedure report, Boston Bowel Prep Score or findings are on file. Prior reports need to be obtained.
  - The current tolerance problem is with high-volume prep.
- **Comorbidities:**
  - Hypertension; coronary artery disease with a calcium score above 400, and no documented heart failure; hyperlipidemia.
  - Type 2 diabetes or impaired fasting glucose is coded, but A1c is 4.4–5.1% and he takes no glucose-lowering drugs.
  - Psoriatic arthritis on adalimumab and apremilast.
  - Chronic lumbar pain and neuropathy treated with as-needed methadone; constipation is documented.
  - BPH, anxiety/depression, kidney stones, restless legs.
  - Weight 81.2 kg, BMI about 27.
- **Kidney function and electrolytes:** Cr 1.04 and eGFR 78 (06/2023). Na 138 and K 4.5 (12/2022). There is no newer BMP.
- **Allergy:** clindamycin (rash). There is no structured allergy record in the chart.
- **Medications that affect prep choice:**
  - Triamterene-HCTZ (thiazide), lisinopril (ACE inhibitor) and celecoxib (NSAID).
  - Escitalopram and bupropion: low-sodium risk, and seizure risk if sodium drops.
  - Methadone, pregabalin and tizanidine: slow the bowel and raise the risk of a poor prep.
  - Pramipexole; tamsulosin and tadalafil (dizziness on standing when volume-depleted).
- **Insurance:** no coverage record in the EHR. Recent notes mention insurance changes. At 68 he is likely on Medicare Part D, where manufacturer copay cards generally can't be used, so a generic prep is preferred.

## 2. Assessment and choice of prep
He needs a high-quality diagnostic colonoscopy and cannot tolerate 4 L PEG.

- **Salt and kidney risk:** his age plus a thiazide, an ACE inhibitor and an NSAID, plus escitalopram and bupropion, favor a **PEG-based low-volume prep**. Sodium phosphate and sodium picosulfate preps should be avoided.
- **Higher risk of a poor prep:** opioid use, age and possible diabetes call for a **split dose, a bisacodyl add-on and a 3-day low-residue diet beforehand**.
- **Cost:** use a generic, with a cheap over-the-counter fallback.
- **Anti-nausea drugs:** methadone plus escitalopram raise QT risk, so routine ondansetron should be avoided. Metoclopramide and prochlorperazine work against pramipexole.

| Option | Verdict |
|---|---|
| **2 L PEG with ascorbate (MoviPrep; generic available)** | **Selected.** Iso-osmotic, safest with diuretics, ACE inhibitors and NSAIDs, and usually on generic formularies. Caution in G6PD deficiency and PKU. |
| 1 L PEG with ascorbate (Plenvu) | Alternative if covered. Brand only and often a high copay. |
| Oral sulfate solution (Suprep, generic) or sulfate tablets (Sutab) | Second line, only after a normal BMP and with the diuretic, ACE inhibitor and NSAID held. More nausea; Sutab is costly. |
| Sodium picosulfate/magnesium citrate (Clenpiq) | **Avoid.** Low-sodium and seizure risk with a thiazide, an SSRI and bupropion. |
| Sodium phosphate (OsmoPrep) | **Avoid.** Boxed warning for phosphate kidney injury in people over 55 on ACE inhibitors, diuretics or NSAIDs. |
| MiraLAX 238 g in 64 oz electrolyte sports drink plus bisacodyl | Low-cost fallback (about $10–20). Off-label and somewhat less effective; use a sodium-containing drink. |

## 3. Plan and prescription
1. **Prescription:** generic 2 L PEG-3350/sodium sulfate/NaCl/KCl/sodium ascorbate/ascorbic acid kit, 1 kit, no refills, generic substitution allowed. Take it as a **split dose**:
   - **Evening before, around 6 PM:** mix pouch A and pouch B to 1 L. Drink 8 oz every 15 minutes, then at least 16 oz of clear liquid.
   - **Day of procedure:** start 5 hours before the procedure time and finish at least 2 hours before. Drink the second 1 L, then at least 16 oz of clear liquid. Nothing by mouth for 2 hours before.
   - **Add-on:** bisacodyl 10 mg by mouth at 2 PM the day before.
2. **Run-in for constipation risk:**
   - Low-residue diet for 3 days, then clear liquids the day before.
   - MiraLAX 17 g daily for 3–5 days beforehand.
   - Take as little as-needed methadone as possible for 3 days; coordinate with the pain clinic.
   - Stop any iron or fiber supplements 5–7 days before.
3. **Medication holds:**
   - Triamterene-HCTZ: hold the day before and the day of the procedure.
   - Lisinopril: hold the prep day and the morning of the procedure.
   - Celecoxib: hold the day before and the day of.
   - Apremilast: optional hold on the prep day if it adds stomach upset.
   - Adalimumab: no change.
   - Tamsulosin and tadalafil: continue, but stand up slowly.
   - Other medications: continue with a sip of water early on the procedure morning.
   - Confirm he is not taking aspirin or a blood thinner.
4. **Labs:** BMP, CBC and ferritin are ordered. If Na is below 135, K below 3.5 or eGFR below 60, he should contact GI before starting the prep.
5. **Scheduling:** book the colonoscopy within 4–6 weeks, in a late-morning slot. Request the prior colonoscopy reports.

## 4. Patient counseling
- **Why it matters:** a clean colon is needed to find the cause of the positive stool test. A poor prep can miss polyps or cancer and may mean repeating the test.
- **Less to drink:** this is about half the volume of the old prep, split into two sittings.
- **Making it easier to drink:**
  - Chill the solution and drink it through a straw.
  - Use a lemon wedge, hard candy or gum between glasses, avoiding red or purple.
  - If nauseated, take a 30–60 minute break, then go slower.
  - **Finish all of it.**
- **Clear liquids:** pick drinks that contain salt or sugar, such as broth or sports drinks, not water alone. Check blood sugar if he has a meter.
- **What success looks like:** stool should be clear yellow liquid. If it is still brown 2 hours into the second dose, call the clinic.
- **Sedation:** arrange a driver, and no driving for 24 hours.
- **Call for:** repeated vomiting, severe abdominal pain or bloating, dizziness or fainting, confusion, very little urine, or a seizure. Call 911 for chest pain or fainting.
- **Cost:**
  - Ask the pharmacy for the **generic** kit and check the Part D copay ahead of time. A discount-card cash price may be lower than the copay.
  - Manufacturer coupons usually can't be used with Medicare.
  - If the cost is high, call us. We'll switch to the MiraLAX/sports-drink regimen, or Plenvu if it's covered.
  - If he has a Medicare Advantage plan, he should confirm with member services that the colonoscopy doesn't need prior authorization.

## 5. Contingency plan
1. **Nausea or vomiting:** pause, then resume slowly.
   - Avoid routine ondansetron because of QT risk, and avoid metoclopramide and prochlorperazine.
   - If an anti-nausea drug is essential, a single 4 mg dose of ondansetron only after an ECG shows a safe QTc.
   - Call GI rather than adding laxatives on his own.
2. **Can't manage the volume:** switch formulation for the rescheduled date. Options:
   - Plenvu 1 L.
   - Sulfate solution or Sutab tablets, if the BMP is normal and the holds are in place.
   - A 2-day MiraLAX regimen.
3. **Poor prep found at colonoscopy** (any segment scoring below 2 on the Boston scale):
   - Extend the prep the same day with extra PEG or enemas, or
   - Repeat soon, within weeks given the positive FIT, with a 2-day regimen, a longer low-residue diet and a stimulant add-on.
4. **Repeated failure or can't take prep by mouth:** supervised prep, either:
   - A 23-hour observation or inpatient stay with PEG given by nasogastric tube, plus electrolyte checks and IV fluids, or
   - PEG delivered into the small bowel through an upper endoscope on the procedure day.
5. **Colonoscopy truly not feasible:**
   - CT colonography; any finding of 6 mm or larger still needs colonoscopy.
   - Repeating a stool test (FIT or Cologuard) is **not** acceptable after a positive FIT.
   - Colon capsule is not preferred because it needs a heavier prep.

**Follow-up:** the GI nurse will call him to check coverage and copay, go over the written instructions and medication holds, and confirm the date. Review the BMP, CBC and ferritin when they result.

— Oscar Yang, MD, Gastroenterology