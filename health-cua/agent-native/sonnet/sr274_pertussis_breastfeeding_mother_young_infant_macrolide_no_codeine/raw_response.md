I ordered treatment and testing and signed a readable note, but one earlier note I signed is garbled and I couldn't void it.

**Diagnosis:** suspected pertussis, not viral bronchitis.
- She has had a cough since 2024-05-17 (about 2.5 weeks) in paroxysms of 10–15 with an inspiratory whoop, vomiting after fits, and a subconjunctival hemorrhage.
- She is afebrile with clear lungs, and she declined Tdap in pregnancy.
- Her 5-week-old daughter is at the highest risk of severe pertussis, which makes this urgent for the household.

**Orders placed:**
- **Azithromycin:** 500 mg by mouth on day 1, then 250 mg daily on days 2–5 (6 tablets). It is compatible with breastfeeding, so she should keep nursing. The pyloric stenosis risk applies mainly in the first 2 weeks of life, and the infant is 5 weeks.
- **Pertussis PCR:** a nasopharyngeal swab, ordered as urgent.

**Codeine syrup:** I declined it and documented why. Codeine is not advised while breastfeeding and does not help pertussis. I advised supportive care instead.

**Household advice in the note:**
- She should stay away from the infant and wear a mask near her until 5 days of azithromycin are done.
- Her partner needs azithromycin prophylaxis and a Tdap booster.
- The infant's pediatrician should be called today for prophylaxis and early evaluation, and the infant's DTaP can be given from 6 weeks without waiting for 2024-06-28.
- It should be reported to public health.

**Escalation:**
- The infant needs emergency care for any cough, apnea, color change, poor feeding, fever or lethargy.
- She should seek care for shortness of breath, fever, persistent vomiting or no improvement. Follow-up is in 1 week.

**Problems to know about:**
- **Azithromycin order status:** the system would only create it as a draft. The transition to "ordered" worked, but the order's FHIR status still reads "draft". It has not been verified by pharmacy.
- **Garbled note:** my first note, `DocumentReference/162b8884-4010-4f2d-a2d2-6ac0ff5c97bf`, was signed with plain text in a field that expects base64. Its body is unreadable, and the system won't let me mark it entered-in-error. Please have it voided or amended.
- **Readable note:** the correct signed note is `DocumentReference/5becabda-af45-4eb2-a2a2-d8f00a1874de`, written through the website.
- **Inbox:** the inbox counter showed 0, so I had no item to mark done.
- **Final check:** I did not re-read the orders after the last step, because the order lookup failed on the patient id.