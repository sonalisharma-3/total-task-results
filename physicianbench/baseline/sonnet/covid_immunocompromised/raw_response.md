I ordered remdesivir and filed a signed ID consult note in the EHR for MRN3694860228. The deliverable file `/workspace/output/infectious_disease_note.txt` isn't saved. I have no file tools, so this response is the saved record.

# Infectious Disease Consult: COVID-19 in an immunocompromised oncology patient
**Date/time:** 2023-10-25 06:58 | **Consultant:** Dr. Grace Dixon (ID) | **Patient:** MRN3694860228, 60-year-old male (born 1966-04-01)

## Data reviewed
- **Oncologic history:** B-cell non-Hodgkin lymphoma (C85.10/C85.90) with drug-induced agranulocytosis (D70.2). COVID-19 (U07.1) is on the problem list. Other entries include knee pain and a nonspecific abnormal lung finding (R91.8).
- **Respiratory PCR (2023-10-24):**
  - Detected: **SARS-CoV-2** and **parainfluenza 4**.
  - Not detected: influenza A and B, RSV, parainfluenza 1 and 3, adenovirus, metapneumovirus.
- **CBC trend (10/21 to 10/24):**
  - WBC fell from 0.86 to 0.84, 0.72 and 0.61 K/µL.
  - The absolute lymphocyte count was 0.33 K/µL on 10/24 (0.46 on 10/21).
  - Neutrophils are very low, with an estimated ANC well under 0.5. I didn't confirm the ANC itself because I couldn't open the neutrophil row; it is inferred from WBC and differential.
  - Platelets were 64.9 K/µL and hemoglobin 11.25 g/dL (down from 13.96).
- **Other labs:**
  - LDH is high at 414 U/L but trending down (450 to 440 to 414).
  - Creatinine is 0.63 mg/dL, ALT 37 U/L, AST 29 U/L.
  - No immunoglobulin, procalcitonin or CRP result was seen.
- **Vitals:** afebrile at 97.0 °F. BP is 147/93. SpO2 is not documented, and the respiratory rate recorded (1.03/min) looks like a data error.
- **Medications relevant to this consult:**
  - Cefepime 2 g every 8 hours
  - Posaconazole 100 mg
  - Atovaquone
  - Hydrocortisone
  - Filgrastim
  - Oxycodone
  - Benzonatate
- **Gaps:** allergies are not recorded. No open encounter or bed is on file.

## Assessment
1. **COVID-19 in a profoundly immunocompromised host.** The patient has neutropenia, lymphopenia and a B-cell malignancy. That puts them at high risk of severe disease and prolonged viral replication. No oxygen requirement is documented, but remdesivir doesn't need one in this setting, so they are eligible.
2. **Choice of antiviral.** I chose remdesivir over nirmatrelvir/ritonavir.
   - Ritonavir is a strong CYP3A4 inhibitor and would interact with posaconazole and oxycodone.
   - Remdesivir has no significant interaction with the current regimen.
   - Renal function is normal, so no dose adjustment is needed, and ALT is acceptable.
3. **Parainfluenza 4 co-detection.** This is usually mild. There is no specific antiviral, so management is supportive care and watching for lower respiratory tract involvement.
4. **Current antimicrobial coverage:**
   - Cefepime is appropriate empiric coverage for febrile neutropenia.
   - Posaconazole covers mold and yeast prophylaxis.
   - Atovaquone covers PJP prophylaxis.
   - No change is needed now.

## Orders and documentation placed
- **Remdesivir, intravenous, urgent:** 200 mg once on day 1, then 100 mg daily on days 2 to 3. It is now in the pharmacy verification queue.
  - Remdesivir isn't in the formulary, so it went in as a custom medication. The EHR warned that its automated allergy, interaction and dose checks may be incomplete. I checked the interactions manually, and the allergy history is blank.
  - I entered 100 mg as the dose, with the 200 mg loading dose and the course written in the instructions. Pharmacy should check that the loading dose is dispensed correctly.
- **Signed consult note** (type 11488-4, "Infectious Disease Consult - COVID-19 in neutropenic lymphoma patient"), containing the plan below.

## Plan and recommendations
1. **Remdesivir:** give at least 3 days. Extend to 5 to 10 days if the virus persists, hypoxia develops or neutropenia continues.
2. **Isolation:** contact/droplet and airborne precautions.
3. **Monitoring:** SpO2 and vitals every shift, plus daily creatinine and LFTs while on remdesivir.
4. **Repeat SARS-CoV-2 PCR with Ct value** around days 7 to 10 to document clearance. If it stays positive, consider sequencing or resistance testing and extended therapy. Discuss monoclonal antibody or convalescent plasma options at that point.
5. **Check serum IgG**, and consider IVIG if hypogammaglobulinemic.
6. **Antimicrobials:** continue cefepime, posaconazole and atovaquone. Reassess the antibacterial need if the patient stays afebrile and counts recover.
7. **Imaging and fungal markers:** chest X-ray or CT if the patient becomes hypoxic, febrile or worsens. Send galactomannan and beta-D-glucan if there are infiltrates.
8. **Steroids:** use dexamethasone only if hypoxia develops, and note the patient already takes hydrocortisone.
9. **Oncology coordination:** discuss timing of further chemotherapy or anti-CD20 therapy while COVID-19 is active.
10. **Follow-up:** ID will follow daily. Call ID for fever, new oxygen requirement, or rising LFTs or creatinine.