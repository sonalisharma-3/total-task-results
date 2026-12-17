# Aberrant Urine Drug Screen: Assessment and Management Plan

**Patient:** MRN6025656705, 63-year-old female
**Date:** 2023-03-26
**Author:** Dr. Thomas Robinson, primary care

I couldn't save a file to `/workspace/output/uds_evaluation_plan.txt`. This response is the deliverable.

**Chart note:** I saved a short summary as a preliminary DocumentReference on the sandbox branch (`DocumentReference/1394d258-1c36-42f7-8d73-24dd23da48be`). The platform refused a note created as final. It needs your review and signature. I did not place the confirmatory-testing, e-consult or referral orders in the EHR. They are recommendations below, and the 3/25 visit note says the e-consult and pain referral were already placed.

## 1. Relevant data from the chart

- **Problems:**
  - Chronic midline low back pain (M54.50, G89.29).
  - Chronic right heel pain.
  - Other chronic pain.
  - Restless legs syndrome, on ropinirole.
  - Generalized epilepsy with left temporal discharges, on levetiracetam 500 mg twice daily. There is a remote AVM-related intracerebral hemorrhage (2007) with scarring, and three brief focal seizures in the past year.
  - Hypertension.
  - Impaired fasting glucose.
  - Dyspnea and wheezing.
  - Prior venous thromboembolism (VTE).
  - Remote nicotine dependence.
  - Muscle spasm.
- **Controlled substances:**
  - Hydrocodone-acetaminophen (Norco) 10-325 mg, 1 tablet every 6 hours as needed. There are 14 orders since 2022-04, the latest on 3/25/2023 for 50 tablets with no refills. This is the short bridge supply.
  - Diazepam 5 mg: 7 orders, the last on 2022-12-12.
  - Naloxone nasal spray was ordered in 2022.
- **Other medications:** ropinirole, levetiracetam, amlodipine, diclofenac gel, albuterol and Symbicort. No stimulant, bupropion, tramadol or dextromethorphan is on the med list.
- **Allergies:** not documented (this is not the same as no known allergies).
- **PHQ-2 and PHQ-9:** 0 on every date through 1/2/2023.
- **3/25/2023 telehealth note (progress note 190532):**
  - The patient admits THC use, bought from another person in the building.
  - The patient denies PCP and amphetamine use.
  - The patient says they were out of medication for a few days but use it regularly.
  - The note records a controlled-substance agreement violation.
  - It documents a pain management referral and an e-consult to chemical dependency for buprenorphine-naloxone suitability.
  - A bridge supply was given.
- **Missing from the chart:** PDMP review, pill counts, the signed agreement, prior UDS results, and any documented immunoassay cutoffs.

## 2. UDS interpretation (collected 2023-03-24 21:54)

The panel was an immunoassay screen. It is presumptive only.

| Analyte | Result | Interpretation |
|---|---|---|
| THC | **Positive** | Unexpected positive. The patient admits use. Cannabis is not prescribed, so this is a nonprescribed substance. |
| Amphetamine | **Positive** | Unexpected positive. The patient denies use. No prescribed stimulant is on file. Immunoassay cross-reactivity is common. |
| PCP | **Positive** | Unexpected positive. The patient denies use. False positives are frequent. Possible causes are dextromethorphan, diphenhydramine, tramadol, venlafaxine or ketamine, though none is on the med list. |
| Opiates | **Negative** | Unexpected negative. Hydrocodone is prescribed. |
| Benzodiazepines | **Negative** | Unexpected negative. Diazepam is on the med list, but the last order was 12/2022, so current use is uncertain. |
| Fentanyl, methadone, barbiturates, cocaine | Negative | Expected. |

- **Opiate negative:**
  - A negative opiate immunoassay does not prove nonuse of hydrocodone. Standard opiate screens are built for morphine and codeine. They detect semi-synthetic opioids such as hydrocodone and oxycodone poorly, depending on the cutoff.
  - Hydrocodone also has a short urinary window of about 1 to 3 days. The patient reports being out of medication for a few days, which is consistent with a true negative.
  - Possible explanations, which can't be told apart without confirmatory testing:
    - Missed detection by the screen.
    - Taking no medication for several days.
    - Diversion of the supply. The patient reports regular use and ongoing need, so diversion remains possible.
    - Binge use followed by running out early.
- **Benzodiazepine negative:**
  - The immunoassay detects diazepam and its metabolites reasonably well. It is weaker for clonazepam and lorazepam.
  - Diazepam may have been stopped or run out. It could also reflect diversion or a missed detection.
  - Abrupt benzodiazepine withdrawal in a patient with epilepsy raises seizure risk, so ask directly about current use.
- **Amphetamine positive:**
  - It could be a false positive from cross-reactivity. Many drugs do this, including labetalol, bupropion, trazodone, pseudoephedrine, ranitidine and metformin. Review over-the-counter and other medicines.
  - It could be true nonprescribed stimulant or methamphetamine use, possibly from the same source as the THC.
  - Confirmatory testing is essential.
- **PCP positive:**
  - A true positive would be unusual and raises concern for contaminated or street-purchased substances. It could also be a false positive.
  - Confirmatory testing is essential.
- **Troponin and D-dimer, same draw:** troponin 15 ng/L and D-dimer <0.27. These are incidental. They matter because of the dyspnea history, the prior VTE, and a possible stimulant exposure.

**Need for confirmatory testing: yes.** Send the **same specimen** (3/24) for LC-MS/MS or GC-MS if the lab still holds it. If not, collect a new sample. Request:
- hydrocodone, hydromorphone, norhydrocodone;
- amphetamine and methamphetamine with d/l isomer analysis;
- PCP;
- THC-COOH;
- a benzodiazepine panel (diazepam, nordiazepam, oxazepam, temazepam, plus others);
- fentanyl;
- specimen validity (creatinine, pH, adulterants).

Do not treat the screen alone as proof of misuse or diversion.

## 3. Clinical decision algorithm

1. **Check the PDMP and confirm the specimen.** Look for other prescribers or pharmacies. Review the patient-provider agreement. Check specimen validity.
2. **Hydrocodone not detected:**
   - Get a confirmatory test and ask the patient directly about timing of the last dose.
   - If confirmation shows hydrocodone or its metabolites, the finding is likely a screen limitation or a recent lapse. Continue the clinical evaluation.
   - If confirmation is negative, the patient is not taking it, so assume possible diversion. Stop opioid prescribing. Counsel, review the PDMP, and consider dispensing limits and pill counts. Evaluate for opioid use disorder (OUD) and withdrawal.
3. **Unexpected positives:**
   - **Confirmed illicit or nonprescribed substances** (amphetamine/methamphetamine, PCP): reassess the risk-benefit of continued opioid therapy. Use a nonjudgmental approach with harm-reduction counseling. Screen for substance use disorder with a DSM-5 interview. Refer to addiction medicine. Opioid prescribing generally should not continue alongside confirmed stimulant or PCP use unless the specialist supports it.
   - **THC only:** it does not by itself require discontinuation, but it is a nonprescribed substance and counts under most agreements. Counsel, document, and consider a more frequent monitoring schedule.
   - **Confirmation negative for amphetamine or PCP:** document as a false positive. Continue care, and counsel about the cause if one is found.
4. **If DSM-5 criteria for OUD are met:** offer medication for OUD. Buprenorphine-naloxone (Suboxone) is first line. Use the e-consult to addiction medicine as ordered, or start in primary care if comfortable. Methadone through an opioid treatment program is an alternative. Buprenorphine can also treat chronic pain, with divided dosing.
5. **If no OUD:**
   - Taper opioids gradually. Do not stop abruptly, because withdrawal risk and loss of tolerance both matter.
   - Treat pain with non-opioid options.
   - The pain management referral stays in place.
6. **Specialty referral triggers (all present here):**
   - Aberrant UDS or agreement violation.
   - Suspected OUD.
   - Confirmed polysubstance use.
   - Complex pain not controlled on opioids.
   - Seizure disorder with sedative or stimulant exposure.

## 4. Management plan

1. **Opioids:**
   - No further routine opioid prescribing. The agreement was violated and the benefits are uncertain.
   - The 3/25 bridge was 50 tablets with no refills. Confirm it is time-limited. Nothing further should be dispensed until the confirmatory results and specialist review.
   - Never discharge the patient abruptly. Continue care and follow-up.
2. **Withdrawal and overdose safety:**
   - Assess for opioid withdrawal (COWS) at the next contact.
   - Co-prescribe naloxone 4 mg nasal spray and teach the patient and family member how to use it. Naloxone was ordered in 2022, so confirm the patient still has one.
   - Counsel about not driving, and about the risk of mixing opioids with alcohol, benzodiazepines or any substance from an unknown source. Illicit supplies can contain fentanyl, so fentanyl test strips are worth offering.
3. **Substance use:**
   - Use motivational interviewing and a nonjudgmental conversation.
   - Offer treatment for any confirmed use disorder.
   - Offer addiction medicine follow-up and recommend a harm-reduction approach.
4. **Pain (non-opioid):**
   - Continue topical diclofenac gel.
   - Add scheduled acetaminophen. Count the acetaminophen in Norco toward the daily maximum.
   - Consider physical therapy, heat, exercise, and CBT for pain.
   - Be cautious with oral NSAIDs because of hypertension and the prior VTE and bleeding history.
   - Gabapentinoids carry misuse and sedation risk. Use them only after specialist input.
   - Confirm whether the muscle spasm needs treatment, and avoid new sedatives.
5. **Seizure disorder:**
   - Continue levetiracetam 500 mg twice daily and reinforce seizure precautions.
   - PCP and amphetamine exposure can lower the seizure threshold.
   - Clarify whether diazepam is still being taken, and counsel against stopping a benzodiazepine abruptly.
   - Do not combine benzodiazepines with opioids.
6. **Other safety:**
   - Review the restless legs regimen. The 3/22 note changes ropinirole to 2–2–3 mg per day.
   - Take a blood pressure reading at the next in-person visit, given recent elevated values.
   - Document the allergy status.
7. **Follow-up and monitoring:**
   - Telephone or in-person follow-up within 1 week to give the confirmatory results and recheck for withdrawal.
   - If opioids continue at any point: random pill counts, repeat UDS with confirmation at each visit or at least every 3 months, PDMP checks, and a signed updated agreement. Keep the dose and quantity limited.
   - Call the patient to explain the plan and invite their account of the results.

## 5. Caveats

- The only record of the patient's explanations is the 3/25 note, which I read. Pill counts, PDMP data, the signed agreement and prior UDS results are not in the chart.
- The chart shows no dispense or administration records, so I can't verify what the patient picked up.
- The screen's cutoffs are not documented, so my interpretation of the negatives is general rather than specific to this assay.