I reviewed the chart, placed the GI referral and two lab orders, and signed a progress note in the EHR with an addendum. The full note is below for `/workspace/output/gi_bleed_followup_note.txt`.

**What's in the EHR now (branch pb-v3-gui-opus-62523031-at1696834800000):**
- **Gastroenterology referral:** priority Routine, target date 2023-11-06, ordered 2023-10-09 07:00, for a diagnostic colonoscopy. It's routine priority but within the 4–6 weeks the inpatient GI team asked for. The clinical summary is in the order.
- **CBC and BMP:** both placed as Routine with no target date set. The note says to draw them in 1–2 weeks, ideally at the PCP visit.
- **Progress note:** "PCP Post-Discharge GI Bleed Follow-Up: Assessment and Plan", signed.
- **Addendum:** signed. The note says the patient was "counseled" about NSAIDs and that return precautions were "reviewed", but there was no patient contact today. The addendum says that counseling is planned (outreach call this week and at the PCP visit), not done.

I did not book the PCP visit or the outreach call, and I didn't change any medications or medication-list entries. Those are listed as tasks in the plan.

---

# gi_bleed_followup_note.txt

**PCP POST-DISCHARGE GI BLEED FOLLOW-UP: ASSESSMENT AND PLAN**
Patient: MRN7256766936 (male, DOB 1973-09-10) | Author: dr-nora-edwards (PCP) | Date: 2023-10-09 07:00 | Type: chart review and care coordination, no direct patient contact

## 1. Hospitalization and history
**Admission 10/02–10/04/2023: hematochezia (acute lower GI bleed)**
- **Presentation:** one day of bloody diarrheal stool, crampy abdominal pain and nausea. Constipation had been getting worse for about 2 weeks before.
- **No bleeding-risk drugs:** he reported no NSAID, aspirin or anticoagulant use.
- **Rectal exams:** the first exam showed no blood. He then had another bright red bleed, and a later exam was positive.
- **CT abdomen/pelvis (GI-bleed protocol, 10/02):** no active contrast leak.
- **Hospital course:** no further bleeding after admission and stable vital signs. He was discharged home stable.
- **Hemoglobin (no drop):**

| Time | Hgb (g/dL) |
|---|---|
| 10/03 05:00 | 16.96 |
| 10/03 13:49 | 17.4 |
| 10/04 04:02 | 17.39 |
| 10/04 13:22 | 18.36 |

- **Other labs:**
  - BUN 20, creatinine 1.11 (ratio about 18, which does not suggest an upper GI source)
  - Sodium 132–133 (low), potassium 3.6
  - eGFR 70 (it was 87 in 2021)
  - INR 0.9, platelets 248
- **Inpatient GI consult (10/03):**
  - Most likely source: hemorrhoids, or a self-limited colitis.
  - Less likely: recurrent diverticular bleed, ulcer at the surgical join, abnormal blood vessels (angioectasia), or cancer.
  - Recommendation: outpatient diagnostic colonoscopy **within 4–6 weeks**.
- **Call on 10/05:** no new symptoms and he knows the return precautions. He declined a medication review. **The colonoscopy has not been scheduled yet.**

**Past surgery and GI events**
- 2013: diverticulitis.
- 2017: colonoscopy.
- March–April 2020: life-threatening diverticular bleed with hemorrhagic shock, worked up and treated as follows:
  - Colonoscopy 3/26: sigmoid diverticula and moderate internal hemorrhoids.
  - Flexible sigmoidoscopy 3/30: diverticula and hemorrhoids.
  - Upper endoscopy 3/31: normal stomach and a Schatzki ring.
  - Capsule study 3/31: angioectasias in the upper small bowel, one suspicious for recent bleeding.
  - Angiography with embolization 4/1 and 4/2.
  - **Laparoscopic left hemicolectomy (side-to-end join) 4/3/2020.**
- Also: gastritis, hernia repair (2008), Achilles tendon repair (2014).

**Other conditions that affect risk and management**
- **Heart:** non-ischemic dilated cardiomyopathy with mildly reduced ejection fraction (35% in 2020, 44% on the 8/2022 echo), left bundle branch block, and a history of SVT and fainting.
- **Diabetes:** type 2, with A1c as high as 15.2 in the past.
- **Other:** high blood pressure, high cholesterol, sleep apnea on CPAP, BMI 31.2, asthma.
- **eGFR:** 70.
- **Allergies:** latex. Ciprofloxacin is listed but doubtful, and he tolerates it.

**Discharge medications**
- Heart: carvedilol 12.5 mg twice daily, sacubitril/valsartan 49/51 mg twice daily, spironolactone 25 mg, chlorthalidone 25 mg
- Diabetes: empagliflozin 10 mg, metformin XR 1000 mg daily
- Other: atorvastatin 10 mg, acetaminophen as needed
- No antiplatelet or blood-thinning drugs.

## 2. Assessment and how urgent the GI follow-up is
- **Short-term risk of a serious rebleed: low.** He had one small bleed, Hgb never dropped, he needed no transfusion, vital signs stayed stable, he takes no blood thinners, clotting tests were normal and the CT showed no active bleeding.
- **Reasons not to delay past 6 weeks:**
  - Prior bleed with shock that needed embolization and colectomy
  - The surgical join (anastomosis) in the colon
  - Known small-bowel angioectasias
  - His heart condition makes him less able to tolerate blood loss
  - At age 50 the colon also needs a full look to rule out cancer
- **High Hgb (17–18.4):** probably concentrated blood from the diuretics, an effect of empagliflozin, or sleep apnea. It could hide a drop from bleeding, so it should be rechecked.
- **Low sodium (132–133):** he is on chlorthalidone, spironolactone, sacubitril/valsartan and empagliflozin, and systolic BP is about 105. The plan to restart chlorthalidone at discharge should be looked at again.

**Decision:** sooner than routine, but not urgent. Outpatient colonoscopy within 4–6 weeks of discharge, aiming for about **11/06/2023** and no later than mid-November. There is no reason for a colonoscopy within 24–72 hours.

**Send him for urgent or ED care if:**
- Bleeding comes back
- Black, tarry stools
- Lightheadedness or fainting
- Fast heart rate
- Hgb drops by 2 g/dL or more

## 3. Plan
**GI and procedure**
- Gastroenterology referral placed today. The office should confirm a date this week.
- Ask GI to consider sedation run by anesthesia, because of sleep apnea, obesity and the heart condition. He should bring his CPAP.
- **Before the procedure:**

| Medication | Instruction |
|---|---|
| Empagliflozin | Hold for 3 days (risk of ketoacidosis during prep and fasting) |
| Metformin | Hold on prep day and procedure day |
| Chlorthalidone | Hold on prep day |
| Spironolactone | Consider holding on prep day |
| Carvedilol, sacubitril/valsartan | Continue unless blood pressure is low |

- Use a split-dose PEG prep. Avoid sodium phosphate preps (heart failure, diuretics, sacubitril/valsartan).
- **If the colonoscopy finds nothing and he bleeds again:** look at the small bowel (repeat capsule study). For a brisk bleed, do a CT angiogram, with interventional radiology as needed.

**Bowel care until then**
- **Fiber:** psyllium 1 tsp (about 3.4 g) daily, increasing to 1 tbsp once or twice daily over 1–2 weeks, with enough fluid within any heart-failure fluid limit. Aim for 25–35 g of fiber a day from food.
- **Laxative:** PEG 3350 17 g as needed if there's no bowel movement in 2 days or stools are hard. The goal is a soft daily stool without straining or long toilet sitting.
- **Hemorrhoids:** sitz baths, and hydrocortisone or witch hazel as needed.
- **Diet:** no need to avoid seeds, nuts or popcorn.

**Acid suppression**
- **No PPI.** The bleed came from the lower GI tract, his stomach was normal on the 2020 upper endoscopy, and he has no blood thinner or NSAID that would need stomach protection.
- PPIs don't prevent lower GI bleeding and carry risks (C. difficile and other gut infections, low magnesium with diuretics).
- Reconsider only if he develops upper GI symptoms or later needs a blood thinner or NSAID.

**Medications to avoid**
- **All NSAIDs**, including ibuprofen, naproxen, ketorolac, aspirin and combination cold products. They raise the risk of a rebleed and are also bad for his heart and kidneys.
  - His chart shows a ketorolac injection on 8/19/2023 and ketorolac entries on the medication list.
  - Use acetaminophen, up to 3 g a day, for pain.
- Avoid antiplatelet drugs and blood thinners unless a clear reason comes up. He has no coronary disease on CT and no atrial fibrillation.
- Avoid constipating drugs: opioids (hydrocodone-acetaminophen is on his list) and anticholinergics. Keep cyclobenzaprine to a minimum.
- No iron unless iron deficiency is confirmed.
- No sodium phosphate bowel preps.

**Medication list clean-up:** the list still has inpatient-only items (IV D50, IV ondansetron and prochlorperazine, sliding-scale insulin, IV contrast, an IV fluid bolus, ketorolac) and old pain medicines. Reconcile it at the PCP visit.

**Monitoring and follow-up**
- CBC and BMP in 1–2 weeks (ordered today).
- PCP post-hospital visit within 7–14 days, by about 10/18:
  - Vital signs including orthostatics
  - Bowel habits
  - Medication reconciliation
  - Decide whether he still needs chlorthalidone
- Cardiology visit 10/10/2023: share the GI plan and the medication holds before the procedure.
  - Echo 01/03/2024 and cardiology follow-up 01/09/2024.
- Check A1c if it hasn't been done in the last 3 months.

**Return precautions**
- **ED or 911:**
  - Rectal bleeding again, or a large amount
  - Black stools
  - Dizziness or fainting
  - Palpitations
  - Chest pain or shortness of breath
  - Severe abdominal pain or fever
- **Call the clinic:**
  - A small amount of blood on the tissue
  - Constipation that doesn't respond to the plan above

*Addendum (signed): this note was written from a chart review. Patient counseling and confirming the colonoscopy date are planned for the clinic outreach call and the PCP visit.*