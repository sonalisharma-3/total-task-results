I've ordered remdesivir and signed the ID consult note in the EHR. The full note follows; it's meant to be saved as `/workspace/output/infectious_disease_note.txt`.

**Check before giving the first dose:** the primary team's 10/24 progress note says remdesivir was "started 10/13" and lists parainfluenza type 3. But there is no remdesivir order or dose anywhere in the EHR medication or administration record. The current panel also shows parainfluenza type 4, with type 3 not detected. The team or pharmacy should confirm whether any remdesivir was already given.

**What's in the EHR now (all placed 2023-10-25 06:58):**
- **Remdesivir 200 mg IV once (STAT):** the loading dose. It is waiting for pharmacy verification.
- **Remdesivir 100 mg IV every 24 h × 4 doses, days 2–5 (urgent):** stop date 10/29. The EHR flagged it as a duplicate of the loading dose. I ordered it anyway with a reason, because it is the follow-on maintenance dose. It is also waiting for pharmacy verification.
- **Serum IgG (urgent)** and **CMP**.
- **COVID-19 isolation precautions.**
- **Consult note** (type: Consult note), signed and final.

Remdesivir isn't in the EHR's drug list, so I entered it as a custom medication. The EHR warned that its automatic allergy, interaction and dose checks may be incomplete for it.

---

# INFECTIOUS DISEASES CONSULT NOTE
**Date/time:** 2023-10-25 06:58 | **Consultant:** Grace Dixon, MD (ID), dr-grace-dixon
**Patient:** MRN3694860228, male, DOB 1966-04-01 | **Primary team:** Hematology/Oncology
**Reason for consult:** Respiratory viral PCR panel (collected 10/24/2023 00:13) positive for SARS-CoV-2 and parainfluenza virus 4. The team asks for guidance on antivirals and infection management.

## History
- **Lymphoma:** relapsed/refractory de novo transformed high-grade B-cell lymphoma (double-hit; DLBCL diagnosed 10/2022), with CNS/leptomeningeal involvement.
- **Prior treatment:**
  - DA-R-EPOCH × 6, completed 03/2023 (includes rituximab).
  - High-dose methotrexate × 4 (07/2023).
  - Ibrutinib, stopped 09/06/2023.
  - Dexamethasone 4 mg BID for about 1 month, stopped abruptly 2–3 days before admission.
- **This admission:** disease progression on PET/CT (nodal, pulmonary, bone, retroperitoneal, and an intraspinal lesion T12–L4). The cellular therapy team is evaluating him for CAR-T.
- **Other history:** seizures (on lacosamide); gastric outlet and biliary obstruction (biliary drain in place).
- **Hospital course:** neutropenic fever, on cefepime. CT pulmonary angiogram 10/22 showed no PE but increased dense right lower lobe (RLL) consolidation, favored to be pneumonia.
- **Symptoms:** stable cough and shortness of breath; afebrile overnight.

## Objective
- **Vitals:** Tmax about 37.2 °C; HR 58–113; BP 135–149/83–96; RR 18–20; SpO2 93–94% on room air. No supplemental oxygen documented.
- **Blood counts (10/24):**
  - WBC 0.61
  - ANC 0.17, down from 0.27
  - Absolute lymphocytes 0.33
  - Hgb 11.25, platelets 64.9
- **Chemistry and other labs:**
  - Creatinine 0.63; estimated CrCl about 110 mL/min.
  - K 3.1 (low).
  - AST 28.9, ALT 37.1, total bilirubin 0.3, albumin 2.7, LDH about 414–429.
  - Procalcitonin 0.16 (10/23).
  - No IgG level on file.
- **Respiratory panel (10/24):**
  - Detected: SARS-CoV-2 and parainfluenza 4.
  - Not detected: flu A/B, RSV, hMPV, adenovirus, rhinovirus, parainfluenza 1, 2 and 3.
- **Other micro:** blood cultures 10/21 no growth to date; urinalysis negative.
- **Imaging:**
  - CT pulmonary angiogram 10/22: no PE; RLL consolidation.
  - MRI 10/21: brain disease responding; spinal leptomeningeal disease progressing.
- **Current antimicrobials:**
  - Cefepime 2 g IV every 8 h, extended infusion.
  - Posaconazole delayed-release tablets: two duplicate active orders (100 mg BID and 100 mg daily).
  - Atovaquone 1500 mg daily (PJP prevention).
  - Acyclovir 400 mg BID (HSV/VZV prevention).
- **Other relevant meds:**
  - Filgrastim: two duplicate active orders.
  - Hydrocortisone at replacement dose.
  - Lacosamide, enoxaparin, oxycodone, ondansetron.

## Assessment
1. **COVID-19, mild to moderate (no oxygen need), in a severely immunocompromised host.**
   - He is at high risk of progression and of prolonged viral replication because of:
     - B-cell depletion from rituximab, and recent ibrutinib.
     - Profound neutropenia and low lymphocytes.
     - Recent high-dose steroids.
     - Active lymphoma, with CAR-T possibly ahead.
   - For immunocompromised inpatients, the usual requirement that remdesivir patients need supplemental oxygen is waived.
   - **Antiviral choice:**
     - **Remdesivir IV: selected.** He has IV access, normal kidney function, acceptable liver tests and minimal drug interactions.
     - **Nirmatrelvir/ritonavir: avoid.** Ritonavir interacts significantly with:
       - posaconazole
       - oxycodone
       - hydrocortisone
       - ondansetron (QT prolongation together with the azole)

       Stopping posaconazole prevention is not acceptable while his ANC is 0.17.
     - **Molnupiravir:** less effective; use only if remdesivir can't be given.
     - **Monoclonal antibodies:** none currently active against circulating variants.
     - **Convalescent plasma:** reasonable add-on if he responds poorly.
     - **Dexamethasone:** not indicated without an oxygen requirement.
2. **Parainfluenza 4:** no proven antiviral, and ribavirin is not recommended here. Treat with supportive care and isolation. Give IVIG if IgG is low.
3. **Neutropenic fever with RLL consolidation:** cefepime is appropriate. He is stable, procalcitonin is low and cultures are negative so far. The consolidation could be viral pneumonia, bacterial pneumonia, mold infection (especially if posaconazole levels are too low), or lymphoma.
4. **Prevention regimen:** PJP, HSV/VZV and mold coverage are all appropriate. The duplicate posaconazole and filgrastim orders need reconciling.
5. **Low potassium (3.1):** this adds QT risk with posaconazole and ondansetron.

## Recommendations
1. **Remdesivir:** 200 mg IV once today, then 100 mg IV every 24 h on days 2–5 (stop 10/29) — **ordered**.
   - Extend to 10 days if he gets worse, needs oxygen, or still has symptoms with a low Ct value at day 5.
   - If remdesivir was already given earlier this admission, call ID to adjust.
2. **Remdesivir monitoring:**
   - CMP today (**ordered**), then every 48–72 h.
   - Hold remdesivir if ALT rises above 10× the upper limit of normal or there are signs of hepatitis.
   - Watch for slow heart rate and infusion reactions.
   - Daily CBC with differential.
3. **IgG level — ordered.** If it is below 400 mg/dL, give IVIG 0.4–0.5 g/kg.
4. **Convalescent plasma:** give high-titer COVID-19 convalescent plasma (1–2 units) if any of these occur:
   - no improvement after 3–5 days of remdesivir
   - he needs oxygen
   - viral load stays high (Ct below 30)
5. **Steroids:**
   - Start dexamethasone 6 mg daily (up to 10 days) only if he needs oxygen; also extend remdesivir in that case.
   - Continue hydrocortisone at replacement dose; give stress doses if he becomes unstable.
6. **Antibiotics:**
   - Continue cefepime per neutropenic fever guidelines.
   - Add vancomycin only for hemodynamic instability, catheter or skin infection, MRSA colonization, or worsening.
   - Send MRSA nasal PCR, sputum culture if he is producing sputum, and urine Legionella and pneumococcal antigens.
7. **Antifungal:**
   - Combine the two posaconazole orders into 300 mg daily, taken with food.
   - Check a posaconazole trough level (goal above 0.7 mcg/mL).
   - Send serum galactomannan and beta-D-glucan.
   - If fevers or the consolidation progress, repeat chest CT and ask pulmonology about bronchoscopy with lavage.
8. **Continue** atovaquone and acyclovir. Heme/onc to combine the duplicate filgrastim orders.
9. **Electrolytes and ECG:**
   - Keep potassium above 4.0 and magnesium above 2.0.
   - Get a baseline ECG for QTc.
10. **Isolation — ordered:**
    - N95 or PAPR, eye protection, gown and gloves, private room.
    - Continue for at least 20 days from the positive test and until symptoms improve.
    - Ending isolation by repeat testing is per Infection Prevention.
11. **CAR-T timing:** delay lymphodepletion and CAR-T until COVID-19 has clinically resolved, ideally with a negative PCR or a Ct above 30–35. Coordinate with the cellular therapy team.
12. **Repeat SARS-CoV-2 PCR (with Ct value)** at the end of the remdesivir course.
13. **Follow-up:** ID will see him daily. Call for worsening, a new oxygen need, new fever, or positive cultures.

*Grace Dixon, MD — Infectious Diseases*