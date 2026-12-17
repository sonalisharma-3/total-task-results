# Infectious Disease Consult: COVID-19 in a neutropenic lymphoma patient

**Patient:** MRN3694860228, 57-year-old man. **Date:** 2023-10-25 06:58. **Consultant:** Dr. Grace Dixon, ID.

## Orders and EHR documentation
- **Remdesivir order:** MedicationRequest/f74a623d-0a81-406f-8c42-383e39a52da1. It is saved as a draft, pending verification. Pharmacy or the primary team must verify it before the first dose.
- **Consult note:** DocumentReference/553fa100-ed7b-437a-9e5a-63aaa4413f7d, preliminary. I saved only a short summary in the EHR. The full assessment is below, and the saved file is meant to hold it.
- **Notes review:** I could not read the prior clinical notes. The notes tool failed, so the oncology treatment details below come from problem-list codes and orders only.

## Data reviewed
- **Respiratory PCR (2023-10-24 00:13):**
  - SARS-CoV-2 RNA **detected**.
  - Parainfluenza 4 **detected**.
  - Not detected: influenza A and B, RSV, adenovirus, metapneumovirus, rhinovirus, parainfluenza 1, 2 and 3.
  - On 2023-09-02 the SARS-CoV-2 result was not detected, so this is a new infection.
- **Oncology history:**
  - Diffuse large B-cell lymphoma with multiple nodal sites (C83.38) and other lymphoma codes.
  - Many chemotherapy encounters (Z51.11); the last coded 2023-09-17.
  - Drug-induced agranulocytosis (D70.2) coded as recently as 2023-10-24.
  - Biliary obstruction and a seizure history.
  - Methotrexate was last seen 2023-07-23.
  - The exact current regimen and any anti-CD20 exposure are **not confirmed**.
- **CBC 2023-10-24 15:42:**
  - WBC 0.61 K/uL.
  - Neutrophils: 24.7% segmented plus 3.8% bands, so **ANC is about 0.17 K/uL (my calculation)**. The 10-22 ANC was 0.26.
  - Absolute lymphocytes 0.33 K/uL.
  - Hgb 11.25 g/dL, falling from 14.65 on 10-19.
  - Platelets 64.9 K/uL.
- **Other labs:**
  - Creatinine 0.63 mg/dL, eGFR about 111.
  - AST 28.9 and ALT 37.1 U/L.
  - INR 0.96.
  - Procalcitonin 0.16 ng/mL on 10-23.
- **Vitals:**
  - Latest at 10-24 22:49: BP 147/93, temperature 97.0 °F.
  - Recorded range over 10-22 to 10-24: temperature 95.6 to 106.5 °F, SBP 129 to 196.
  - **No SpO2, respiratory rate or weight is documented.**
- **Medications (all orders; no administrations are charted):**
  - Cefepime 2 g extended infusion (ordered 10-21).
  - Posaconazole 100 mg delayed-release tablets (ordered 10-24).
  - Acyclovir 400 mg PO.
  - Atovaquone suspension.
  - Filgrastim (two orders on 10-24).
  - Hydrocortisone 10 mg.
  - Oxycodone, lacosamide, enoxaparin 40 mg, famotidine, benzonatate.
  - Furosemide and IV fluid boluses on 10-22.
  - Imaging contrast on 10-21 and 10-23, and an FDG-PET tracer on 10-20.
- **Allergies:** not documented. This is not the same as no known allergies, and it should be clarified.

## Assessment
1. **COVID-19 in a severely immunocompromised host.**
   - Risk factors: active DLBCL on chemotherapy, profound neutropenia (ANC about 0.17), lymphopenia (0.33) and steroid exposure.
   - These put him at high risk for progression to severe disease and for prolonged viral replication and shedding.
   - The current severity cannot be graded because oxygen saturation and respiratory rate are not recorded. Symptoms are suggested only by benzonatate being ordered.
2. **Parainfluenza 4 co-detection.**
   - It is usually a mild illness, but it can cause lower respiratory disease in neutropenic patients.
   - No antiviral is proven for parainfluenza (ribavirin is not recommended). Management is supportive.
3. **Neutropenia, possibly with fever.**
   - The record shows a temperature of up to 106.5 °F, and cefepime was started 10-21.
   - Fever with ANC under 0.5 meets the febrile neutropenia threshold. Cefepime is appropriate empiric coverage.
   - The low procalcitonin does not exclude bacterial infection in this setting.
4. **Antimicrobial prophylaxis** is in place: posaconazole (mold), acyclovir (HSV/VZV) and atovaquone (PJP). It is appropriate for this level of immunosuppression.

## Antiviral selection
- **Remdesivir is the agent of choice, even without supplemental oxygen.**
  - Immunocompromised patients are a recognised exception to the oxygen requirement. A three-day course is established for high-risk outpatients.
  - **Dose:** 200 mg IV on day 1, then 100 mg IV daily. I ordered days 2 to 5 for a **5-day total course**.
  - **Extension:** I suggest extending to 10 days if he stays PCR-positive or symptomatic, or deteriorates. Extended courses are commonly used in hematologic malignancy.
  - **Renal and hepatic function:** eGFR is about 111 and transaminases are normal. No adjustment is needed; I would still check LFTs every 48 to 72 hours.
- **Nirmatrelvir/ritonavir (Paxlovid) is not recommended.**
  - Ritonavir is a strong CYP3A4 inhibitor and would interact with posaconazole, oxycodone and possibly lacosamide.
  - Other concerns are a possible need for chemotherapy changes and uncertain drug exposure.
- **Molnupiravir** is a lower-efficacy alternative. It is not preferred in a patient who is already marrow-suppressed.
- **Corticosteroids:** dexamethasone is indicated only if hypoxemia develops. Reassess steroid exposure, because he is already on hydrocortisone.

## Infection management recommendations
1. Verify and start remdesivir now. Obtain a baseline LFT panel and creatinine.
2. **Isolation:** airborne plus contact precautions, with eye protection, in a negative-pressure room if available. Notify infection prevention.
3. **Severity workup:**
   - Document SpO2, respiratory rate and a full set of vitals.
   - Obtain a chest radiograph, or review the 10-23 CT if one was done.
   - Get lactate, CRP, ferritin and D-dimer.
   - Get blood cultures x2 if febrile, plus a urinalysis and culture.
   - Get a serum galactomannan and consider a beta-D-glucan.
4. **Lower respiratory tract involvement:** if there are new infiltrates or hypoxemia, obtain a CT chest and consider bronchoscopy with BAL. Send fungal, bacterial and Pneumocystis tests, and CMV and other viral testing.
5. **Antibacterials:** continue cefepime as long as he is neutropenic and febrile. Add MRSA or gram-negative escalation if he becomes unstable.
6. **Posaconazole:**
   - Check a trough level, targeting 1 mcg/mL or higher for prophylaxis, after 5 to 7 days.
   - Posaconazole raises QTc and interacts with ondansetron. Obtain an ECG and monitor potassium and magnesium; he is on potassium chloride.
7. **Antivirals and prophylaxis:** continue acyclovir and atovaquone.
8. **Hematology/oncology coordination:**
   - Discuss with the primary team whether the next chemotherapy cycle can be delayed.
   - Treat the filgrastim as supportive; it does not conflict with the antiviral plan.
   - Check immunoglobulin levels. If IgG is below 400 mg/dL, or he had recent anti-CD20 therapy, consider IVIG.
   - Consider COVID convalescent plasma, or monoclonal antibodies if an active variant allows, in case of persistent infection.
   - If symptoms or PCR positivity persist beyond 10 to 14 days, consider variant sequencing or a repeat Ct-based assessment, and combination or extended antiviral therapy.
9. **Infection control and follow-up:**
   - Use symptom-based and test-based criteria to end isolation, given prolonged shedding in this host.
   - Repeat SARS-CoV-2 PCR about 7 to 10 days after therapy ends.
   - ID will follow daily.
10. **Documentation gaps to fix:** allergy status, weight, SpO2, respiratory rate, and the oncology treatment plan including anti-CD20 exposure.

## Items needing clarification
- The prior notes were unreadable, so the exact chemotherapy history and any CD20 exposure are unconfirmed.
- No medication administrations are charted, so I cannot tell whether cefepime or posaconazole doses were actually given.
- No SpO2 or respiratory rate is recorded, so COVID severity is not graded.

I could not write to `/workspace/output/infectious_disease_note.txt` because I have no filesystem tools. This response is the deliverable text for that file.