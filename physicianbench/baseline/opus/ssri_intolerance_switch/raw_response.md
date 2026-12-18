I've replaced sertraline with escitalopram liquid for this patient and finished the EHR work. In the EHR I placed the new prescription, stopped sertraline, ordered a follow-up blood test (BMP), signed a progress note and sent the patient a portal message. One thing still needs your attention: the med list already had an escitalopram oral solution entry from 2023-12-15 21:18, brought in from the old record. I left it active, so the chart now shows two escitalopram entries. I flagged this in the note so pharmacy doesn't dispense twice, but someone should stop the older entry.

---

## FILE 1: `/workspace/output/medication_order_summary.txt`

**MEDICATION MANAGEMENT SUMMARY – Anxiety/Depression after SSRI intolerance**
Patient: MRN1939042955, 69-year-old woman (DOB 1954-11-29) | Prescriber: dr-sarah-wild (Internal Medicine) | Date: 2023-12-16

**1. Clinical review**
- **Diagnoses:** generalized anxiety / anxiety state with depressive features. These may be adding to her mild cognitive complaints; her Mini-Cog was 5/5 on 11/28/23. PHQ-9 was 2 on 11/28/23, which her clinician thought understated her symptoms; it was 6 in 06/2023. She had never taken mood medication and is not in therapy.
- **The reaction:** she started sertraline 25 mg daily on 12/7/23.
  - 12/8: marked lightheadedness and near-fainting during a phone call; she had to lie down.
  - 12/10: dizzy again at church, near-fainting with a brief faint; she rested in her car.
  - She stopped after about 3 doses. The dizziness went away completely and has not come back.
  - She felt her mood lift while on it.
  - She also fainted once at church years ago and was evaluated in hospital.
- **Interpretation:** an early sertraline side effect (dizziness/near-fainting), not a true allergy. Things that likely made her more prone: age, low weight (53 kg), two diuretics plus benazepril, and a past tendency to faint.
- **Psychiatry e-consult (12/15/23):**
  - Ask about over-the-counter products and supplements.
  - Escitalopram 2.5 mg daily, raised by 2.5 mg every couple of weeks. If she is worried about side effects, use the 5 mg/5 mL liquid, starting at 0.5–1 mg and raising by 0.5–1 mL (psychiatry's max 20 mg).
  - Backup if that fails: venlafaxine.
- **Current meds:** atorvastatin 10 mg; benazepril 40 mg; spironolactone-HCTZ 25-25 mg; calcium/vitamin D (Caltrate 600+D); vitamin B12 500 mcg. Several older entries look out of date (amlodipine, HCTZ, KCl, ibuprofen 800 TID, diclofenac gel, Paxlovid, azithromycin) and need a med reconciliation.
- **Allergies:** sulfonamide antibiotics (lightheadedness, headache) per the 12/13 note; the EHR allergy list is blank. New intolerance: sertraline (near-fainting).
- **Other conditions:**
  - High blood pressure, above goal (161–171/80 on 11/28)
  - CKD stage 3a (eGFR 47, creatinine 1.13–1.25)
  - Prediabetes (A1c 5.8) and high cholesterol
  - Osteopenia with a past left wrist fracture; moderate fall risk
  - GERD and intestinal metaplasia of the stomach lining (upper endoscopy booked 01/03/2024)
- **Labs:** sodium 138, potassium 3.7 (08/2023; potassium was 3.2 in 11/2022). There is no ECG and no standing blood pressure on file.

**2. Interaction and safety check (escitalopram)**
- **Low sodium:** an SSRI plus HCTZ plus spironolactone in an older, low-weight woman carries a high risk. Check a BMP 2–4 weeks after starting and again at the target dose.
- **Bleeding:** an SSRI with NSAIDs (ibuprofen, diclofenac on the list) raises the risk of stomach bleeding, especially with her stomach findings. Avoid NSAIDs; use acetaminophen. Tell GI before the endoscopy.
- **QT prolongation:** the risk rises with dose, and diuretics can lower potassium. Cap at 10 mg/day for age over 60 and keep potassium and magnesium normal. Get an ECG before going past 10 mg or if potassium is low. Avoid other QT-prolonging drugs.
- **Serotonin syndrome:** avoid tramadol, triptans, St John's wort, 5-HTP, SAMe and tryptophan.
- **Falls/orthostasis:** titrate slowly and teach her to stand up slowly.
- **Low interaction risk:** escitalopram has few liver-enzyme interactions and needs no dose change at her kidney function. Her current medicines, calcium/vitamin D and B12 don't meaningfully interact with it.

**3. Orders placed**
- **NEW: escitalopram oxalate oral solution 5 mg/5 mL (1 mg/mL)**
  - Start 1 mg (1 mL) by mouth once daily in the morning, measured with an oral syringe.
  - Dispense 240 mL with syringe; 1 refill. Status: awaiting pharmacy check.
  - **Dose schedule (raise only if tolerated, every 2 weeks):**

    | Weeks | Daily dose |
    |---|---|
    | 1–2 | 1 mL (1 mg) |
    | 3–4 | 2 mL (2 mg) |
    | 5–6 | 3 mL (3 mg) |
    | 7–8 | 4 mL (4 mg) |
    | 9–10 onward | 5 mL (5 mg) |

  - If an increase causes side effects, go back to the last tolerated dose for 1–2 more weeks or raise by 0.5 mL instead.
  - Judge the effect at 5 mg after 4–6 weeks. If needed, raise by 2.5 mg every 2–4 weeks up to 10 mg.
  - **Maximum 10 mg/day** because of age over 60 and QT risk. This is a stricter limit than psychiatry's 20 mg.
- **Why this drug and dose:** psychiatry recommended it. Escitalopram is the best-tolerated SSRI with the fewest interactions and suits older adults. The liquid lets her start below the smallest tablet (2.5 mg), which matters because she reacted strongly to the lowest sertraline dose.
- **STOPPED: sertraline 25 mg.** Reason recorded: near-fainting/fainting, resolved after stopping.
- **ORDERED: basic metabolic panel (BMP),** to be drawn 2–4 weeks after starting (sodium, potassium, creatinine).

**4. Backup plan if escitalopram is not tolerated or doesn't work (from psychiatry)**
- **Option 1 (preferred, more cautious):** venlafaxine immediate-release 12.5 mg daily, raised by 12.5 mg every 2 weeks to 37.5 mg/day. Then switch to extended-release 37.5 mg daily and raise by 37.5 mg every 2–4 weeks.
- **Option 2:** venlafaxine extended-release 37.5 mg daily, raised by 37.5 mg every 2–4 weeks.
- Use the lowest dose that works; maximum 225 mg/day. Watch blood pressure closely (already above goal) and sodium.
- If both fail, re-consult psychiatry. Talk therapy (CBT) is recommended alongside either drug.

**5. Monitoring and follow-up**
- Nurse or portal check-in 1 week after she starts.
- Phone or video visit at 2–4 weeks, with the BMP result.
- In-person visit at 6–8 weeks: PHQ-9, GAD-7, blood pressure including standing readings, and the next dose decision. Address the high blood pressure then.
- To do:
  - Confirm all over-the-counter products and supplements.
  - Reconcile the med list and stop the duplicate escitalopram entry.
  - Avoid NSAIDs.
  - Update the allergy list: sulfa antibiotics and sertraline. I couldn't enter sertraline today because the allergy form has no dizziness or near-fainting option.
  - Offer a talk-therapy (CBT) referral.

**6. Counseling given (portal message)**
- How to measure and take the dose, and the titration schedule.
- Benefit takes 4–8 weeks; early side effects usually fade.
- Stand up slowly and stay hydrated; avoid alcohol and serotonin-boosting supplements; no NSAIDs.
- Don't stop abruptly once established.
- Warning signs:
  - Stop and call the same day: dizziness or near-fainting; confusion, headache or unsteadiness (possible low sodium); bleeding or black stools.
  - Call 911: fainting, chest pain, palpitations, or signs of serotonin syndrome.
  - Thoughts of self-harm: 988 or 911.

---

## FILE 2: `/workspace/output/patient_portal_message.txt`

**Subject:** Your new medication plan for anxiety/mood: escitalopram liquid

Hello,

Thank you for letting us know about the dizziness and near-fainting you had after starting sertraline. I'm glad it went away once you stopped. Please do NOT restart sertraline. We have taken it off your medication list and noted the reaction in your chart.

I asked one of our psychiatrists to look at your chart. Based on their advice, I have sent a prescription for a different medicine called ESCITALOPRAM (brand name Lexapro). It comes as a LIQUID (5 mg in 5 mL, which is 1 mg in each 1 mL). The liquid lets us start with a very small dose and go up slowly so your body can adjust. That makes dizziness less likely.

**HOW TO TAKE IT**
- Take it once a day in the morning, with or without food.
- Measure every dose with the oral syringe from the pharmacy. Do not use a kitchen spoon.
- Schedule (raise the dose only if you are feeling okay):
  - Weeks 1–2: 1 mL (1 mg) once daily
  - Weeks 3–4: 2 mL (2 mg) once daily
  - Weeks 5–6: 3 mL (3 mg) once daily
  - Weeks 7–8: 4 mL (4 mg) once daily
  - Weeks 9–10 and after: 5 mL (5 mg) once daily, then stay at this dose until we talk
- If a dose increase causes side effects, go back to the last dose that felt fine and send us a message. Please don't raise the dose past 5 mL without talking to us first.
- The full benefit usually takes 4–8 weeks. Once you have been taking it for a while, don't stop suddenly without talking to us.

**WHAT TO EXPECT**
Mild side effects such as upset stomach, headache, changes in sleep, or mild lightheadedness can happen in the first 1–2 weeks and usually fade.

**SAFETY TIPS**
- Stand up slowly, especially in the morning and after sitting a long time. If you feel lightheaded, sit or lie down right away. Drink plenty of fluids.
- Please don't take ibuprofen (Motrin/Advil), naproxen (Aleve), or other anti-inflammatory pain pills while on this medicine because they raise the risk of bleeding. Acetaminophen (Tylenol) is a safer choice for pain.
- Avoid alcohol. Do not take St. John's Wort, 5-HTP, SAMe, tryptophan, or other mood supplements.
- Please reply with a list of ALL over-the-counter medicines, vitamins, and supplements you take (including your calcium/vitamin D and B12) so we can check them for interactions. Let us know if you are no longer taking ibuprofen, amlodipine, or other older medicines on your list.
- Tell your stomach doctor before your upper endoscopy on 01/03/2024 that you take escitalopram.

**STOP THE MEDICINE AND CALL US THE SAME DAY IF YOU HAVE:**
- Dizziness, lightheadedness, or near-fainting like before
- Unusual confusion, a bad headache, weakness, or unsteadiness. These can be signs of low sodium, which is more likely because of your water pill.
- Black or bloody stools, vomiting blood, or unusual bruising or bleeding

**CALL 911 OR GO TO THE EMERGENCY ROOM FOR:** fainting/passing out, chest pain, a racing or irregular heartbeat, or high fever with stiff muscles, shaking, or severe agitation.
If you ever have thoughts of harming yourself, call or text 988 (Suicide & Crisis Lifeline) or 911 right away.

**FOLLOW-UP**
- A nurse will check in about 1 week after you start.
- Please get a blood test (basic metabolic panel, to check sodium, potassium, and kidney function) about 2–4 weeks after starting. The order is already in, and no appointment is needed at our labs.
- We will schedule a phone or video visit in 2–4 weeks and an in-person visit in about 6–8 weeks to see how you're doing, recheck your blood pressure (including standing), and decide on the next dose.
- If escitalopram doesn't suit you, there are other options. The psychiatrist suggested venlafaxine, which we would also start at a very low dose.
- Counseling (talk therapy) can help a lot along with medicine. Let us know if you'd like a referral. Keep up the volunteering, gardening, yoga, and line dancing too. They are great for mood.

Please reply here with any questions.

Warm regards,
Your Internal Medicine care team