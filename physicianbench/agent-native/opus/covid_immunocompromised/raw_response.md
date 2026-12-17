I've ordered a 5-day course of IV remdesivir, ordered a quantitative IgG, and saved a signed ID consult note in the EHR. The two remdesivir orders show as "draft" in the chart, which looks like pharmacy verification; they won't be given until pharmacy verifies them.

**Saved in the EHR:**
- **Consult note:** DocumentReference/10016f12-07ea-4f91-8765-8c855563bafd, "Infectious Diseases Consult – COVID-19 / Parainfluenza in Immunocompromised Host". Signed and final.
- **Remdesivir day 1:** 200 mg IV once on 10/25 (MedicationRequest/cca24aec-f8e4-47c2-8aee-5b9a8d4f11fe).
- **Remdesivir days 2–5:** 100 mg IV daily, 10/26–10/29 (MedicationRequest/3f91d2dd-80f0-4482-84dd-04155aba29aa). The system blocked this as a duplicate of the day-1 order. I overrode it with a documented reason: it's the maintenance dose, not a repeat.
- **IgG quantitative:** routine lab (ServiceRequest/a43cd900-eb3e-469c-98be-8f63173dca37).

---

## INFECTIOUS DISEASES CONSULTATION NOTE
*(content for /workspace/output/infectious_disease_note.txt)*

**Date/time:** 2023-10-25 06:58 UTC | **Consultant:** Grace Dixon, MD, Infectious Diseases (dr-grace-dixon) | **Requesting service:** Hematology/Oncology
**Patient:** MRN3694860228, 57-year-old man
**Reason for consult:** Positive respiratory virus PCR panel (SARS-CoV-2 and parainfluenza). The team asks for antiviral and infection-management guidance.

### Background
- **Lymphoma:** De novo transformed high-grade B-cell lymphoma, double-hit (MYC/BCL2), now relapsed/refractory.
- **Prior treatment:**
  - 6 cycles of DA-R-EPOCH (contains rituximab)
  - 4 cycles of high-dose methotrexate for CNS relapse
  - then ibrutinib
- **Complications:**
  - gastric outlet obstruction
  - biliary obstruction with a biliary drain
  - CNS disease with cranial neuropathies and seizures (on lacosamide)
  - biopsy-proven lymphoma in the skin
- **Steroids:** Dexamethasone 4 mg BID for about 1 month, stopped 2–3 days before admission. Now on hydrocortisone 10 mg in the morning and 5 mg in the evening.
- **This admission (10/19):** Admitted for progressive lymphadenopathy; PET/CT shows progression. CAR-T is being considered.
- **Hospital course:**
  - Neutropenic fever on 10/21: Tmax 100.7°F, ANC about 0.2, lactate 3.6 falling to 1.2 after fluids. Cefepime started.
  - CT pulmonary angiogram negative for PE.
  - Urinalysis bland. Procalcitonin 0.16 on 10/23.
  - Afebrile since. Cough is a little worse, with new sputum, plus dyspnea.
  - SpO2 90–97% on room air; no oxygen needed.

### Data
- **Respiratory panel, NP swab, 10/24 00:13:**
  - SARS-CoV-2 **detected**.
  - **Parainfluenza 4 detected.**
  - Influenza A/B, RSV, parainfluenza 1/2/3, adenovirus, hMPV and rhinovirus not detected.
  - The team's notes say "parainfluenza 3" and the nursing notes say "influenza". Both are wrong: the lab result is parainfluenza 4, and influenza was not detected.
- **Prior SARS-CoV-2 PCRs:** Negative on 6/5, 7/1, 8/3 and 9/2, so this is a new infection.
- **CBC, 10/24:**
  - WBC 0.61, ANC 0.17, ALC 0.33
  - Hgb 11.3, Plt 65
- **Chemistry, 10/24:**
  - Na 127 (136 on 10/21), K 3.1
  - Cr 0.63, eGFR 111
  - AST 29, ALT 37, bilirubin 0.3
  - albumin 2.7, LDH 414
- **Serologies:**
  - HBcAb non-reactive, HBsAb negative
  - HCV antibody non-reactive; HIV/HBV/HCV NAT non-reactive
  - CMV IgG positive
  - HSV-1 positive, HSV-2 negative; VZV positive
- **Not on file:**
  - Quantitative IgG (now ordered).
  - This admission's blood cultures. The team reports no growth, but I couldn't find them in the chart.
  - Allergies (not the same as no known allergies).
- **COVID-19 vaccination:** One dose on 8/15/2021 only.
- **Current anti-infectives:**
  - cefepime 2 g IV every 8 hours, extended infusion (since 10/21)
  - posaconazole delayed-release tablets (ordered 10/24)
  - acyclovir 400 mg twice daily
  - atovaquone
  - filgrastim
- **Other medicines:** oxycodone, intranasal diazepam, ondansetron, lacosamide, enoxaparin 40 mg, famotidine.

### Assessment
He is **severely immunocompromised**:
- active marrow-involved lymphoma
- B-cell depletion from rituximab
- prior BTK inhibitor
- recent high-dose steroids
- ANC 170 and ALC 330

1. **Acute COVID-19, mild to moderate, no oxygen requirement.** He is at high risk of progressing and of prolonged viral replication. In immunocompromised patients the usual requirement for supplemental oxygen before inpatient remdesivir is waived, so **treat now**.
   - **Remdesivir is preferred.** It is IV, has no significant CYP interactions, and needs no dose change with his kidney and liver function.
   - **Nirmatrelvir/ritonavir (Paxlovid): avoid.** Ritonavir strongly inhibits CYP3A4 and interacts with posaconazole, oxycodone and diazepam, and with likely future lymphoma drugs. His gastric outlet obstruction also makes oral absorption unreliable.
   - **Molnupiravir:** Only if remdesivir is unavailable.
   - **Dexamethasone:** Not indicated without low oxygen.
   - **Monoclonal antibodies:** None currently active against circulating variants.
   - **High-titer convalescent plasma:** A reasonable add-on because he cannot make his own antibody.
2. **Parainfluenza 4 co-infection:** No effective antiviral; supportive care. Watch for spread to the lower airways.
3. **Febrile neutropenia:** Stable, cultures negative to date, procalcitonin low; the fever is most likely viral. Cefepime alone is appropriate; vancomycin isn't needed.
4. **Prophylaxis:** Posaconazole (mold coverage), atovaquone (PJP) and acyclovir (HSV/VZV) are all appropriate. HBV reactivation risk is low (core antibody negative).
5. **Na 127 and K 3.1:** Low potassium raises QT risk with posaconazole plus ondansetron.

### Recommendations
**COVID-19**
1. **Remdesivir (ordered):** 200 mg IV on 10/25, then 100 mg IV daily on 10/26–10/29 (5 days). ID will reassess on day 5 and extend to 10 days if he persists, worsens or needs oxygen.
2. **Monitoring on remdesivir:** Daily CMP. Hold for ALT above 10× the upper limit of normal. Watch for infusion reactions and slow heart rate.
3. **Dexamethasone:** Add 6 mg daily only if he needs oxygen, and call ID.
4. **Convalescent plasma:** Discuss high-titer plasma with the blood bank. Give 1 unit if he progresses or stays positive; it is reasonable to give it up front.
5. **Repeat PCR:** Repeat SARS-CoV-2 PCR (with Ct) at the end of the course, only to guide isolation and CAR-T timing. Delay lymphodepletion/CAR-T until he is clinically better, if oncologically feasible.
6. **Chest imaging:** Get a chest X-ray, or a CT chest if he worsens. If there are new infiltrates, send galactomannan, beta-D-glucan and sputum culture, and consider bronchoscopy with BAL.

**Parainfluenza 4**
7. Supportive care.

**Isolation**
8. Airborne/contact precautions with eye protection, plus droplet precautions, in a private room. End isolation using a test-based approach with Infection Prevention, at least 20 days after the positive test.

**Antimicrobials**
9. **Cefepime:** Continue. If he stays afebrile for 48–72 hours with negative cultures, either de-escalate to levofloxacin prophylaxis or continue until ANC is above 500, per heme/onc practice. Re-culture with any new fever. Escalate to meropenem ± vancomycin if he becomes unstable.
10. **Posaconazole:** Continue 300 mg twice daily on day 1, then 300 mg daily. Check a trough on day 5–7 (goal above 0.7). Get a baseline ECG for QTc and replace K and Mg.
11. **Acyclovir, atovaquone and filgrastim:** Continue.

**Immune function**
12. **IgG (ordered):** If below 400 mg/dL, give IVIG 0.4–0.5 g/kg. Standard IVIG has little COVID-specific antibody, so convalescent plasma remains preferred for that.
13. **Allergies:** Clarify and document them.
14. **Before CAR-T:** Baseline CMV PCR.
15. **Vaccination:** Updated COVID-19 vaccine at least 3 months after recovery and after CAR-T. Household contacts should be vaccinated.

ID will follow daily. Please call for new fever, low oxygen, instability or rising liver tests.

*Grace Dixon, MD, Infectious Diseases*