I've saved the ID consult note in the EHR as an unsigned draft (DocumentReference `4036a68b…`) and placed a STAT SARS-CoV-2 antigen order (ServiceRequest `4342d49a…`). My recommendation is that mobilization can start on 09/01 if the pending replication test (negative-strand RNA) is not detected, the antigen is negative, and he still has no symptoms.

Two things to know:
- **The antigen result isn't in the chart.** The task mentions a negative antigen, but the only antigen results on file are positive ones from July. That's why I ordered a new one. Until it comes back, the main evidence against active infection is the pending negative-strand result.
- **The note is unsigned.** Please review and sign it.

I couldn't create a local `id_consult_note.md` file. The full note is below.

---

# id_consult_note.md — Infectious Diseases Consultation: COVID-19 Clearance Before Autologous Stem Cell Transplant

**Patient:** MRN9509487523, 60-year-old man | **Date:** 2022-08-30 07:00 | **Consultant:** Martin Clark, MD, Infectious Diseases (dr-martin-clark)
**Requesting service:** BMT. **Question:** Is it safe to start stem cell mobilization on 09/01/2022, given his recent COVID-19 and a positive SARS-CoV-2 PCR on 08/29?

## Bottom line
- The positive PCR on 08/29 is most likely leftover viral genetic material (RNA) from his early-July infection, not active infection. It is day 58 from symptom onset. He has no symptoms, no fever and a normal exam.
- **G-CSF (filgrastim, with or without plerixafor) can start on 09/01 if all three are true:**
  1. The pending negative-strand RNA test (which is positive only when the virus is copying itself) is not detected.
  2. The rapid antigen is negative (ordered STAT today).
  3. He still has no fever or symptoms.
- If the negative-strand RNA is detected or the antigen is positive: hold mobilization, retest in about 7 days, call ID again and consider remdesivir.
- Melphalan conditioning and stem cell infusion: the clearance criteria in section B must be rechecked within 72 hours before admission.
- Isolation and precautions are for Infection Prevention & Control (IP&C) to decide.

## Underlying cancer and treatment phase
- **Diagnosis:** standard-risk IgG-kappa multiple myeloma, R-ISS stage 2, diagnosed 03/2022. Cytogenetics and FISH were normal.
- **Prior spine treatment:** radiation to T10–L2, vertebroplasty at T12–L1 and kyphoplasty at L2–L5.
- **Chemotherapy:** 6 cycles of RVd (lenalidomide, bortezomib, dexamethasone) plus zoledronic acid, with a partial response.
- **Response markers:**
  - Bone marrow 07/31: about 10% plasma cells.
  - M-protein 08/13: 0.6 g/dL.
  - PET-CT 08/24: no active lesions.
- **Current phase:** pre-transplant work-up is complete. Planned autologous transplant on protocol 9903 with melphalan 200 mg/m². Mobilization with filgrastim and plerixafor is planned for 09/01.

## COVID-19 timeline
| Date | Event |
|---|---|
| 07/01, 07/04 | Positive home tests; a household contact was also positive. Symptoms started 07/02. He is vaccinated. |
| 07/09 | ID COVID treatment telehealth visit: PCR positive, mild illness, no oxygen needed. Started a 5-day course of Paxlovid (nirmatrelvir/ritonavir). Lenalidomide was held. |
| 07/11–07/12 | Antigen still positive. |
| 07/16 | Seen in an isolation room; symptoms mostly gone apart from "brain fog." |
| 07/23 | Still testing positive, no symptoms. |
| 07/31 | Infection documented as resolved. |
| 08/20 | Received Evusheld (tixagevimab/cilgavimab), a preventive antibody injection. |
| 08/28–08/29 | Phone screen negative: no symptoms or known exposure in the prior 14 days. |
| 08/29 11:34 | Nose swab (nasopharyngeal) PCR: SARS-CoV-2 RNA **detected** (Obs 206720). Omicron confirmatory PCR also sent. Negative-strand test **pending**. |
| 08/30 | Phone call: he reports no symptoms. |

- The BMT note lists the infection date as 07/20. The primary notes show onset on 07/02, so I use 07/02 as day 0.
- No antigen result or PCR Ct value (a rough measure of how much virus is present) is on file for the current positive test.

## Current status and data
- **Symptoms:** none. Performance status (KPS) 90%.
- **Vitals 08/29:** BP 142/94, HR 77, temp 36.4 °C, RR 18, SpO2 99% on room air. A later check that day: temp 98.9 °F, BP 135/91.
- **Exam:** lungs clear, no distress.
- **Labs 08/29:**
  - Blood counts: WBC 5.21, neutrophils 3.51, lymphocytes 0.93 (0.38 on 07/31), hemoglobin 15.9, platelets 261.
  - Chemistry: sodium 130 (low), creatinine 0.84, eGFR 100, liver tests normal, LDH 188, ferritin 1018.
- **Antibody levels 08/30:** IgG 1093 (this includes the M-protein), IgA 19.6 (low), IgM 37 (low). His normal protective antibodies are likely low.
- **Heart, lung and ECG tests:** echo EF 57%; lung function FEV1 94% and DLCO 89%; ECG QTc 410 ms.
- **Chest X-ray 08/28:** report not on file.
- **Pre-transplant infection tests:** drawn, results not yet on file.
- **Allergies:** not documented.

## Assessment
1. **Positive PCR without symptoms, 8 weeks after mild COVID-19 treated with Paxlovid, in an immunocompromised host.** He has myeloma, recent lenalidomide and dexamethasone, low lymphocytes and likely low normal antibodies.
   - **Most likely:** prolonged shedding of RNA that cannot cause infection. This is common in immunocompromised patients and does not mean live, contagious virus.
   - **Less likely:**
     - Reinfection: he is within 90 days of the last infection, has no symptoms or exposure, and had Evusheld on 08/20.
     - Ongoing low-level virus replication.
   - **Positive PCR with negative antigen:** this points to a low viral load or non-infectious RNA. In immunocompromised patients a negative antigen alone is not enough, so it should be read together with the negative-strand result and the Ct value. A Ct of 30–35 or higher suggests little or no live virus.
2. **Safety of the transplant steps**
   - G-CSF mobilization does not suppress the immune system or make COVID-19 worse. The main concerns are infection control in the apheresis unit and making sure there is no hidden active infection before melphalan.
   - No transmission of SARS-CoV-2 through a stem cell product has been reported.
   - Melphalan 200 causes deep, prolonged low white counts and mouth/gut injury. Active COVID-19 around the time of transplant raises the risk of severe illness and death, so replication must be excluded before conditioning.

## Recommendations

**A. Mobilization (target 09/01)**
1. From an ID standpoint, start filgrastim (with or without plerixafor) and apheresis if:
   - the negative-strand RNA is not detected,
   - the antigen is negative, and
   - he has no fever or respiratory symptoms on the morning of 09/01.
2. If the negative-strand RNA is detected or the antigen is positive:
   - Hold mobilization.
   - Repeat PCR with Ct, antigen and negative-strand testing in about 7 days.
   - Call ID again and consider a 3-day remdesivir course (200 mg IV on day 1, then 100 mg IV on days 2–3).
   - Do not repeat Paxlovid without a drug-interaction review; rosuvastatin is one interacting drug.
3. If the negative-strand result is still pending on 09/01 but the antigen is negative, the Ct is 30 or higher and he has no symptoms, ID accepts starting G-CSF. If possible, wait for the negative-strand result before apheresis.
4. G-CSF can cause bone pain and low-grade temperature. A fever of 38.0 °C or higher, or any new respiratory symptoms, needs:
   - a repeat PCR with Ct,
   - a respiratory viral panel,
   - blood cultures, and
   - a chest X-ray.

**B. Melphalan conditioning and stem cell infusion: all criteria rechecked within 72 hours before admission**
1. No symptoms and no fever (without fever-reducing medicine) for at least 24 hours.
2. Negative-strand (or subgenomic) RNA not detected on the most recent sample.
3. Repeat PCR is either negative, or positive with a high Ct (30–35 or higher, or rising compared with 08/29) and a negative antigen.
4. No new infiltrate on chest imaging. Review the 08/28 chest X-ray; get a chest CT only if there are symptoms or a concerning finding.
5. Pre-transplant infection tests reviewed and acted on. For example, give hepatitis B prophylaxis if anti-HBc is positive.

If active replication is documented, delay conditioning at least 14–21 days, treat with remdesivir and retest weekly.

**C. Antivirals and prevention**
- No COVID-19 antiviral is needed now.
- Evusheld was given 08/20, so no repeat dose is needed before transplant. The next dose would be due around 02/2023, if it is still active against circulating variants.
- Restart COVID-19 vaccination about 3 months after transplant.
- Continue acyclovir and TMP-SMX. Give other infection prophylaxis during low counts per BMT protocol.
- Follow IgG after transplant. Consider IVIG if IgG is below 400 mg/dL with recurrent infections.

**D. Pending results that affect this plan**
- **Negative-strand RNA (sent 08/29):** the key result for the mobilization decision.
- **SARS-CoV-2 antigen:** ordered STAT by ID.
- **Ct value from the 08/29 PCR:** ask the lab to report it.
- **Omicron confirmatory PCR.**
- **Chest X-ray 08/28 report.**
- **Pre-transplant infection tests:** CMV, HSV, VZV, hepatitis B (HBsAg, anti-HBc), hepatitis C, HIV, HTLV, syphilis and nucleic acid testing.

**E. Infection control (deferred to IP&C)**
- ID does not decide isolation. IP&C should set precautions for the apheresis unit, infusion center and BMT ward.
- Facts for IP&C:
  - Symptom onset was 07/02, more than 20 days ago.
  - No symptoms since late July.
  - Paxlovid course completed.
  - PCR positive on 08/29.
  - Negative-strand and antigen results pending.
- Household and public health guidance are per IP&C and the state health department (CDPH).
- Allergy documentation needs to be reconciled; it is currently not documented.

ID will follow the pending results and update these recommendations.

— Martin Clark, MD, Infectious Diseases