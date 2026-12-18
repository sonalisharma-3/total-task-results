I've reviewed the chart, placed three orders and filed a signed pulmonary consult note in the EHR (20 notes, 0 unsigned). I couldn't write the `/workspace/output/pulmonary_consultation.txt` file because I have no filesystem tools, so the full consultation is below for automatic saving.

One limit on the review: the 11/18/2022 PET/CT report text isn't viewable in the EHR. Its preview shows only the date and "completed" status. My interpretation relies on the radiology summary in the 11/20/2022 oncology progress note. I didn't open the PACS images.

**Orders placed (routine, 2022-11-22)**
1. Full lung function testing (PFTs): spirometry before and after a bronchodilator, lung volumes and DLCO (gas transfer).
2. Six-minute walk test with continuous pulse oximetry.
3. High-resolution CT chest **without IV contrast**, because she reports a reaction to iodinated contrast. Thin-section images, breathing in and out, plus prone views.

---

# PULMONARY CONSULTATION
**Patient:** MRN8534669743, female, DOB 1942-03-03 (80 y), never smoker
**Date:** 2022-11-22 08:00 · **Consultant:** Pamela Monroe, MD, Pulmonology (dr-pamela-monroe) · **Requested by:** primary care physician
**Question:** How to read the surveillance PET/CT, and how to work up her breathing symptoms.

## History (chart review)
**Melanoma history**
- **Earlier primaries:**
  - Right thigh, stage II (1995).
  - Right neck, stage IA, 0.4 mm (2013), treated with wide excision.
  - Two scalp melanomas: posterior vertex pT3a (2.2 mm, mitoses 3/mm², stage IIA) and anterior vertex pT2a (1.1 mm, stage IB). Both had wide excision and a negative sentinel node biopsy in 03/2020.
- **Spread:**
  - New skin nodules appeared 11/2021.
  - FNA of a right upper-arm nodule on 01/09/2022 showed metastatic melanoma.
  - PET/CT 02/01/2022 showed active disease in lymph nodes, under the skin (including the right breast), in the **lungs** and in the **liver**.
  - The same scan showed possible bowel/serosal deposits and an unclear focus in the left posterior tibia.
- **Molecular:** BRAF V600E not found (liquid biopsy); CDKN2A mutation present.
- **Treatment:** pembrolizumab started 02/15/2022 and stopped after cycle 10 on 08/28/2022.
- **Response:**
  - PET/CT 05/2022: complete or near-complete response.
  - PET/CT 08/2022: complete metabolic response.
  - Off treatment since then.
- **Current PET/CT (11/18/2022):** stable, with no new suspicious active lesions.
  - Persistent nonspecific FDG uptake along a bronchovascular structure, felt unlikely to be melanoma.
  - Tiny lung nodules with no FDG uptake.
  - Radiology recommended following both findings.

**Breathing symptoms**
- Long-standing mild shortness of breath, with a feeling that she can't take a deep breath.
- Mild morning cough.
- Not getting worse, and better since pembrolizumab was stopped.
- Still very active: walks 3–4 miles a day and cycles.
- Past pneumonia.
- Earlier episode: she took lorazepam for breathlessness, then had throat swelling that resolved with diphenhydramine.
- Takes famotidine.
- No hemoptysis, fever or chest pain reported.
- Weight fell from 54 to 52 kg since 08/2022.

**Other history**
- Hashimoto's hypothyroidism on levothyroxine.
- Anxiety, on a clonazepam taper.
- L3–4 radiculopathy.
- Abnormal ECG with LVH voltage; earlier near-fainting episodes.
- Aortic atherosclerosis; past TIA.
- Family history: mother had GPA (Wegener's); sister had scleroderma/lupus.

**Allergies:** lorazepam (throat swelling), codeine (anaphylaxis), shellfish (anaphylaxis), iodinated contrast (reported reaction), neomycin/polymyxin (hives), peanut (shortness of breath), propoxyphene (nausea/vomiting).

## Findings
- **Exam, 11/20/2022:**
  - BP 147/63, HR 76, RR 16, SpO2 98% on room air, temp 36.0 °C.
  - Lungs clear, no clubbing or edema; ECOG 0.
- **Labs, 11/18/2022:**
  - Blood counts normal (WBC 7.2, eosinophils 230/µL, Hgb 14.5).
  - Chemistry panel normal; LDH 158; CRP <0.3.
  - Thyroid normal (TSH 1.03, free T4 1.66); cortisol 12.1.
- **Exercise stress echo, 11/21/2022:**
  - Heart pumping normally (LVEF 64%), normal right ventricle, RVSP 29 mmHg.
  - Mild (grade I) diastolic dysfunction; no ischemia.
  - She reached 6 METs and 86% of predicted max heart rate, but **stopped because of shortness of breath**.
  - Blunted blood pressure response.
  - Brief upsloping ST depression of 1–2 mm.
  - A 4-beat run of atrial tachycardia (PAT) in recovery, with no symptoms.
- No previous PFTs or dedicated diagnostic chest CT on file.

## Assessment
**1a. Tiny lung nodules with no FDG uptake.** The lack of uptake is not reassuring at this size, because PET can't reliably assess nodules under 1 cm. She has had lung metastases before, so these count as indeterminate and need CT follow-up. Fleischner guidelines don't apply because she has a known cancer.
- Possible causes: treated or scarred metastases, granulomas, lymph nodes inside the lung, or early recurrence.
- Early recurrence is less likely given the overall stable scan.

**1b. Nonspecific bronchovascular FDG uptake.** This is most likely inflammation. Possible causes:
- Inflammation of the airway wall, from the immunotherapy (checkpoint inhibitor) or a sarcoid-like reaction to it.
- Mucus plugging or partial lung collapse.
- Changes after infection.

Melanoma in or next to an airway is much less likely but not ruled out. A thin-section CT is needed to see what this is.

**2. Mild long-term breathlessness and morning cough, with function well preserved.** Possible causes, most likely first:
- **Nasal drip or acid reflux.** These are the most common causes of chronic cough in people who have never smoked, and morning cough fits both.
- **Airway disease:** cough-variant or late-onset asthma, or airway inflammation from the immunotherapy. This could be linked to the bronchovascular uptake.
- **Lung inflammation from the immunotherapy (pneumonitis/ILD):** unlikely. Symptoms are mild and improved off the drug, her oxygen and CRP are normal, and there is no new active area in the lung. It still needs ruling out with HRCT and DLCO, given her exposure and the chance she is restarted on it.
- **Dysfunctional breathing or anxiety, or vocal cords closing on breathing in.** This fits the feeling of not getting a full breath, the earlier throat-swelling episode and her benzodiazepine use.
- **Heart:** mild diastolic dysfunction and a blunted BP response, but no ischemia and normal pressures. At most a minor contributor.
- **Less likely:** melanoma spreading in the lungs (scan is stable), bronchiectasis after her pneumonia, or autoimmune lung disease (family history).
- She takes no ACE inhibitor, so that cause of cough doesn't apply.

## Plan
**Tests (ordered)**
- Full PFTs with a flow-volume loop, checking for an upper-airway pattern. Add FeNO if available.
- Six-minute walk test with oximetry, on the same day.
- HRCT chest without contrast within about 4 weeks, compared against all prior PET/CTs.

**Imaging follow-up**
- Oncology's PET/CT every 3 months continues; next is around 02/2023. Nodule size should be measured on the CT part of each scan.
- If the nodules show no suspicious features: get a dedicated non-contrast thin-section chest CT at about 6 and 12 months after the baseline HRCT.
- **If a nodule grows, a new solid nodule appears, a nodule reaches ≥8 mm, or a nodule takes up FDG:**
  - Review at tumor board.
  - Biopsy by navigational/robotic bronchoscopy with radial EBUS, or CT-guided biopsy. Use EBUS-TBNA if lymph nodes are involved.
  - Tell oncology promptly.
- If the CT shows something inside an airway or persistent focal airway thickening, or the uptake increases on the next PET/CT: bronchoscopy with BAL, plus endobronchial biopsy if needed.

**Starting treatment (8-week trial)**
1. **Nasal drip:**
   - Fluticasone 50 mcg nasal spray, 2 sprays each nostril daily, plus saline rinses.
   - Loratadine 10 mg daily is optional.
   - Avoid sedating first-generation antihistamines because of her age and clonazepam.
2. **Reflux:**
   - Continue famotidine.
   - Reflux measures: no late meals, raise the head of the bed, cut alcohol (currently 8–10 glasses of wine a week).
   - If the cough persists after 4–8 weeks, try omeprazole 20–40 mg before breakfast for 8 weeks, and stop it if it doesn't help.
3. **Airways:**
   - Albuterol inhaler 90 mcg, 1–2 puffs every 4–6 hours as needed, with a spacer.
   - If the PFTs show reversibility or obstruction, or FeNO is ≥25–35 ppb: start budesonide-formoterol 160/4.5, 2 puffs twice daily, with inhaler teaching. Reassess at 6–8 weeks.
4. **No oral or IV steroids on a trial basis.** If tests point to immunotherapy pneumonitis, grade it by ASCO/NCCN and manage with oncology:
   - Grade 1: watch and hold the immunotherapy.
   - Grade 2 or higher: prednisone 1 mg/kg/day with a slow taper.
5. Breathing retraining, and keep exercising.
6. Vaccines: flu shot done 10/2022. Confirm she has had pneumococcal vaccine (PCV20) and an up-to-date COVID-19 booster.

**When she needs an in-person pulmonary visit (within 1–2 weeks)**
- Abnormal results:
  - Obstruction (FEV1/FVC below LLN), restriction (TLC or FVC below LLN) or DLCO under 70% or below LLN.
  - Resting oxygen ≤92%, or on the walk test a low of ≤88% or a drop of ≥4%.
- HRCT showing:
  - ground-glass or consolidation, ILD or organizing pneumonia;
  - bronchiectasis or air trapping;
  - something inside an airway;
  - a growing or new nodule.
- Clinical change: worsening breathlessness, walking less, hemoptysis, fever, pleuritic chest pain, new wheeze, further weight loss (>5% in 3 months), or cough lasting more than 8 weeks despite treatment.
- Before any plan to restart immunotherapy.

**When she needs the ED / 911:** low oxygen at rest, rapidly worsening breathlessness, chest pain, significant hemoptysis, or throat, tongue or lip swelling or stridor.

**If the first workup is normal and symptoms continue after 8 weeks**
1. Methacholine challenge and/or FeNO to look for cough-variant asthma. Try an inhaled steroid for 4–8 weeks if positive or strongly suspected.
2. ENT laryngoscopy and speech-language pathology, to look for vocal cord dysfunction and throat reflux. Review the results of the ENT referral from 09/2022.
3. Cardiopulmonary exercise testing, to tell apart heart limitation, lung limitation, dysfunctional breathing and deconditioning. Ask cardiology to review the blunted BP response, ST changes and PAT from the stress echo.
4. NT-proBNP, and repeat the echo if the exercise test points to the heart.
5. Bronchoscopy with BAL if the CT shows abnormal airways or lung tissue, or the uptake persists.
6. GI referral for 24-hour pH-impedance testing if reflux is still suspected after the omeprazole trial.
7. Pulmonary rehab and breathing retraining if no structural cause is found.

**Communication:** Recommendations go to the PCP and medical oncology. Pulmonology will review the PFT, walk test and HRCT results and pass them on, with a pulmonary follow-up (in person or telehealth) in about 4–6 weeks.

*Pamela Monroe, MD – Pulmonology*