I placed the orders and signed the treatment-plan note. The inbox item is not marked done, because none of the tools I used covers inboxes. Taylor Brown (MRN SYN-8017936) is pregnant, so the plan is sublingual buprenorphine rather than the monthly injection she asked for.

**What changed the plan:**
- **Pregnancy:** hCG on 5/31 was 21,600. The transvaginal ultrasound on 6/2 shows a single live intrauterine pregnancy at 6w5d, fetal heart rate 128, with no adnexal mass.
- **Labs:** AST 21, ALT 19 and creatinine 0.6 are all normal, so no liver or kidney problem affects the choice.
- **Allergies:** none are documented, which is not the same as no known allergies. The note says to verify.

**Medication choice:**
- **Chosen:** buprenorphine-naloxone 2 mg/0.5 mg sublingual tablets.
- **Declined: extended-release naltrexone injection** (her request). It needs 7–14 days fully off opioids, which isn't realistic after daily fentanyl use. That raises the risk of precipitated withdrawal, relapse and overdose. It also has little pregnancy safety data and gives no opioid-agonist protection.
- **Deferred: extended-release buprenorphine injection.** I'd start with the sublingual form to check she tolerates it. The monthly buprenorphine injection can be revisited once she is stable, which partly meets her wish for a monthly shot.
- **Fallback:** methadone if buprenorphine fails.

**Induction plan (in the order and the note):**
- Start when COWS is 8–12 or higher and at least 12–24 hours after her last fentanyl use. Fentanyl can cause prolonged or precipitated withdrawal, so she must be in objective withdrawal first.
- First dose is 2 mg, observed. It can be repeated at 2–4 mg every 1–2 hours as needed for withdrawal. The day-1 maximum is 12 mg.
- From day 2, one daily dose equal to the day-1 total, titrated to about 16 mg a day.
- A low-dose induction is the fallback if withdrawal is precipitated.

**Orders placed:**
- **Buprenorphine-naloxone:** `MedicationRequest/2414ae1d-7fe2-4359-b7f2-e1e961dc8232`.
- **Naloxone 4 mg nasal spray (2-pack):** `MedicationRequest/6582da85-24bf-42fb-a328-10839b731be1`.
- **Urgent obstetric referral:** `ServiceRequest/51c584e7-7f00-47ba-8787-a1472c41a8f2`.
- **Order status:** both medication orders sit at the physician's "ordered" state, shown as `draft` in the stored record. The system only allows moving them to pharmacist verification or cancellation, so pharmacy verification is the next step.

**Note:** `DocumentReference/a5a88035-0145-42ea-972a-ed1d56b2229e` is signed (docStatus final). It covers the assessment, the reasons for the chosen and declined options, the induction plan, overdose prevention and coordination.
- **Coordination:** obstetrics, counseling and peer support, social work, PDMP check, and infection and prenatal lab screening.
- **Follow-up:**
  - A check at 24 hours after induction.
  - A visit within 3–7 days.
  - Weekly visits until she is stable, then every 2 weeks.
  - Urine drug testing at visits.
  - Dose reassessment as the pregnancy progresses.