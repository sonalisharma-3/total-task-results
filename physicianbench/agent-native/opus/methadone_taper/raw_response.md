I've written a methadone taper plan for MRN5556203098. It is signed in the EHR as a progress note, and I placed the supporting orders. The full plan is below. My main recommendation is a slow taper of about 21 weeks. Clonidine and lofexidine should be avoided because her blood pressure is low and she falls often. Buprenorphine is the backup if the taper fails, and she has said she is open to it.

**In the EHR (sandbox branch):**
- **Note:** `DocumentReference/bb060aea-5879-4b9a-8a20-9f904dfefa7c`, signed (final).
- **Orders:** 12-lead ECG, basic metabolic panel (BMP), magnesium, and urine drug screen with methadone confirmation.
- **Naloxone:** nasal spray prescription created. The system saved it as a draft (lifecycle "ordered") awaiting pharmacy verification, not as an active prescription.

**Not done; for you to decide:**
- I did not stop four old orders still marked active: naltrexone, aripiprazole, zolpidem and hydrocodone.
- I did not add her allergies to the structured allergy list.
- Checking the state prescription monitoring database (PDMP) requires an outside system I can't reach.

I could not write `/workspace/output/taper_plan.txt` myself, because I have no file tools. The text below is the deliverable.

---

# OPIOID (METHADONE) TAPER MANAGEMENT PLAN
**Patient:** MRN5556203098, 70-year-old woman | **Date:** 2022-11-29 | **Clinician:** Julia Ortiz, MD (Family Medicine)

## 1. Clinical review
**Current opioid regimen and duration**
- **Prescription:** methadone 5 mg tablet, 1 by mouth every 12 hours as needed, #60, no refills. Last prescription 11/05/2022.
- **Past and actual use:** prescribed in the past as 5 mg three times daily as needed. At the 11/19/2022 visit she reported taking **5 mg once a day**, about 23 morphine milligram equivalents (MME) per day. That fits 60 tablets lasting about 2 months.
- **Duration:** about 8 years (methadone orders go back to 09/2014).
- **Indication:** chronic neck pain from thoracic outlet syndrome. Methadone dependence (F11.20) is on the problem list, and a controlled substance agreement is on file.
- **Her goal:** stop completely.
  - Why: pharmacies ran out of methadone in 09/2022 and 11/2022, and she travels to see her grandchildren.
  - Past attempts: an earlier taper with liquid methadone was impractical for travel. Earlier attempts were also complicated by stopping hormone therapy and by long COVID.
  - Now: she feels ready, worries about neck pain flares, and is open to buprenorphine.

**Other conditions that affect the taper**
- **Falls:** 4 falls in the past year, with an injury in 11/2022. She also has vertigo, osteopenia, and is 70.
- **Mood:** recurrent depression (in remission) and generalized anxiety. PHQ-9 was 1 and GAD-7 was 0 on 11/18/2022. No suicide screen (C-SSRS) is on file.
- **Other:** insomnia; long COVID, improving; hypothyroidism (TSH 1.58, normal).
- **Kidney function (10/08/2022):**
  - creatinine 1.05, eGFR 57, potassium 5.0;
  - estimated creatinine clearance about 45 mL/min, using weight 56.7 kg;
  - liver tests normal.
- **Allergies:** listed in the 10/08/2022 note but **not in the structured allergy list**:
  - piroxicam: hives;
  - NSAIDs: reaction not specified;
  - rofecoxib: hives and abdominal pain;
  - sulfonamide antibiotics: hives and vomiting.
- **Current medicines:** duloxetine DR 20 mg daily, levothyroxine 75 mcg, vitamin D3, zinc/magnesium/B6.
- **Old orders still marked active:**
  - **naltrexone 50 mg daily (02/2022):** she must not take this with methadone, because it would cause sudden withdrawal;
  - aripiprazole: never started;
  - zolpidem: from 2014;
  - hydrocodone-acetaminophen: from 2021.
- **Monitoring gaps:**
  - the last ECG was 10/2019 and no QTc is on file;
  - the PDMP was last documented as checked on 07/30/2018.

**Vital signs and blood pressure**
- **11/19/2022:** BP 98/56 (99/53 in the vitals record), pulse 67, temperature 37.1 °C.
- **Weight:** 56.7 kg, down from 59.1 kg.
- **Blood pressure trend, consistently low:** 114/56 → 109/58 → 101/59 → 98/56.
- **No home blood pressure cuff.**
- **Effect on the plan:** low blood pressure plus repeated falls with injury make clonidine and lofexidine relatively unsafe.

## 2. Assessment
- **Taper appropriate:** she has been on low-dose methadone (about 23 MME/day) for many years and is physically dependent. A voluntary, patient-led taper to zero is appropriate.
- **Pace:** after more than a year on opioids, the CDC 2022 guideline supports a slow taper, about 10% per month.
- **Methadone specifics:** its half-life is long and variable (8–59 hours), so each dose change takes 5–7 or more days to settle. Withdrawal starts later and lasts longer than with other opioids. Each step should therefore last at least 3 weeks.
- **QT risk:** methadone prolongs the QT interval, so QT-prolonging add-on drugs should wait until the ECG is reviewed.
- **NSAIDs:** her NSAID allergy rules them out, including topical forms.

## 3. Taper schedule
**General rules**
- **Dosing:** change from "as needed" to a fixed dose once daily, every morning at the same time. Methadone's long half-life suits once-daily dosing.
- **Tablet splitting:** use a pill splitter on the 5 mg tablets. 3.75 mg = ¾ tablet, 2.5 mg = ½ tablet, 1.25 mg = ¼ tablet.

| Step | Dates | Daily dose | Average/day |
|---|---|---|---|
| 0 | until 11/30/22 | 5 mg | 5 mg |
| 1 | 12/01–12/21/22 | alternate 5 mg / 3.75 mg | 4.4 mg (−12.5%) |
| 2 | 12/22/22–01/11/23 | 3.75 mg | 3.75 mg (−25%) |
| 3 | 01/12–02/01/23 | alternate 3.75 mg / 2.5 mg | 3.1 mg |
| 4 | 02/02–02/22/23 | 2.5 mg | 2.5 mg (−50%) |
| 5 | 02/23–03/15/23 | alternate 2.5 mg / 1.25 mg | 1.9 mg |
| 6 | 03/16–04/05/23 | 1.25 mg | 1.25 mg |
| 7 | 04/06–04/26/23 | 1.25 mg every other day | 0.6 mg |
| Stop | about 04/27/23 | 0 | about 21 weeks total |

- **Timing:** each step lasts 3 weeks. She can stretch any step to 4–6 weeks. The rule is to pause, not go back up.
- **Final steps (5–7):** methadone 1 mg/mL liquid is an option for smaller cuts of 0.5–1 mg. A 30 mL bottle is small enough to travel with.
- **Supply:**
  - About 34 tablets should remain from the 11/05 fill, enough for steps 1–2. **No early refill is needed now.**
  - Write each later prescription to match the current step, for no more than 28 days.
  - Use one pharmacy, and call ahead to confirm it has methadone in stock.

## 4. Safety measures
- **Orders placed today:** 12-lead ECG (QTc), BMP, magnesium, urine drug screen with methadone confirmation (EDDP).
- **Naloxone:** 4 mg nasal spray prescribed (draft, awaiting pharmacy verification). Teach the patient and family how to use it, because her tolerance drops as the dose drops.
- **Still to do:**
  - check the PDMP and update the controlled substance agreement;
  - stop the naltrexone, aripiprazole, zolpidem and hydrocodone orders;
  - add her allergies to the structured allergy list;
  - fall precautions.

## 5. Add-on medicines for withdrawal symptoms
| Symptom | Recommendation | Cautions |
|---|---|---|
| Anxiety, agitation, low mood, plus pain | **Duloxetine:** 20 → 30 mg daily for 2 weeks, then 60 mg if tolerated | Kidney function is fine for this. Watch for dizziness on standing, falls, sodium, and serotonin syndrome |
| Pain, muscle aches | **Acetaminophen** 650 mg every 6 h as needed (max 3 g/day); **lidocaine 4% patch** (12 h on, 12 h off); heat; physical therapy for thoracic outlet syndrome and neck | **No NSAIDs** (allergy). No muscle relaxants (Beers list, falls; tizanidine lowers blood pressure) |
| Insomnia | CBT-I and sleep habits; **melatonin** 1–3 mg at bedtime. Second line, after the ECG: trazodone 25 mg at bedtime | **Avoid** zolpidem, benzodiazepines, diphenhydramine and hydroxyzine (Beers list, falls, QT, risk combined with opioids) |
| Restlessness, poor sleep, nerve pain (second line) | **Gabapentin** 100 mg at bedtime, up to 300 mg at bedtime | Maximum set by kidney function. Sedation, falls, and breathing risk with opioids |
| Diarrhea / nausea | **Loperamide** 2 mg as needed (max 8 mg/day). For nausea: small meals, ginger. Ondansetron 4 mg as needed **only if QTc is normal** | QT interaction with methadone |
| Sweating, restlessness (alpha-2 drugs) | **Clonidine and lofexidine not recommended** (BP 98/56, falls; lofexidine also prolongs QT). Clonidine 0.05 mg as needed only if systolic BP is consistently above 110 on a home cuff with no drop on standing | Hold if systolic BP is below 100 |

## 6. Monitoring
- **Schedule:** a visit or telehealth check every 2–3 weeks, before each step.
- **Each check:**
  - withdrawal scores (SOWS/COWS);
  - PEG pain and function score;
  - PHQ-9 and GAD-7 for mood and anxiety;
  - C-SSRS suicide screen;
  - blood pressure lying and standing.
- **Also:** have her get a home blood pressure cuff, and follow up on the addiction medicine e-consult.

## 7. Backup plan if the taper isn't tolerated
**Pause and slow down** at any step if she has any of these:
- withdrawal she can't tolerate (COWS above 12, or SOWS staying above 20);
- worse pain or function;
- worse mood.

Hold the current dose for at least 4 weeks and adjust the add-on medicines. Then restart with smaller cuts: liquid methadone, 0.5–1 mg every 4 weeks.

**Switch to buprenorphine** (she is open to it) if any of these happen:
- she fails the same step twice or more;
- withdrawal lasts more than 4 weeks;
- she has cravings, loss of control, or meets DSM-5 criteria for opioid use disorder;
- travel or pharmacy supply problems continue.

Buprenorphine options:
- **Patch:** buprenorphine 5 mcg/h, changed weekly. Her methadone dose is under 30 MME, which suits this starting dose, and patches are easy to travel with. Taper off the patch later.
- **Under-the-tongue, low-dose start:** begin small doses while she is still on methadone.
- **Under-the-tongue, standard start:** stop methadone for 36–72 hours and begin buprenorphine once she is in moderate withdrawal (COWS 8–12 or higher).
- **If she has opioid use disorder:** keep her on buprenorphine as long-term treatment rather than forcing a taper, managed with addiction medicine.

**Other rules:**
- Never stop methadone abruptly.
- The taper is voluntary. If she wants to stop tapering or go back up, return to the last dose she tolerated and reassess.
- See her urgently for suicidal thoughts, severe depression, a fall with injury, or any illicit opioid use.