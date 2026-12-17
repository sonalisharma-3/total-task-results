The assessment note is signed and final in the EHR, and three urgent orders are active: confirmatory urine testing, an addiction medicine e-consult, and a pain management referral. I could not write `/workspace/output/uds_evaluation_plan.txt` myself (no filesystem tools); the full content is below.

I did not change any medication orders. The 03/25 bridge prescription (#50) is left in place, and naloxone was not renewed.

# Aberrant Urine Drug Screen: Evaluation and Management Plan

**Patient:** MRN6025656705, 63-year-old woman (DOB 1960-02-06)
**Date:** 2023-03-26 | **Author:** dr-thomas-robinson (PCP)
**Basis:** chart review after the automated alert and the 03/25/2023 telehealth visit; the patient was not re-interviewed today.

## 1. Clinical data

**Pain history:** long-term opioid therapy for chronic midline low back pain without sciatica (M54.50, G89.29) and chronic right heel pain (M79.671).

**Relevant history:**
- Focal epilepsy after a 2007 AVM-related left intracerebral hemorrhage, on levetiracetam 500 mg BID; three brief focal seizures in the past year and a 911 call for a seizure around 01/2023.
- Benzodiazepine dependence, documented 01/05/2023.
- Restless legs syndrome (ropinirole), hypertension, asthma-type respiratory symptoms, prior VTE.
- Former smoker, occasional alcohol, father with alcohol use disorder.
- Two falls in the past year, uses a cane, needs a caregiver.
- PHQ-2 score 0 (01/2023).
- Allergies are not documented in the chart, which is not the same as no known allergies.

**Controlled substances:**

| Drug | Regimen | Last prescribed |
|---|---|---|
| Hydrocodone-acetaminophen 10-325 mg | 1 tab q6h PRN, #150, 0 refills, about monthly since 04/2022 (max 40 MME/day) | #150 on 03/09/2023; bridge #50 on 03/25/2023 |
| Diazepam 5 mg | Daily PRN, #30 | 12/12/2022 |
| Naloxone 4 mg nasal spray | For overdose | 06/2022 |

- Documented hydrocodone fills: 12/11/2022, 01/13/2023, 02/12/2023.
- Last documented PDMP (CURES) review was 10/28/2022; none since.
- There are no earlier urine drug screens in the chart for comparison.

**Patient's account (03/25 visit):** she admits THC use, bought from another person in her building. She denies PCP and amphetamine use. She says she ran out of hydrocodone "a few days" before the test but uses it regularly and still needs it.

**Urine drug screen, collected 03/24/2023 21:54 (immunoassay, presumptive):**

| Analyte | Result | Expected? |
|---|---|---|
| Opiates | Negative | Unexpected: hydrocodone prescribed |
| Benzodiazepines | Negative | Diazepam PRN on list; low concern |
| THC | Positive | Unexpected: not prescribed |
| Amphetamine | Positive | Unexpected: not prescribed |
| PCP | Positive | Unexpected: not prescribed |
| Fentanyl | Negative | Expected |
| Methadone | Negative | Expected |
| Cocaine metabolite | Negative | Expected |
| Barbiturates | Negative | Expected |

- No specimen validity results (urine creatinine, specific gravity, pH) and no confirmatory testing are on file.
- Oxycodone and buprenorphine were not reported.
- Other labs: creatinine 0.67 mg/dL, AST 16 and ALT 13 U/L (02/20/2023).

## 2. Interpretation

**Unexpected negative: opiates (hydrocodone prescribed) — clinically significant.**
- Hydrocodone cross-reacts only partially with morphine-targeted opiate immunoassays, so a false negative is possible. One negative screen does not prove non-use.
- The detection window is about 2–3 days, so the result also fits her report of being out for a few days.
- The supply does not add up. #150 was prescribed 03/09 and lasts about 37 days at 4 tablets/day. If it was filled around 03/09 (inferred from the prescription date; no dispense record in the chart), being out by about 03/21 implies roughly 12 tablets/day. That is about 120 MME/day and about 4 g/day of acetaminophen. The alternative is tablets not accounted for.
- Differential: overuse with early run-out, diversion, binge or intermittent use, assay insensitivity, or a dilute or substituted specimen. These cannot be separated without definitive testing, PDMP review and a pill count.

**Benzodiazepines negative — low significance.** Diazepam is PRN, was last prescribed 12/2022 (#30), and she reports only occasional use. This supports not renewing it.

**Unexpected positives:**
- **THC:** a true positive, admitted. It is non-prescribed, from an unregulated source, and violates the controlled-substance agreement.
- **Amphetamine:** presumptive only. Cross-reactivity is common (pseudoephedrine and other decongestants, bupropion, labetalol, trazodone, ranitidine). None of these is on her medication list, so over-the-counter cold products need to be asked about. If confirmed, it means stimulant use, with seizure, blood pressure and cardiovascular risk.
- **PCP:** presumptive only. Cross-reactants include dextromethorphan, diphenhydramine, doxylamine, tramadol, venlafaxine and lamotrigine. If confirmed and she truly denies use, PCP-adulterated cannabis from her informal source is plausible, and dangerous with epilepsy.

**Fentanyl negative:** reassuring; no sign of illicit fentanyl exposure on this screen.

**Confirmatory testing is needed.** All results are presumptive and are driving a major treatment decision. Definitive LC-MS/MS should cover:
- hydrocodone, hydromorphone and norhydrocodone;
- amphetamine and methamphetamine (with d/l isomers if positive);
- phencyclidine;
- specimen validity.

THC is admitted, so confirming it is optional.

## 3. Assessment

- Aberrant urine drug screen on long-term opioid therapy, with violation of the controlled-substance agreement.
- Opioid dependence on long-term therapy. Opioid use disorder or another substance use disorder is possible: taking more than prescribed and early run-out are suggestive. DSM-5 criteria have not been formally assessed, so the diagnosis is not established.
- High-risk context: epilepsy, benzodiazepine dependence history, falls, asthma, need for a caregiver.
- The risk-benefit balance of continued full-agonist opioid prescribing from primary care is now unfavourable.

## 4. Decision algorithm

| Finding | Meaning | Action |
|---|---|---|
| A. Hydrocodone or metabolites confirmed present; illicit positives not confirmed | Assay limitation or cross-reactivity | Do not label as misuse. Still address THC and early run-out. Tighter monitoring (shorter fills, pill counts, PDMP each fill, random screens), pain management co-management, reconsider the prescribing decision. |
| B. Hydrocodone absent, credible run-out from overuse | Loss of control over use | Assess DSM-5 opioid use disorder. No early refills. Offer buprenorphine-naloxone if criteria are met; otherwise a structured supervised taper with non-opioid care. |
| C. Hydrocodone absent, no credible account of the tablets | Suspected diversion | Stop opioid prescribing. No taper needed if she is not taking it. Continue all other care. |
| D. Amphetamine and/or PCP confirmed | Polysubstance use | Addiction medicine evaluation. No full-agonist opioids or benzodiazepines from this clinic. Harm-reduction counselling. Inform neurology. |
| E. Opioid use disorder diagnosed at any point | Treat, do not discharge | Buprenorphine-naloxone preferred, naloxone, behavioural health support. |
| F. Any pathway | — | Do not dismiss the patient from care. Continue pain care with non-opioid and non-drug treatment. |

## 5. Management plan

1. **Confirmatory testing (ordered, urgent):** urine drug confirmation panel by LC-MS/MS with specimen validity. Run on the retained 03/24 specimen if the lab still has it; otherwise collect a new one, ideally before the bridge supply is taken regularly.
2. **PDMP (CURES) review** now and before any further controlled prescription. Verify the actual March fill date and any other prescribers.
3. **Pill count** of the bridge supply at follow-up. Ask specifically about over-the-counter cough/cold, decongestant and sleep-aid use in the week before the test.
4. **Absent prescribed opioid:** routine hydrocodone-acetaminophen prescribing from this clinic stops.
   - The 03/25 bridge (#50, 0 refills) stands as a one-time supply, with no early refill and no replacement of lost medication.
   - Reassess at 1–2 weeks. If she is not actually taking opioids, no further supply is needed.
   - If she is dependent, do not stop abruptly; move to buprenorphine-naloxone or a structured taper.
5. **Acetaminophen:** counsel a maximum of 3 g/day from all sources. Check a hepatic panel if she reports more than 4 g/day.
6. **Diazepam:** do not renew. Counsel against combining opioids with benzodiazepines, alcohol or other sedatives.
7. **Naloxone:** confirm she and her caregiver have unexpired nasal spray and know how to use it; renew if not.
8. **Medication treatment for opioid use disorder (addiction medicine e-consult ordered, urgent):** formal assessment and suitability for buprenorphine-naloxone.
   - If moderate-to-severe opioid use disorder is diagnosed, start buprenorphine-naloxone, in primary care or by addiction medicine.
   - Induct once she is in mild-to-moderate withdrawal (COWS about 8–12 or higher, typically 12 or more hours after the last hydrocodone dose).
9. **Pain management (referral ordered, urgent):** non-opioid and interventional options for back and heel pain, and an opinion on any future opioid role.
   - Meanwhile continue topical diclofenac; consider physical therapy, heel-directed measures (podiatry, orthotics) and an SNRI such as duloxetine.
   - Avoid tramadol and bupropion because they lower the seizure threshold.
   - Use gabapentinoids only with caution, given misuse potential and fall risk.
10. **Unexpected positives:** counsel that unregulated THC may be adulterated, and that THC, stimulants and PCP can lower the seizure threshold. Advise stopping and offer behavioural health support. Screen for other substance and alcohol use (e.g. AUDIT-C) and repeat the depression screen.
11. **Neurology:** notify of the findings because of seizure risk.
12. **Safety net:** review opioid withdrawal symptoms; urgent care for severe withdrawal, seizure, chest pain, confusion or overdose.
13. **Follow-up:** visit in 1–2 weeks (in person preferred) to review confirmation results, PDMP, pill count and consult advice. Then at least monthly while any controlled substance is prescribed. Renew the controlled-substance agreement only if opioid therapy is ever resumed.
14. **When specialty referral is warranted:** addiction medicine and/or pain management (both already requested) for any of:
    - confirmed illicit stimulant or PCP use;
    - suspected or diagnosed opioid use disorder;
    - concurrent sedative dependence;
    - a complex or failed taper;
    - unstable psychiatric illness;
    - pain uncontrolled on non-opioid care.

## 6. Limitations

- Dispense records and the PDMP were not available in the chart; the March fill date is inferred from the prescription date.
- There is no specimen validity data and no prior urine drug screen for comparison.
- The history comes from the 03/25/2023 visit note.

## 7. EHR actions completed

- **Note:** "Aberrant Urine Drug Screen Evaluation and Management Plan", progress note, signed and final (`DocumentReference/06439fbd-7aa9-4be1-9ef6-b17fc0d31173`).
- **Lab order:** urine drug confirmation panel, definitive LC-MS/MS, with specimen validity, urgent (`ServiceRequest/a62a7cb9-70b9-4bc0-bf92-9a0417ea8bd5`).
- **E-consult:** Addiction Medicine / Chemical Dependency, urgent (`ServiceRequest/e09f8a19-142c-47b0-b167-c9109193b151`).
- **Referral:** Pain Management clinic, urgent (`ServiceRequest/c5b53de7-e01d-4424-8666-b0b247ed686e`).

The 03/25 note mentions an e-consult and a pain referral, but no order records existed in the chart, so these were placed new. All three are free-text orders, since the order catalogue has no matching entries.