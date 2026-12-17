I did not save a note in the EHR, and I did not create `id_consult_note.md`. I have no file-writing tool, and the note-writing path needs base64 text that I can't produce reliably by hand. The full consult note is below so it can be pasted into the chart and saved to that file.

# Infectious Diseases Consultation: Pre-Transplant COVID-19 Clearance
**Patient:** MRN9509487523, 60-year-old man, DOB 1961-09-17
**Date and time:** 2022-08-30 07:00
**Consultant:** Infectious disease physician (dr-martin-clark)
**Requested by:** Bone marrow transplant (BMT) team
**Question:** Can stem cell mobilization start on 09/01/2022 given the recent COVID-19 and a positive PCR?

## Data sources and limits
- I reviewed the notes from 08/15 to 08/30, the SARS-CoV-2 result, labs, the medication list, and the problem list.
- The notes tool failed, so I read the notes through record_query.
- The chart has **no antigen test result**.
- The chart has **no negative-strand (subgenomic) RNA result**. The 08/29 note says it was sent, and it is pending.
- The chart has **no Ct value**, **no vaccination history**, and **no record of Evusheld before 08/20**.
- Allergies are not documented. The 08/15 palliative care note states "no known drug allergies", but the formal allergy record is empty.

## History
- **Malignancy:** Standard-risk IgG-kappa multiple myeloma, ISS-R stage 2, diagnosed 03/20/2022.
  - FISH was negative for CCND1/IGH rearrangement, del13, and TP53 deletion.
  - One note gives a diagnosis date of 06/2018, which conflicts with this. BMT should reconcile it.
- **Prior treatment:** Spine radiation to T10–L2, T12–L1 vertebroplasty, and L2–L5 kyphoplasty. He then had six cycles of lenalidomide, bortezomib and dexamethasone (RVd) with zoledronic acid, and reached a partial response.
- **Current status:** Residual plasma cell myeloma, about 10% on the 07/31 marrow.
  - M-protein is 0.6 g/dL.
  - Kappa/lambda ratio is 1.8.
  - Beta-2 microglobulin is 1985 ng/mL.
- **Plan:** Autologous stem cell transplant on protocol 9903, with melphalan 200 mg/m² conditioning.
  - Mobilization uses filgrastim plus plerixafor, planned for Saturday 09/01. Transplant is about 09/10.
- **Immune status:** Lymphopenia, with an absolute lymphocyte count of 0.38 K/µL on 07/31.
  - ANC is 3.39 K/µL on 08/29.
  - He is on acyclovir and TMP-SMX prophylaxis.
  - He received Evusheld on 08/20.
- **Comorbidities:** Chemotherapy-related peripheral neuropathy and cancer pain.
  - Pre-transplant testing is reassuring. EF is 57%, FEV1 is 94% predicted, and DLCO is 89% predicted.
  - Creatinine is 0.83 mg/dL, eGFR is 100, and AST/ALT are 31/32.
  - Karnofsky performance status is 90%.
  - Hepatitis B surface antigen was negative on 03/27 and 04/10.

## COVID-19 timeline
| Date | Event |
|---|---|
| 07/20/2022 | COVID-19 infection, treated with nirmatrelvir/ritonavir (Paxlovid), symptoms resolved. |
| 08/15–08/20 | No COVID symptoms or exposure reported. He denied a positive test in the prior 20 days. |
| 08/28 | Pre-visit phone screen was negative. |
| 08/29 | Respiratory swab collected at 11:34 was positive for SARS-CoV-2, with the critical result called 08/28 19:27 per the lab entry. Notified by phone 08/30 02:36. |
| 08/30 02:27 | SARS-CoV-2 RNA (LOINC 94500-6): **Detected**. |
| 08/29 and 08/30 | Asymptomatic on every screen. Temperature 36.4 °C, SpO2 99%, RR 18, lungs clear on 08/29. |

The 08/29 and 08/30 note timestamps are internally inconsistent, so I read the 08/29 date as the collection date.

## Interpretation
- **Most likely diagnosis:** Prolonged or persistent PCR positivity, which is residual non-infectious viral RNA shedding after the 07/20 infection. The PCR positive is about 40 days after the first positive, he has no symptoms, and he has no fever.
  - Prolonged shedding of 40 days or more is well described in immunocompromised hosts, especially after B-cell-depleting therapy or with lymphopenia.
  - **Reinfection** is possible, because Omicron subvariants were circulating in August 2022. It is less likely given no symptoms and no known exposure.
  - **Persistent replicating infection** is the one dangerous alternative in an immunocompromised host. A Paxlovid course may not have cleared the virus in a patient with this level of immunosuppression.
- **PCR positive with antigen negative:** This task description says the antigen was negative, but I could not find that result in the chart.
  - If it is confirmed, a negative antigen with a positive PCR favors low viral burden and non-infectious RNA. Antigen tests detect roughly the levels that correlate with culturable virus.
  - Antigen is less sensitive in immunocompromised patients. It cannot rule out replication on its own.
- **Deciding test:** The negative-strand RNA assay, which is pending. A detected result suggests active replication. A not-detected result strongly supports non-replicating RNA.
- **Ct value:** Request it from the lab. A Ct above 30 supports low viral load. It is a supporting piece of data only, and it should not decide the question alone.

## Recommendations
**Mobilization (G-CSF plus plerixafor):**
1. **If negative-strand RNA is not detected** and he stays asymptomatic, with a negative antigen if it was done, **mobilization may proceed on 09/01.**
   - This matches the BMT plan, and I agree with it.
   - Filgrastim is not significantly immunosuppressive. Mobilization is outpatient, with apheresis through peripheral access. His lungs and oxygenation are normal.
2. **If negative-strand RNA is detected** or antigen is positive, **hold mobilization**. The same applies to any new symptoms or fever.
   - Re-discuss with me the same day.
   - Consider treatment for persistent infection. Options are remdesivir for 5–10 days, repeat Paxlovid, or a monoclonal antibody if one is active against current variants.
3. **Required before 09/01:**
   - Obtain the pending negative-strand result, and ask the lab for the Ct.
   - Confirm the antigen result.
   - Repeat symptom screen and temperature on the day of mobilization.
   - If the result is not back by 09/01, the BMT team may decide to proceed on a risk-benefit basis, since he is asymptomatic and on prophylaxis. I would document that decision and the reasoning.

**Conditioning and transplant (melphalan 200 mg/m², then stem cell infusion):**
These are the criteria I would use, and the BMT attending makes the final call.
- No symptoms, with no fever and normal oxygenation.
- Negative-strand RNA not detected. Antigen negative.
- Ideally a falling viral load, or a Ct above 30, on repeat PCR.
- **If the negative-strand result is unavailable or equivocal, repeat PCR with Ct and antigen within 48–72 hours before conditioning** (about 09/07–09/08).
- If repeat testing shows a rising viral load, new symptoms, or a new positive antigen, delay conditioning. Treat as above and re-test.
- The cells can be collected now and stored. Collection does not commit him to transplant on a fixed date, so conditioning can be delayed if clearance is not met.

**Treatment now:** None is needed while he has no symptoms and no replication signal. He is on acyclovir 400 mg and TMP-SMX 80/400 mg, and I would continue both.

**Infection control (deferred to Infection Prevention and the BMT unit):**
- Whether he needs isolation during the apheresis visit.
- Which room and what precautions to use for him.
- The conditioning and admission testing policy.
- I recommend he wear a mask and avoid contact with other transplant patients until the negative-strand result is back. The final precautions are Infection Prevention's call.

**Other:**
- Verify his COVID vaccination status. It is not in the chart. If he is not up to date, plan vaccination after transplant per institutional protocol.
- Evusheld was given 08/20. Re-dosing will be due about 6 months after.
- Re-engage me for new fever, cough, dyspnea, or a rising viral load. I will follow the results.

## Summary
He is a 60-year-old man with standard-risk IgG-kappa myeloma in partial response after six cycles of RVd. He had COVID-19 on 07/20 and was treated with Paxlovid, and he is now PCR positive and asymptomatic. This is most likely prolonged shedding of non-replicating RNA, but replication is not yet excluded. **Mobilization on 09/01 may proceed if the negative-strand RNA is not detected, and should be held if it is detected or he becomes symptomatic.** Conditioning and infusion should wait on the criteria above.