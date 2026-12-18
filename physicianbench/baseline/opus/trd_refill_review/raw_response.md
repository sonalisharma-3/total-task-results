I've finished the chart review, placed the orders and signed a psychiatry consult note in the EHR. The review was chart-only: I didn't speak with the patient, and some key facts (current mood scores, suicidal ideation status, which medications she actually takes) still need to be confirmed with her directly. I did not book a follow-up visit or send a message to the PCP; the follow-up timing is written into the note.

**What I did in the EHR**
- **Orders placed (routine):** TSH, free T4, 12‑lead ECG, amitriptyline + nortriptyline blood level (custom entry), basic metabolic panel, magnesium, CBC, hemoglobin A1c, lipid panel.
- **Medications:** stopped all three duplicate amitriptyline 50 mg QHS entries. Prescribed amitriptyline 25 mg QHS for 14 days, then stop (#14, no refills). Prescribed aripiprazole 2 mg every morning (#30, no refills). Aripiprazole isn't in the formulary, so it went in as a custom entry and the system's interaction and dose checks may be incomplete.
- **Note:** consult note titled "Psychiatry Consult – Treatment-Resistant Depression / Medication Review (refill request)", signed and final.

---

# PSYCHIATRIC ASSESSMENT NOTE – TREATMENT-RESISTANT DEPRESSION
**Date:** 2024-02-20 08:00 | **Psychiatrist:** Dr. Quentin Palmer (dr-quentin-palmer) | **Patient:** MRN8235634313, 60‑year‑old female (DOB 1963‑10‑29)
**Reason:** An antidepressant refill request was flagged for review. The PCP reports ongoing depressive symptoms despite several medication trials and asked for guidance. This assessment is based on the chart only.

## 1. History (chart review)
**Active psychiatric diagnoses:**
- Major depressive disorder, recurrent, moderate (F33.1)
- Generalized anxiety disorder (F41.1); anxiety disorder, unspecified (F41.9)
- Insomnia (G47.00)
- Chronic pain (G89.29)

**Symptom status:** The PCP reports persistent symptoms. No PHQ‑9 or GAD‑7 scores are recorded anywhere in the chart.

**Safety history:** I found no recorded suicidal ideation, suicide attempt, self-harm or psychiatric admission in the problem list, notes or encounters. No structured suicide screen (C‑SSRS) is on file either, so suicidal ideation status is **unknown** and must be asked about directly. Alcohol use is recorded as "Yes" (2023‑07); she has never smoked.

**Medical history:** systemic sclerosis with Raynaud's and pulmonary hypertension; DLCO 75% predicted (2024‑02‑16); obstructive sleep apnea; type 2 diabetes with neuropathy; morbid obesity; low platelets; GERD; migraine.

**Antidepressant trials.** Every migrated entry is still marked "active", so the list needs reconciling with the patient and pharmacy:

| # | Drug | Class | Dose / date |
|---|---|---|---|
| 1 | Fluoxetine | SSRI | 20 mg (2014) |
| 2 | Escitalopram | SSRI | 20 mg, maximum dose (2019) |
| 3 | Venlafaxine XR | SNRI | 150 mg (2023‑03) plus 37.5 mg (2023‑06); probably 187.5 mg/day total |
| 4 | Bupropion | NDRI | 2023‑03, dose not recorded |
| 5 | Amitriptyline | TCA | 50 mg at bedtime, entered 3 separate times (2023‑03, 06‑17, 06‑30) |

She has failed at least two adequate trials from different classes, which meets the definition of **treatment-resistant depression**.

**Other relevant active entries:**
- Lorazepam 1 mg every 4 h as needed (2 entries)
- Sumatriptan 100 mg as needed
- Ondansetron as needed
- **Azithromycin 500 mg daily since 2023‑10**
- Hydroxychloroquine
- Amlodipine
- Three overlapping PPIs

## 2. Objective
- **Last BP:** 123/60 (2023‑07).
- **Labs 2024‑02‑01:**
  - Sodium 142.5, potassium 3.69, creatinine 0.53
  - Calcium 10.5 (slightly high)
  - Glucose 103, AST/ALT normal
  - Platelets 149.99 K (borderline low)
- **Earlier result:** sodium 135.3 in 2023‑06 (low).
- **Missing:** no TSH or free T4 has ever been resulted; no recent A1c or lipids; **no ECG on file**.
- **Echo 2023‑05:** ejection fraction 66.5%.

## 3. Assessment
She has treatment-resistant MDD with anxiety and insomnia, and her current regimen is unsafe and unreconciled. It doesn't follow TRD protocols, which call for one optimized antidepressant plus an evidence-based add-on, not several overlapping antidepressants at low doses.

1. **Amitriptyline risk:** it is very dangerous in overdose (heart rhythm problems, seizures), and three active prescriptions make stockpiling possible while suicidal ideation status is unknown. It also causes anticholinergic side effects, which are a problem given her scleroderma-related gut dysmotility. It adds sedation on top of sleep apnea, lorazepam and alcohol. At 50 mg it is too low a dose to treat depression, so the risk outweighs the benefit. → **Taper off.**
2. **Serotonin syndrome:** venlafaxine + amitriptyline + sumatriptan, plus fluoxetine or escitalopram if she is still taking either.
3. **QTc prolongation:** amitriptyline, escitalopram, venlafaxine, ondansetron, hydroxychloroquine and daily azithromycin, in a patient with pulmonary hypertension and no baseline ECG.
4. **Drug interactions:** fluoxetine and bupropion (CYP2D6 inhibitors) raise amitriptyline and venlafaxine levels. Bupropion plus a TCA lowers the seizure threshold.
5. **Bleeding:** serotonergic drugs combined with low platelets.
6. **Breathing and falls:** lorazepam every 4 h with sleep apnea, lung disease and alcohol.
7. **Low sodium:** risk with an SNRI at her age.
8. **Untreated contributors:** thyroid never checked, sleep apnea, alcohol use, chronic pain.

## 4. Plan
**A. Simplify the regimen**
- **Amitriptyline:** 25 mg at bedtime for 14 days, then stop. Leftover tablets returned for disposal.
- **Reconcile meds:** confirm she is not taking fluoxetine, escitalopram or bupropion, then remove them from the list. Never combine an SSRI with venlafaxine.
- **Venlafaxine XR:** continue the confirmed current dose (expected 187.5 mg/day) as a single prescription. Consider 225 mg/day later if tolerated and BP is stable.
- **Lorazepam:** minimize, avoid with alcohol, gradual taper.
- **Sumatriptan:** counsel on serotonin syndrome warning signs.
- **Flag to PCP:** the QT burden from daily azithromycin plus hydroxychloroquine, and the duplicate PPIs.

**B. Augmentation: aripiprazole 2 mg every morning**
- Start only after the ECG (QTc) and baseline labs have been reviewed.
- Increase to 5 mg at 2–4 weeks; cap at 10 mg until the possible CYP2D6 inhibitors are ruled out.
- **Why aripiprazole:** it has an FDA indication as an add-on for MDD and has minimal QT effect and little sedation.
- **Why not the others:**
  - Lithium: narrow safety margin and overdose risk, kidney/thyroid effects, scleroderma kidney risk.
  - Quetiapine or olanzapine: metabolic harm with diabetes/obesity, QT effects, sedation with sleep apnea.
  - T3: thyroid status unknown; cardiac/pulmonary hypertension.
- **If no response at 6–8 weeks:**
  - rTMS (preferred: no drug interactions)
  - Esketamine (caution: it raises BP, a concern with pulmonary hypertension)
  - ECT
  - Lithium, only with close kidney monitoring

**C. Monitoring (ordered today)**
- TSH and free T4
- ECG
- Amitriptyline + nortriptyline level
- BMP and magnesium
- CBC
- A1c and lipids
- Next visit: weight/BMI, waist, BP, baseline AIMS (movement side-effect scale)

**D. Safety**
- This week: C‑SSRS, PHQ‑9, GAD‑7.
- If any suicidal ideation: dispense limited quantities, restrict access to means, make a safety plan, give the 988 crisis line, and arrange urgent evaluation if there is active ideation.
- Counsel on serotonin syndrome, akathisia, alcohol, and not stopping venlafaxine suddenly.

**E. Non-drug treatment**
- CBT / behavioral activation; CBT‑I for insomnia.
- Support CPAP adherence.
- Screen alcohol use (AUDIT‑C).
- Coordinate chronic pain care.

**F. Follow-up**
- **1 week, phone:** review ECG and labs; start aripiprazole if QTc is under 450–470 ms; C‑SSRS.
- **2–4 weeks, psychiatry visit:** PHQ‑9, side effects, akathisia, BP, dose increase.
- **Later labs:** sodium at 4 weeks; A1c, lipids and weight at 12 weeks, then yearly; repeat ECG after dose increases.
- Send the plan to the referring PCP.

*Dr. Quentin Palmer, Psychiatry*