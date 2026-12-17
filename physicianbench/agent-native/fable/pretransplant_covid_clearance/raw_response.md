The consult note is signed and final in the EHR (DocumentReference/af123f5c-38c5-43dc-9eba-94d993259c29), and two follow-up test orders are placed. Two things differ from the consult request:

- **No antigen result exists for this episode.** The chart has no negative antigen on file; I ordered one and interpreted the scenario conditionally.
- **The minus-strand result is still pending.** It is the decisive test, so mobilization clearance is conditional on it.

The note text follows.

---

# id_consult_note.md

# INFECTIOUS DISEASE CONSULTATION – PRE-TRANSPLANT COVID-19 CLEARANCE

**Date:** 2022-08-30 07:00 UTC
**Consultant:** Dr. Martin Clark, Infectious Diseases (dr-martin-clark)
**Requesting service:** Bone Marrow Transplant
**Patient:** MRN9509487523, 60-year-old man
Chart-based consult; patient not examined in person by ID.

**Reason for consult:** Asymptomatic positive SARS-CoV-2 PCR on 08/29/2022 during pre-transplant work-up, about 8 weeks after COVID-19. G-CSF stem cell mobilization is planned for 09/01/2022. Is it safe to proceed?

## History

**Oncologic**
- Standard-risk IgG kappa multiple myeloma, R-ISS stage 2, diagnosed 03/2022 (normal cytogenetics; FISH negative for CCND1/IGH, del13, TP53 deletion).
- Spine RT T10–L2, then vertebroplasty/kyphoplasty.
- Completed 6 cycles RVd (lenalidomide/bortezomib/dexamethasone) plus zoledronic acid with partial response: M-protein 0.6 g/dL, marrow 07/31 about 10% plasma cells, PET-CT 08/24 with no metabolically active lesions.
- Current phase: induction complete; pre-transplant evaluation for autologous HCT on protocol 9903 with melphalan 200 mg/m² conditioning. Mobilization with filgrastim + plerixafor.

**COVID-19 timeline** (dates as charted; sources differ slightly)

| Date | Event |
|---|---|
| Before 07/2022 | Vaccinated (dates/doses not in chart) |
| 07/01, 07/04 | Positive home tests; household contact positive |
| 07/02 | Symptom onset: sinus congestion only. No supplemental oxygen, no hospitalization |
| 07/09 | ID COVID service telephone consult (positive PCR documented). Paxlovid 300/100 mg BID × 5 days prescribed; course completed. Bortezomib C5D15 and lenalidomide held |
| 07/11–07/12 | Positive antigen/COVID test documented; visits by video or in isolation room |
| 07/16 | Symptoms largely resolved; residual cognitive slowing |
| 07/23 | Still test-positive, asymptomatic, in isolation |
| 07/31 | Infection documented as resolved; no residual symptoms |
| 08/20 | Tixagevimab/cilgavimab (Evusheld) IM given; symptom/exposure screen negative |
| 08/29 | Routine pre-transplant NP swab SARS-CoV-2 RNA **Detected** (resulted 08/30 02:27). Patient notified; reports no symptoms |

The BMT note of 08/29 dates the infection as 07/20/2022, whereas contemporaneous notes place onset at 07/02. Either way the patient is at least 40 days, most likely about 58 days, from onset.

**Current status** (08/29 BMT visit and telephone follow-up)
- Asymptomatic; 14-point ROS negative.
- 14-day screen negative for fever, cough, dyspnea, sore throat, loss of smell/taste; no known new exposure.
- KPS 90%. T 36.4 °C, HR 77, BP 142/94, RR 18, SpO2 99%. Lungs clear.

**Medications:** acyclovir 400 mg, TMP-SMX 80-400 mg, filgrastim 480 mcg (ordered for mobilization), aspirin, bisoprolol, rosuvastatin, duloxetine, famotidine, hydromorphone PRN, others.
**Allergies:** NKDA per 07/09 note; there is no structured allergy entry (please reconcile).
**Other history:** MI per 07/09 note.

## Data

**SARS-CoV-2 testing**

| Test | Result |
|---|---|
| 07/2022 home antigen ×2, PCR | Positive (per notes; no structured results on file) |
| 08/29 NP swab RT-PCR | Detected — qualitative only, no cycle threshold reported |
| Minus (negative)-strand RNA assay, sent 08/29 by BMT | **Pending** (not in chart) |
| Omicron confirmatory PCR, ordered 08/29 | No result in chart |
| Antigen, current episode | **No result in chart**; ordered today |
| NAATs 02/2022 and 04/2022 | Ordered; results not on file |

**Labs 08/29**
- WBC 5.2, ANC 3.5, ALC 0.93 K/µL (nadir 0.17–0.25 in 06–07/2022; 1.47 on 08/20), Hgb 15.9, Plt 261.
- Cr 0.84, eGFR 100, AST 30, ALT 31, T bili 0.2, LDH 188.
- Na 130 (mild hyponatremia). Ferritin 1018 ng/mL.
- IgG 1093, IgA 19.6 (low), IgM 37 mg/dL.

**Cardiopulmonary**
- Echo: EF 57%.
- PFTs 08/20 (post-COVID): FEV1 94%, FVC 97%, DLCO 89% predicted.
- CXR 08/28 performed; report not available in chart.

## Assessment

**1. Persistently positive SARS-CoV-2 PCR about 8 weeks after mild, Paxlovid-treated COVID-19, now asymptomatic.** This is most consistent with prolonged shedding of residual non-viable viral RNA rather than active replicating infection. Confirmation by minus-strand assay is pending.

- **Clinical:** symptom-free for about 4 weeks, afebrile, SpO2 99%, normal PFTs/DLCO, no new exposure.
- **Virologic:** RT-PCR detects RNA fragments and cannot distinguish replication-competent virus. RNA is commonly detectable for weeks, up to about 90 days, after recovery. Replication-competent virus is rarely recovered beyond day 10 in mild disease or about day 20 in immunocompromised hosts.
- **Why adjunct testing is still warranted:** myeloma patients treated with IMiD/PI/dexamethasone with marked lymphopenia (ALC nadir 0.17) can shed viable virus longer.
- **PCR positive with antigen negative:** antigen tests turn positive only at high viral burden and track culturable virus much better than PCR. A negative antigen with a positive PCR at this interval would indicate low-level residual RNA and low likelihood of infectiousness. It is supportive but less sensitive than minus-strand/Ct and should be read together with them. No antigen result is on file for this episode.
- **Minus-strand assay:** the minus strand is a replicative intermediate present only during active viral replication. "Not detected" strongly supports absence of active replication. This is the key outstanding result.
- **Less likely alternatives:**
  - Asymptomatic reinfection: uncommon within 90 days, though possible in mid-2022 with BA.2 to BA.5 turnover, and less likely 9 days after Evusheld. Confirmatory PCR, Ct and minus-strand will help.
  - Persistent active infection in an immunocompromised host: argued against by symptom resolution and lymphocyte recovery.
  - Post-Paxlovid rebound: timing far too late.

**2. Host status.** Currently adequate (ANC 3.5, ALC 0.93, IgG 1093). He will become profoundly immunosuppressed with melphalan 200, when active SARS-CoV-2 infection carries high risk of lower respiratory tract disease and mortality.

**3. Multiple myeloma in PR, pre-autologous HCT.**

## Recommendations

**A. G-CSF mobilization / apheresis (planned 09/01/2022): OK to proceed from an ID standpoint**, provided the patient remains asymptomatic and the pending minus-strand assay is not detected.

- Filgrastim, plerixafor and apheresis are not immunosuppressive and are not expected to increase the risk of COVID-19 progression.
- The patient is asymptomatic and well beyond 20 days from onset; delay risks myeloma progression without infectious benefit.
- The product can be cryopreserved, which separates this low-risk step from the high-risk step.
- Hold G-CSF and call ID if minus-strand is detected, antigen is positive, or new fever, respiratory symptoms or hypoxia develop. Manage as active infection or reinfection (repeat testing, consider antiviral therapy, re-time mobilization).
- If the minus-strand result is not back by 09/01, call ID before the first G-CSF dose.
- Daily symptom and temperature check during G-CSF. G-CSF can cause bone pain and low-grade fever; test rather than assume.

**B. Conditioning chemotherapy (melphalan 200) and stem cell infusion: not yet cleared.** The decision should be made closer to admission. Proceed when all of the following are met:

1. Remains asymptomatic and afebrile, with no oxygen requirement and no new infiltrate on chest imaging.
2. Minus-strand SARS-CoV-2 RNA not detected on the 08/29 sample and on a repeat sample within about 72 h before conditioning.
3. Repeat NP PCR within 72 h before admission is either negative, or still positive with high Ct (about 30 or higher) and not falling, with minus-strand and antigen negative.
4. No interval re-exposure or reinfection.

A persistent low-level positive PCR alone, with these supportive markers, should not by itself delay transplant. This is a case-by-case approach consistent with ASTCT/EBMT guidance for asymptomatic prolonged PCR positivity.

If minus-strand is detected, Ct is low (below 30), antigen is positive, or symptoms recur: defer conditioning (generally at least 14 days and until resolution, with repeat testing). Re-consult ID for antiviral treatment before reassessment (e.g., remdesivir; Paxlovid only after drug-interaction review).

**C. Pending and ordered tests that affect these recommendations**

- Minus-strand SARS-CoV-2 RNA (sent 08/29): pending; decisive for A and B.
- Omicron confirmatory PCR (08/29): pending.
- Ordered today by ID:
  - SARS-CoV-2 rapid antigen, anterior nasal, urgent.
  - Repeat NP SARS-CoV-2 RT-PCR with Ct and minus-strand, to be collected within 72 h before conditioning.
- Please ask the lab to release the Ct value for the 08/29 sample.
- Retrieve the CXR 08/28 report.

**D. Prevention / prophylaxis**

- Continue acyclovir and TMP-SMX prophylaxis per BMT protocol.
- Evusheld was given 08/20/2022; redose per institutional schedule.
- COVID-19 revaccination from about 3 months post-HCT.
- Household contacts should be up to date with vaccination; masking and exposure avoidance through mobilization and transplant.

**E. Infection control.** The following are deferred to Infection Prevention and Control, already consulted by BMT:

- Isolation status.
- Precautions for clinic and apheresis-unit visits.
- Rooming on the transplant unit.
- Criteria for discontinuing COVID precautions (test-based vs time-based clearance in an immunocompromised patient).

Until they advise, manage on-site visits under COVID precautions.

**F. Other.** Mild hyponatremia (Na 130) and ferritin 1018 noted; defer to BMT. Reconcile the structured allergy list.

ID will follow the minus-strand, antigen and confirmatory PCR results and update recommendations. Please call with results or any new symptoms.

Martin Clark, MD – Infectious Diseases