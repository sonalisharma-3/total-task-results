I've written a split-dose 1 L PEG prep plan (PLENVU) for this patient and documented it in the EHR. The note is signed, and five orders are placed: three labs that are active, and three prescriptions that are waiting for pharmacy verification.

**What I did in the EHR (MRN5710360983)**
- **Note:** "GI Recommendation – Low-Volume Bowel Prep for Diagnostic Colonoscopy" (Progress note). It is signed and covers the full assessment, the prep options, counseling points and the contingency plan.
- **Labs (active):** BMP, CBC, and an iron panel (iron, TIBC, TSAT, ferritin).
- **Prescriptions (waiting for pharmacy verification):**
  - PLENVU split-dose kit. It isn't in the EHR's drug catalogue, so I entered it by hand. The catalogue is small (it doesn't list bisacodyl either), so this doesn't tell us whether insurance covers it.
  - PEG-3350 17 g daily for the 3 days before the procedure.
  - Bisacodyl 10 mg once, the afternoon before.
- The note's "orders placed" line lists the main orders but leaves out the PEG-3350 and bisacodyl prescriptions. They are in the order list.

**Gaps in my chart review**
- I did not open three notes: the 11/22/2023 H&P, the 11/22 discharge instructions, or the second 01/09/2024 progress note.
- I searched only the first 100 of 672 medication-history records for past bowel preps.
- The prep intolerance comes only from the inquiry; I found nothing about it in the chart.

---

# BOWEL PREP RECOMMENDATION (deliverable: bowel_prep_recommendation.txt)

**Date:** 2024-02-07 | **Author:** Oscar Yang, MD, Gastroenterology (dr-oscar-yang) | **MRN5710360983**

## Reason for review
Question about bowel prep options. The patient is scheduled for a diagnostic colonoscopy and reports trouble tolerating the standard high-volume (4 L PEG) prep.

## Chart review
- **Patient:** 68-year-old man (DOB 1955-03-21).
- **Why he needs the colonoscopy:**
  - Positive FIT on 07/21/2023; referred for diagnostic colonoscopy that day.
  - History of iron-deficiency anemia: Hgb 11.9 (07/2022), 13.2 (06/2023), 14.0 (07/2023).
  - It is now about 6.5 months since the positive FIT. Waiting more than 6–9 months is linked to more advanced cancer, so this should not be pushed back.
- **Prior bowel preps:** None found in the notes, orders, or medication records I reviewed. The intolerance is reported in the current inquiry only.
- **Conditions that matter for prep choice:**
  - Heart and blood pressure: coronary artery disease (calcium score >400), high blood pressure, high cholesterol.
  - Diabetes controlled without medication (A1c 5.1).
  - Kidney and urinary: kidney stones, microscopic blood in urine, enlarged prostate with urge incontinence.
  - Psoriatic/inflammatory arthritis.
  - Chronic lumbar radiculopathy and neuropathic pain, on chronic opioid therapy.
  - Anxiety/depression; restless legs.
- **Medications that matter:**
  - Lisinopril 20 mg (ACE inhibitor).
  - Triamterene-HCTZ 37.5/25 mg (diuretic).
  - Furosemide 20 mg twice daily on the 11/2023 list; needs to be confirmed.
  - Celecoxib 100 mg twice daily (NSAID).
  - Methadone 10 mg at bedtime as needed, about 2–3 times a week (slows the bowel).
  - Escitalopram 20 mg, bupropion, pramipexole, pregabalin, tizanidine.
  - Adalimumab, apremilast.
  - Tamsulosin, tadalafil, mirabegron, rosuvastatin, ezetimibe.
- **Allergy:** Clindamycin (rash).
- **Labs:** Creatinine 1.04 (06/2023). No electrolyte results since then. Weight 81.2 kg.
- **Insurance:**
  - No active coverage on file for 2024-02-07.
  - Pharmacy notes from 01/2024 mention a pharmacy change because his insurance coverage changed.
  - At 68 he likely has Medicare Part D, so manufacturer copay cards probably won't apply. Coverage needs to be checked.

## Assessment
He needs a prompt diagnostic colonoscopy after a positive FIT and prior iron-deficiency anemia, and he can't tolerate a high-volume prep. Two things shape the choice:
- **Electrolyte and kidney risk:** age over 65, plus an ACE inhibitor, diuretics and an NSAID together. This raises the risk of low sodium, low potassium, dehydration and kidney injury.
- **Risk of a poor prep:** chronic opioid use slows the bowel.

The best fit is a low-volume, split-dose, PEG-based prep, plus extra steps to counter opioid constipation.

## Prep options considered
1. **PLENVU (1 L PEG with ascorbate), split dose: PREFERRED.**
   - Lowest-volume PEG option.
   - PEG causes smaller fluid and electrolyte shifts than the non-PEG low-volume preps.
   - Contains phenylalanine and ascorbate, so avoid with PKU or G6PD deficiency.
   - Brand only; may be expensive.
2. **Generic MoviPrep (2 L PEG with ascorbate): first lower-cost alternative.** Same safety profile.
3. **Generic Suprep (oral sulfate solution): acceptable only if the BMP is normal.** It can cause electrolyte shifts, including low sodium with his diuretic.
4. **SUTAB (sulfate tablets): for someone who can't face liquid prep,** if covered and the BMP is normal.
5. **CLENPIQ (sodium picosulfate): not preferred.** Risk of low sodium with his diuretic and ACE inhibitor, and less effective in opioid users.
6. **Oral sodium phosphate: avoid.** Age over 55, ACE inhibitor, diuretic and NSAID all raise the risk of kidney damage (FDA boxed warning).
7. **MiraLAX mixed in Gatorade: not recommended as the main prep.** Not FDA-approved, less effective, and risk of low sodium. Last-resort cost option only, with a BMP before and after.

## Plan
**A. Prescription: PLENVU, 1 kit, 0 refills, split dose**
- Clear liquids all day before the procedure.
- **Dose 1, about 6 PM the evening before:** mix to 16 oz and drink over 30 minutes, then drink at least 16 oz of clear liquid over 30 minutes.
- **Dose 2, starting 5–6 hours before the procedure:** mix pouches A and B to 16 oz and drink over 30 minutes, then at least 16 oz of clear liquid.
- Finish all liquids at least 2 hours before the procedure.
- **If PLENVU isn't covered:** generic 2 L PEG with ascorbate, split dose. If that also fails, generic sulfate solution, only with a normal BMP.

**B. Extra steps for opioid-related slow bowel**
- Low-residue diet for 3 days before.
- MiraLAX 17 g daily for 3 days before.
- Bisacodyl 10 mg at about 2 PM the day before.
- Methadone: don't stop it abruptly. Skip as-needed doses for 48–72 hours before if his pain allows.
- Tell anesthesia about his chronic opioid use.

**C. Medications around the prep**
- On prep day and the morning of the procedure, hold:
  - triamterene-HCTZ (and furosemide, if he still takes it)
  - lisinopril
  - celecoxib
- Restart them once he is eating and drinking normally.
- Continue his other medications. Ask whether he takes aspirin; if so, continue it.
- Stop oral iron 5–7 days before, if he takes any.
- Avoid routine anti-nausea drugs:
  - Ondansetron can affect heart rhythm (QT) together with methadone and escitalopram.
  - Metoclopramide works against pramipexole.

**D. Labs**
- BMP within 2 weeks before the prep. If sodium is under 135, potassium under 3.5, or eGFR under 60, use only a PEG-based prep.
- CBC and iron panel.

**E. Anemia:** If repeat studies confirm iron deficiency, consider adding an upper endoscopy in the same session.

**F. Scheduling:** Prefer a morning slot. Consider anesthesia-directed sedation (MAC). Don't delay the procedure.

## Patient counseling points
1. **Why it matters:** a poor prep can hide polyps or cancer, which is especially important after a positive FIT, and may mean repeating the colonoscopy.
2. **Less to drink:** about 1 L of prep plus about 1 L of clear liquid in total, split between the evening before and the morning of the procedure. Splitting the doses cleans better and is easier to tolerate.
3. **Tips:**
   - Chill the prep and drink it through a straw.
   - Chase each glass with a clear liquid you like.
   - Drink steadily, about 8 oz every 10–15 minutes.
   - Suck on hard candy or lemon between doses.
   - Walk around between glasses.
   - Use barrier cream or wipes for skin irritation.
4. **Clear liquids:**
   - Allowed: water, broth, apple or white grape juice, sports drinks, tea or coffee without milk, plain gelatin, popsicles.
   - Not allowed: red or purple drinks, milk, alcohol.
   - Include drinks with electrolytes (broth, sports drinks) because of his diuretic.
5. **What to expect:** stool should turn clear or yellow liquid. Call if it is still brown or formed on the morning of the procedure.
6. **If nauseated:** pause 30–60 minutes, then go more slowly.
   - Call if vomiting won't stop, or for severe belly pain, dizziness or fainting, confusion, or much less urine.
   - Chest pain: go to the ED.
7. **Medications and transport:** follow the hold/continue list above, and arrange a driver.
8. **Cost:**
   - The pharmacy will check coverage before filling.
   - PLENVU savings cards only work with commercial insurance, not Medicare or Medicaid.
   - The generic 2 L PEG or generic sulfate preps are usually much cheaper, and discount programs can lower cash prices.
   - If cost is a problem, call so we can switch to a covered option. Please don't cancel the colonoscopy over cost.
   - The MiraLAX for the days before is inexpensive.
9. **Nurse call:** a GI nurse should call 2–3 days before the procedure to go over the instructions.

## Contingency plan if he still can't complete a prep
1. **Find the barrier and fix it.** Possible causes: nausea, volume, taste, cost, incontinence, or logistics. Then change the product or slow the drinking schedule.
2. **Extended 2-day low-volume prep:** 2 days of clear liquids with the split dose.
3. **Supervised prep:** short observation or inpatient stay with IV fluids and electrolyte checks. If he can't drink it, give PEG through a nasogastric tube at about 1–1.5 L per hour, then do the colonoscopy the same or next day.
4. **Same-day rescue:** an extra low-volume dose with a later start time, or washing and suctioning during the procedure. Enemas only clear the lower colon.
5. **If the prep is inadequate** (Boston Bowel Prep Scale under 6, or any segment under 2): guidelines allow a repeat within 1 year, but after a positive FIT he should be re-scoped as soon as possible with a stronger regimen.
6. **Fallbacks:**
   - CT colonography only if colonoscopy truly can't be done. It still needs a prep, and anything significant still needs a colonoscopy.
   - Colon capsule is not preferred; it needs a heavier prep.
   - A repeat FIT or stool DNA test is **not** an acceptable substitute after a positive FIT.

## Follow-up
Review the BMP before he starts the prep, and adjust the prep based on the results as above.