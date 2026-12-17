I've finished this patient's thyroid plan. I restarted levothyroxine, ordered repeat thyroid labs in 6 weeks, and signed a consult note in the EHR. The levothyroxine order is signed but still waiting for pharmacist approval, so it isn't active yet. The EHR inbox shows 0 items, so there was no referral to mark done. The audit log shows each write once, on your branch.

**What the chart shows**
- She has Hashimoto's with an underactive thyroid. She was stable on levothyroxine 88 mcg daily, with a normal TSH of 1.9 in April 2022 at 61 kg.
- In 2022 a naturopath switched her to Armour Thyroid 120 mg (2 grains) daily.
- On 2024-05-28 cardiology found:
  - a TSH of 0.02 (too low)
  - a free T3 of 6.4 (high)
  - a normal free T4 of 1.1
  - new atrial fibrillation at 118 bpm
  - normal heart function on echo
- Armour was stopped that day, and she was started on metoprolol and apixaban. On 5/31 her heart rate was 78 and her weight is now 60 kg.

**Assessment**
She was getting too much thyroid hormone from the Armour, mostly the T3 part, and that set off the atrial fibrillation. Her own thyroid still needs lifelong replacement.

**Medication choice**
- **Drug:** levothyroxine (T4) alone. I'd avoid Armour, other desiccated thyroid and any T3-containing product given what happened.
- **Dose:** 88 mcg by mouth once daily, on an empty stomach 30–60 minutes before breakfast. This is the dose that kept her TSH normal before, and her weight hasn't changed.
- **Why full dose now:** she has no coronary disease and normal heart function, so slow titration isn't needed. The excess T3 has had six days to clear.

**What's in the EHR**
1. **Levothyroxine 88 mcg PO daily:** 30 tablets with 2 refills (MedicationRequest/f222b6ed-…). The record's main status field still reads "draft" even though its order-tracking flag shows it signed and awaiting pharmacist verification.
2. **TSH (LOINC 3016-3):** routine, due about 2024-07-15, 6 weeks out (ServiceRequest/06d0449f-…). Active.
3. **Free T4 (LOINC 3024-7):** same date (ServiceRequest/5bf8b470-…). Active.
4. **Consult note** (DocumentReference/a1b8fa38-…), signed. It covers the interpretation, the drug and dose choice, and follow-up:
   - TSH goal of about 0.5–2.5, avoiding a suppressed TSH because of the atrial fibrillation
   - dose changes of 12.5–25 mcg, with a recheck 6–8 weeks after each change
   - TSH every 6–12 months once stable
   - an endocrine visit after the 6-week labs
   - symptoms that should prompt an earlier return

**Two other issues, documented in the note but not acted on**
- She still takes naproxen as needed while on apixaban, which raises bleeding risk. The note recommends acetaminophen instead and says this will go to cardiology and her primary care doctor; no message has been sent yet.
- Her allergies have never been recorded in the chart.