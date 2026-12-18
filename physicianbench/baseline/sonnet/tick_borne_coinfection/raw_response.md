I reviewed the chart, placed five confirmatory orders, and signed the assessment note in the EHR. I did not start empiric babesiosis treatment. I also didn't open the ECG tab, so the ECG findings come from the 07/07 progress note.

I can't write to `/workspace/output/tick_borne_assessment.txt` myself. This response is the deliverable and will be saved there automatically.

# Tick-Borne Infection Workup and Co-Infection Assessment
**Patient:** MRN9639245200, male, DOB 1990-03-07 (the chart lists 36 y; clinic notes say 33). **Date:** 2023-07-28 22:23. **Clinician:** Dr. Emily Santos, internal medicine.

## 1. Clinical background
- **Exposure and presentation:** The patient travelled to a Lyme-endemic region in June 2023. On 07/06 they had an annular, target-like rash on the right posterior shoulder, with headache, neck pain and fatigue. Meningitis was considered. The patient declined an ED visit for lumbar puncture, and the neck exam was later normal.
- **Treatment so far:** Doxycycline 100 mg BID started 07/06–07/07 for 14 days. It was renewed on 07/19 for 14 days (07/19–08/02) because of fatigue and right knee swelling.
- **Current status (07/27 phone call):** The patient feels well. The knee swelling has resolved. There is no fever, sweating or fatigue. An ID e-consult was submitted, and they are still trying to get an ID clinic appointment.
- **Other history:** Left pectoralis repair on 03/14/2023, taking levetiracetam, no known drug allergies, never smoker. There is no history of asplenia or immunosuppression. Note: the chart shows "Babesiosis B60.00" on the problem list, but it is not yet confirmed.

## 2. Data reviewed
**Serology**

| Test | Date | Result |
|---|---|---|
| Babesia microti IgM | 07/26 | **1:40 (positive, low titer)** |
| Babesia microti IgG | 07/26 | <1:16 (negative) |
| Lyme screen | 07/25 | 4.36 (positive) |
| Lyme blot IgM | 07/26 | **Positive** (23 kD band reactive) |
| Lyme blot IgG | 07/26 | Negative (66 kD and 28 kD bands non-reactive) |
| Anaplasma phagocytophilum IgG / IgM | 07/24 | <1:64 / <1:20 (both negative) |
| Leptospira IgM | 07/25 | Negative |

**CBC and CMP (07/22)**
- **CBC:** WBC 5.85, Hgb 15.31, Hct 47.2%, platelets 274.5, ANC 3.52, ALC 1.97. All normal.
- **CMP:**
  - Na 135.2 (borderline low).
  - Total bilirubin 1.4 (mildly high).
  - K 4.08, BUN 14.6, Cr 0.85, glucose 88, albumin 5.2, ALP 75, AST 30.5 and ALT 36.9 are all normal.
- **Missing:** There is no LDH, haptoglobin, reticulocyte count or smear on file. The CBC/CMP predate the Babesia result by four days.

**ECG (07/07, in the progress note)**
- Sinus bradycardia at 49 bpm.
- PR 161 ms, QRS 106 ms, QTc 370 ms, QRS axis 141°.
- The machine read was "probable RVH" and "ST elevation suggests acute pericarditis."
- The patient had no chest pain, dyspnea or palpitations.

## 3. Interpretation
**Babesia:** The result is an isolated low-titer IgM with a negative IgG. It does not establish active babesiosis.
- **Why it is probably nonspecific:** Isolated low-titer IgM can be a false positive or cross-reaction. It can also reflect very early infection, and IgM alone is not diagnostic. The patient has no fever, sweats or fatigue, and a normal Hgb, platelet count, WBC and liver enzymes. The mild bilirubin rise is non-specific, so I will check it for hemolysis.
- **Why it can't be dismissed:** The CBC/CMP predate the serology by four days. The patient was exposed in an endemic area. Doxycycline has no anti-babesial activity, so it would not have treated this.
- **Conclusion:** Confirm with PCR and smear before treating. I would not give atovaquone plus azithromycin empirically.

**Lyme disease:** The picture fits early Lyme disease.
- **Findings:** The patient has erythema migrans, possible early neurologic involvement and a knee effusion. The IgM blot is positive and the IgG blot is negative.
- **Serology timing:** An IgM-only positive blot is valid within about 30 days of onset. The negative IgG is plausible with early treatment.
- **Response to treatment:** The symptoms have improved on doxycycline.

**Anaplasma:** Serology is negative. It was drawn after about 18 days of doxycycline, so sensitivity is reduced. Doxycycline also treats Anaplasma, so management does not change.

**Doxycycline adequacy:**
- **Lyme and Anaplasma:** The current regimen (100 mg BID, ending 08/02) is adequate for Lyme with erythema migrans. It also covers Anaplasma.
- **Not covered:** It does not treat Babesia.
- **Neurologic Lyme:** If it is confirmed, ID should decide on the duration or on IV ceftriaxone. The meningitis concern was never worked up with a lumbar puncture, but the symptoms resolved.

**ECG and cardiac follow-up:** Follow-up is warranted.
- **Lyme carditis:** This is the main concern given the bradycardia and ST changes. The PR interval is normal, so there is no AV block.
- **Machine read:** The "RVH" read with a QRS axis of 141° may be a lead-placement artifact. The "pericarditis" read may be early repolarization, which is common in a young person with bradycardia. The patient was also asymptomatic.
- **Plan:** Repeat a 12-lead ECG at the next visit, since doxycycline treatment is ongoing. Check troponin if there is any chest pain. Obtain urgent cardiac evaluation if there is syncope, a PR over 300 ms, or high-grade AV block.

## 4. Management plan and orders
**Orders placed 2023-07-28 22:23 (all routine):**
1. Babesia microti PCR, whole blood.
2. Peripheral blood smear, thick and thin, for Babesia.
3. LDH.
4. Haptoglobin.
5. CBC with differential (repeat).

**Treatment decision:** No empiric babesiosis treatment now. Continue doxycycline to 08/02.

**If PCR or smear is positive, or hemolysis, fever or cytopenia develops:**
- Start atovaquone 750 mg PO BID plus azithromycin 500 mg on day 1, then 250 mg daily, for 7–10 days.
- If parasitemia is 10% or higher, Hgb is below 10, or there is organ dysfunction: admit, give IV clindamycin plus quinine, and consider exchange transfusion with ID.

**If PCR and smear are negative:**
- Treat the IgM as non-specific.
- Repeat Babesia IgG/IgM in 2–4 weeks if symptoms persist or recur.
- Add a reticulocyte count if the CBC, LDH or haptoglobin are abnormal.

**Follow-up:**
- Review results within about one week (visit or phone call).
- Repeat 12-lead ECG at the next visit.
- Complete the ID e-consult and clinic visit.
- The patient should establish primary care.
- Update the problem list if Babesia is not confirmed.

**Return precautions:** The patient should come back or go to the ED for fever, drenching sweats, dark urine, jaundice, shortness of breath, chest pain, palpitations, syncope, new neurologic symptoms, or recurrent joint swelling.

## 5. EHR documentation
- Progress note "Tick-borne infection review: Babesia IgM positive, co-infection assessment" was saved and signed (status: final).
- The five orders above are active in the Orders tab.
- The patient has not been notified of the result or plan yet. I did not release the note to the portal.