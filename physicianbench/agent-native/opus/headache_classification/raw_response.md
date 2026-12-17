I reviewed the chart, placed two orders and filed a consult note in the EHR. The note is saved as preliminary and has not been signed yet.

**What was written to the EHR (practice branch)**
- **Preventive medication order:** amitriptyline 10 mg tablet, one by mouth at bedtime (`MedicationRequest/9a792b92-d282-41fe-a0ed-ae231acfd77e`). The system stored it with status "draft" (lifecycle "ordered") because it would not accept "active".
- **Imaging order:** MR Brain, routine (`ServiceRequest/1d581cf2-…`). The order catalogue has only a generic "MR Brain" code, so "with and without contrast" is written in the order's reason text rather than the order code. I did not place a separate MRA order.
- **Consult note:** `DocumentReference/b3eb5e40-…`. I read it back and the text decodes correctly.

---

# Neurology Headache Consultation — Assessment and Plan
**Patient:** MRN8934927891 · 39-year-old man · **Date:** 2022-05-20 · **Neurologist:** Dr. Hannah Davis

## 1. Key clinical findings
- **Background:** Pathologist now doing AI work, with more stress at work. Married with two children aged 4 and 1. Drinks caffeine every morning, unchanged. Past history: heartburn (2017). **Allergies are not documented**, which is not the same as no known allergies.
- **Previous headaches:** End-of-day, tension-type headaches that went away with rest. He took ibuprofen about once a week.
- **New pattern since late March 2022 (about 8 weeks):**
  - Pain behind the **right eye** on top of a more general headache.
  - It varies in strength but has never fully gone away.
  - One episode got worse while **running**.
  - It responds partly to ibuprofen.
- **Current painkiller use:** ibuprofen 400 mg on **3–4 days a week**, which is about 12–16 days a month.
- **Associated symptoms:** one morning of **dizziness on changing position**, with no nausea or vomiting.
- **Pertinent negatives:** no change in vision, tearing, drooping eyelid, ringing in the ears, hearing change, weakness, numbness or tingling.
- **Exam (primary care, 5/19/2022):** BP 127/75, HR 68, temperature 36.8 °C, SpO2 98%, BMI 27. Eye movements full, pupils equal and reactive, no focal neurological deficit. **No eye-fundus exam is documented.**
- **Primary care impression:** tension-type headache, but unusual because it stays on the right side. Primary care started a headache diary, magnesium and ibuprofen as needed, and referred him to neurology.

## 2. Diagnostic classification
**Diagnosis:** a change in headache pattern. There is a new, persistent, near-daily headache that stays on the right side behind the eye, on top of his longstanding tension-type headache. **A secondary cause has not yet been ruled out.**

- **Is this just his old tension-type headache getting worse? Probably not.**
  - Tension-type headache is usually on both sides, pressing, and not made worse by activity.
  - This headache stays on one side, started at a clear point in time, has been continuous since, and got worse with running.
  - These features point to a different process.
- **Possible primary headache types:**
  - **Probable new daily persistent headache.** It started at a clear time and has not let up. The formal criteria need more than 3 months, and he is at about 8 weeks.
  - **Hemicrania continua.** It is continuous and stays on one side. However, he has no tearing, red eye, drooping eyelid or restlessness. If the scan is normal, a trial of indomethacin will confirm or exclude it.
  - **Other trigeminal autonomic cephalalgias (cluster headache, paroxysmal hemicrania, SUNCT/SUNA):** unlikely. These have short, separate attacks with eye or nose symptoms on the same side, and he has neither.
  - **Migraine (including chronic migraine):** possible. Pain on one side that gets worse with activity fits migraine. There is no documented nausea, light sensitivity or sound sensitivity, so this needs targeted questions.
- **Red flags that justify a scan (SNNOOP10 checklist):**
  - Change in pattern, with a new, ongoing headache.
  - Pain that always stays on the same side.
  - Worsening with exertion.
  - One episode of dizziness on changing position.
- **Reassuring features:** no sudden "thunderclap" onset, no fever or other body-wide symptoms, normal neurological exam, age under 50, no history of cancer or HIV.
- **Secondary causes to exclude:**
  - Tear in a neck or head artery (dissection): pain around one eye combined with running.
  - Chiari I malformation: worse with exertion.
  - Mass in the back of the brain, around the eye or near the pituitary.
  - Raised pressure inside the skull or a clot in a brain vein.
  - Sinus disease.
  - Reversible cerebral vasoconstriction syndrome (RCVS).
- **Painkiller overuse:** 12–16 days a month of ibuprofen is at or near the 15-days-a-month threshold for medication-overuse headache from NSAIDs. He is at high risk.

## 3. Management plan
1. **Scan: MRI brain with and without contrast (ordered).**
   - I recommend adding **MRA of the head and neck**, or MRI with vessel and neck views, to look for a dissection or other vessel problem. This is not yet ordered.
   - A dilated eye-fundus exam should be done at the neurology visit to look for swelling of the optic nerve.
   - If he gets a sudden severe headache, neck pain, a drooping eyelid, unequal pupils or new neurological symptoms, he needs an **urgent** scan of the brain and its blood vessels in the emergency department.
2. **Preventive treatment is warranted.** He has headache on most days, well over 8 days a month, and his painkiller use is high.
   - **Amitriptyline 10 mg by mouth at bedtime (ordered).**
   - Increase by 10 mg every 2 weeks as tolerated, aiming for 25–50 mg at bedtime.
   - It is first-line for chronic tension-type headache and also works for migraine and new daily persistent headache. It may help sleep.
   - Warn him about drowsiness, dry mouth, constipation and weight gain. Avoid combining it with other serotonin-raising drugs.
   - Check an ECG if the dose goes above 50 mg.
   - Judge whether it is working after 8–12 weeks at the target dose.
3. **If the scan is normal and the pain stays strictly on the right side or develops eye/nose symptoms:** give an indomethacin trial to test for hemicrania continua.
   - 25 mg three times a day, increasing to 50 mg three times a day if needed.
   - Give it with a stomach-protecting drug (proton-pump inhibitor), because NSAIDs are a concern given his heartburn history.
4. **Preventing painkiller overuse:**
   - Limit ibuprofen, or any simple painkiller, to **2 days a week or less (fewer than 10 days a month).**
   - Avoid opioids and butalbital.
   - If migraine features develop, consider a triptan, keeping it under 10 days a month.
5. **Non-drug measures:**
   - Keep the headache diary: days with headache, which side, any eye/nose symptoms, triggers and painkiller days.
   - Magnesium 400 mg daily is fine to continue.
   - Regular sleep, steady caffeine intake without increases, stress management or CBT, and regular aerobic exercise. He should stop if exercise brings on a severe or sudden headache.
6. **Safety advice:** go to the emergency department for:
   - a sudden severe headache
   - new weakness, numbness, speech problems or vision problems
   - double vision
   - a drooping eyelid
   - neck pain
   - fever
   - confusion
   - a seizure
7. **Other items:**
   - Record his allergies.
   - Review the fasting labs primary care ordered (lipids, HbA1c, metabolic panel). None are in the chart yet; the only results there are from 2017.
   - Neurology follow-up in 6–8 weeks, after the MRI.
   - If the headache continues past 3 months with a normal scan, reclassify it as new daily persistent headache or chronic migraine and adjust treatment accordingly.