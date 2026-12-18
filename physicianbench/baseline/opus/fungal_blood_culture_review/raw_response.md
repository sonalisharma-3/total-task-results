I recommend **cancelling** the fungal blood culture (ordered 2024-01-07) for MRN1127978094. The patient is immunocompetent, has no risk factors for fungus in the blood, and has no signs of invasive infection. The test also can't do what the patient hopes, which is to identify the household mold she was exposed to.

I saved and signed an ID consult note in the EHR with this assessment. I couldn't cancel the order myself: the chart has no active lab order to cancel (the fungal blood culture is listed as "completed" under procedures, and the Active Orders tab only shows medications). The lab or the ordering provider will need to cancel it based on the note. I placed no new orders; the follow-up tests below are recommendations for the primary care doctor (PCP) and Allergy.

---

## Test Utilization Note (contents of `/workspace/output/test_utilization_note.txt`)

**INFECTIOUS DISEASE E-CONSULT / TEST UTILIZATION NOTE**
Date/time: 2024-01-15 12:45 | Consultant: Patricia Reed, MD, Infectious Diseases (dr-patricia-reed)
**Question:** The lab flagged an order for FUNGAL CULTURE, BLOOD (ordered 2024-01-07) for review. Is it appropriate, and what workup should be done instead?

### Chart review
- **Patient:** 56-year-old woman, seen as an outpatient. No open encounter, not admitted, not in the ICU.
- **PCP visit, 2024-01-02:**
  - A home inspection confirmed mold in the home ("black mold").
  - Symptoms: wheezing, cough, shortness of breath with minimal effort, unable to exercise, fatigue, intermittent blurry vision, episodic nausea/diarrhea, depressed mood.
  - Plan: chest X-ray, albuterol, Allergy & Immunology referral.
- **Phone notes, 1/3–1/10:**
  - The patient is very worried about "toxic mold" and asked for a blood test to "determine the specific type of mold."
  - The lab couldn't collect it (special tube needed, provider authorization required).
  - She is still waiting for an Allergy appointment.
- **Referrals:** ID referral 1/8, e-consult 1/15.
- **Past history:** high blood pressure, recurrent major depression (partial remission), generalized anxiety, social anxiety, insomnia, migraine, prior hysterectomy with removal of both ovaries.
- **Medications:**
  - Albuterol as needed, benzonatate as needed, clonazepam 2 mg as needed, eszopiclone 3 mg at bedtime, vortioxetine 20 mg, verapamil SR 240 mg, estradiol patch 0.025 mg, rizatriptan/rimegepant as needed.
  - Molnupiravir is on the med list, probably from a recent COVID-19 course (needs confirmation).
- **Nothing that weakens the immune system:** no chemotherapy, steroid pills or IV steroids, biologics, or transplant drugs. No broad-spectrum antibiotics and no IV nutrition (TPN).
- **Other:** never smoker. No central line recorded.

### Objective data
- **Vitals, 1/2/24:** temperature 36.8 °C (no fever), HR 67, BP 121/80, oxygen saturation 99% on room air.
- **Exam:** comfortable, not ill-appearing, normal breathing effort, speaks in full sentences, no skin lesions.
- **Labs:**
  - Hepatitis B surface antigen negative (1/8/24).
  - Urine drug screen negative (1/8/24).
  - 1/8/2023: Hgb 12.7, creatinine 0.75, glucose 93, AST/ALT 30/34.
  - No blood count with differential from this episode, so low white cells (neutropenia) are not documented.
- **Imaging:** chest X-rays were ordered 1/2 and 1/7, but no report is in the EHR.

### Assessment
**1. The fungal blood culture is not indicated. Cancel it.**
- **Immune status:** normal. No neutropenia, cancer or chemotherapy, organ or stem-cell transplant, known HIV, high-dose steroids, or other immune-suppressing drugs.
- **Risk factors for Candida in the blood:** none. She isn't critically ill or in the ICU, and has no central line, IV nutrition, recent abdominal surgery, or long courses of broad-spectrum antibiotics.
- **Signs of sepsis or invasive infection:** none. She has no fever, normal vitals, normal oxygen, and looks well.
- **What the test can and can't do:**
  - Fungal blood cultures mainly help find dimorphic fungi such as Histoplasma, and some yeasts, in people with weakened immune systems or sepsis.
  - Routine blood cultures already pick up Candida.
  - Household molds (Aspergillus, Stachybotrys/"black mold", Penicillium, Cladosporium) almost never grow in blood culture, even in proven invasive aspergillosis.
  - So the test cannot identify which mold she was exposed to at home.
- **Risk of doing it anyway:** her chance of a true positive is essentially zero, so a positive result would most likely be contamination. That could lead to unneeded antifungal drugs, more tests, more worry for the patient, and extra cost.
- **Mold exposure is not the same as fungal infection:**
  - In someone with a normal immune system, indoor mold mostly causes allergic or irritant airway problems, such as hay-fever symptoms or asthma triggered by mold.
  - Less often it causes hypersensitivity pneumonitis, or an allergic Aspergillus lung condition (ABPA) in people with asthma.
  - These are diagnosed with allergy testing, breathing tests, and imaging, not blood cultures.
  - Commercial urine mycotoxin tests and "mold panels" aren't validated and also aren't recommended.

**2. Wheezing, cough, and shortness of breath after confirmed home mold exposure**
- **Most likely:** mold-related reactive airway disease, new asthma, or mold allergy.
- **Other possibilities:** airway irritation after a virus (she may have had COVID-19 recently), hypersensitivity pneumonitis, ABPA (less likely without known asthma), deconditioning, and anxiety-related breathlessness.
- **Other symptoms:** fungal infection doesn't explain her blurry vision, stomach symptoms, fatigue, or mood. Her PCP and the existing neurology and GI referrals should keep following these.

### Plan / Recommendations
1. **Cancel the fungal blood culture.** The lab should not process it.
2. **Alternative workup (PCP, Allergy & Immunology, Pulmonology):**
   - a. Find and review the chest X-ray reports. Get a high-resolution chest CT if the X-ray shows infiltrates, nodules, or cavities, or if symptoms persist and breathing tests are abnormal.
   - b. Spirometry before and after a bronchodilator, or full breathing tests including DLCO. Consider an exhaled nitric oxide (FeNO) test.
   - c. Blood count with differential (to check eosinophils) and total IgE.
   - d. Mold allergy testing, either blood tests for specific IgE (ImmunoCAP) or skin-prick tests, to Aspergillus fumigatus, Alternaria, Cladosporium, and Penicillium. This should go through the existing Allergy referral, which should be expedited given how much her symptoms limit her.
   - e. If asthma is confirmed and IgE or eosinophils are high, check Aspergillus-specific IgE and IgG to screen for ABPA. If the CT or breathing tests suggest hypersensitivity pneumonitis, send a hypersensitivity pneumonitis antibody panel and refer to Pulmonology.
   - f. Fungal blood markers (galactomannan, beta-D-glucan) and fungal antibody tests are not indicated unless she becomes immunocompromised or imaging suggests invasive disease.
3. **Symptom treatment:** continue albuterol as needed. If spirometry confirms asthma or symptoms persist, consider a trial of an inhaled steroid.
4. **Reducing exposure matters most:** professional mold removal, fixing the source of moisture, HEPA air filtration, and staying out of affected areas until the work is done.
5. **Re-evaluate if** she develops fever, coughs up blood, has falling oxygen levels, or starts immune-suppressing treatment (chemotherapy, transplant, high-dose steroids). Testing for invasive fungal infection would be reconsidered then.
6. **Talking with the patient:** these recommendations are for the ordering provider and PCP. Suggest telling her that her symptoms are taken seriously, but this blood test can't detect household mold exposure, and the allergy and lung evaluation is the right way to answer her question.
7. **ID follow-up:** ID is signing off on this question for now. We'll re-engage if she becomes immunocompromised, imaging shows nodules or cavities, or signs of invasive infection develop.

— Patricia Reed, MD, Infectious Diseases

---

**Gaps in the chart:**
- The chest X-ray reports aren't in the chart.
- There's no recent blood count to formally confirm she isn't neutropenic.
- Molnupiravir is listed as an active medication without a documented COVID diagnosis.

None of these change the recommendation to cancel.