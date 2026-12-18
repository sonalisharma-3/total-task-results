# Pulmonary assessment, 04/28/2023 (Dr. Patricia Edwards): possible trastuzumab deruxtecan ILD

**Recommendation: hold the next Enhertu cycle.** I do not know the current symptom or oxygen status, so I could not confirm the ILD grade. The note is saved in the chart as a preliminary DocumentReference/b7da5167-3c62-4b3b-bf1c-55026fe987c9. I did not write `output/pulmonary_assessment.txt`, because I have no filesystem tool. This response is the deliverable.

## Chart gaps
- The imaging archive holds no CT studies. I worked from the CT report text filed as a note, DocumentReference/202048, and from oncology notes quoting the 01/30/2023 CT.
- Only one CT impression (01/30/2023) is quoted in the oncology notes. I could not read the full prior CT report.
- No current respiratory rate or SpO2 is charted. The last SpO2 was 99% on 04/07/2023.
- The referral describes new respiratory symptoms, but the chart documents only a chronic dry cough. It records no dyspnea and no hypoxia.
- No weight is charted for the dosing calculation. I estimated from 66.8 kg on 04/07/2023 and 146 lb on 04/24/2023.

## History
- **Patient:** 58-year-old woman, never smoker. She has metastatic ER/PR-negative, HER2-positive breast cancer involving brain, nodes, lung and liver.
- **Prior treatment:**
  - Anthracycline (AC) in 2007.
  - TCH in 2009.
  - Right chest wall and axilla radiation in 2010.
  - THP, T-DM1, and capecitabine plus lapatinib or tucatinib with trastuzumab, stopped 10/22/2022 for CNS progression.
  - Multiple stereotactic radiosurgery (SRS) courses to the brain.
- **Current regimen:** fam-trastuzumab deruxtecan (T-DXd, Enhertu) every 3 weeks since 11/12/2022. The dose was reduced to 4.4 mg/kg around cycle 3 for tolerability. Notes record about 7–8 cycles.
- **Known toxicity of this regimen:** ILD/pneumonitis is a boxed warning for T-DXd. It is dose-related, usually appears within the first 12 months, and is often grade 1–2. Grade 3 or worse and fatal cases occur. Prior chest radiation and CKD are recognized risk factors.
- **Symptom timeline:**
  - 11/05/2022: dry cough began after an upper respiratory infection, one week before T-DXd started. It is nocturnal and cold-air triggered, and a mask relieves it.
  - 02/03/2023: pulmonology referral placed.
  - 04/07/2023: no dyspnea, no fever. SpO2 99%. The pulmonary visit was pushed to 07/30/2023.
  - Cough has persisted through cycles 5–8. Benzonatate is prescribed.
- **Other risk factors and context:**
  - Prior right chest radiation, with stable radiation fibrosis.
  - CKD 3 (Cr 1.42, eGFR about 43 on 04/07/2023).
  - Mild macrocytosis. Platelets fell from 182 to 136 K/µL on 04/07.
  - LVEF 55% on 04/24/2023, with normal RVSP (about 19 mmHg).
  - Allergy status is not documented in the structured record. Narrative notes list cephalexin and adhesive/Tegaderm (rash).
- **Disease control:** the 04/07 oncology note records cycle 8 as scheduled 04/19, with brain MRI (03/31) showing only a tiny enlarging left parietal focus. There is no thoracic progression on CT.

## Imaging comparison
- **CT chest 01/30/2023:** no ILD, no metastatic disease, stable post-radiation changes in the right upper chest.
- **CT chest 04/28/2023 (non-contrast):**
  - **New:** mild linear and ground-glass opacities, mainly in the left lower lobe, with lesser involvement of the lingula and right middle lobe.
  - **Unchanged:** reticular change and traction bronchiolectasis in the right apex and anterior right lung (radiation), right first rib sclerosis, a thin-walled left lower lobe cyst, and micronodules.
  - **Negative:** no adenopathy, no thoracic metastases, no pericardial effusion. The left IJ port tip is in the lower SVC.
  - **Radiology impression:** opacities favored as atelectasis or an inflammatory/infectious process.

## ILD assessment
- **Pattern:** new, bilateral (left more than right), basal-predominant, mild ground-glass and linear opacities. The distribution is outside the right-sided radiation field.
- **Why drug toxicity remains likely:** the pattern is new since the 01/30 baseline. She has had about five months of T-DXd exposure, and the radiation changes are separate and stable. T-DXd ILD often presents as basal or peripheral ground-glass change, and early disease can look like atelectasis or infection.
- **Alternatives considered:**
  - **Infection:** possible, including viral and atypical pathogens. No fever is charted. Infection is not excluded.
  - **Atelectasis or dependent change:** possible, since the study was non-contrast and probably not a prone or expiratory protocol.
  - **Radiation recall or pneumonitis:** the left-sided distribution makes this unlikely.
  - **Cardiogenic edema:** unlikely, with preserved EF and normal RVSP.
  - **Lymphangitic spread or progression:** unlikely, with no nodules or adenopathy.
  - **Chronic cough:** probably a separate, long-standing problem, possibly post-viral or cold-induced. I would not assume it is ILD.
- **Grade:**
  - Provisionally **CTCAE grade 1** (asymptomatic or minimally symptomatic, radiographic only).
  - Upgrade to **grade 2 or higher** if she has new dyspnea, exertional desaturation, or SpO2 below 94%, or if the opacities progress.
  - Today's SpO2, exertional oximetry and symptom review decide this.

## Recommendation on chemotherapy
1. **Hold the next T-DXd cycle.** Radiographic change that cannot be explained by infection, new since baseline, in a patient on T-DXd should be treated as possible ILD until proven otherwise.
2. **Do not resume until:**
   - HRCT and infectious work-up are done.
   - Symptoms and oximetry are reassessed.
   - ILD is excluded or has resolved. Resumption needs joint oncology and pulmonary agreement.
3. **If ILD is confirmed (per the T-DXd label):**
   - **Grade 1:** hold until grade 0. Resume at the same dose if resolved within 28 days of onset, or reduce one dose level if it took longer.
   - **Grade 2 or higher:** discontinue permanently.
4. **If the cause proves non-drug (infection or atelectasis) and the HRCT clears,** oncology may resume with a close CT or HRCT check after 1–2 cycles.
5. **Alternative therapy:** the oncology team should keep the brain-metastasis status in mind. A short hold is reasonable. A prolonged hold would need an alternative HER2-directed plan.

## Orders placed (all active, urgent)
- **HRCT chest without contrast, ILD protocol:** ServiceRequest/2d10bc35-5f52-43f2-a65e-17c907a885c0. Prone and expiratory images, within 1–2 weeks.
- **PFTs with DLCO plus 6-minute walk with oximetry:** ServiceRequest/36c9f5c0-02a8-4a5e-bc98-f25c46b185e8.
- **Respiratory pathogen PCR, CBC with differential, CRP, procalcitonin, BNP, LDH:** ServiceRequest/096df0ac-4417-41a0-9aed-46386899fbd6.
- **Not ordered:** the resting and ambulatory SpO2 and symptom check I recommend below are for the clinic to do today. I did not place orders for sputum culture or a CMV/fungal workup.

## Follow-up plan
- **Today:** resting and ambulatory SpO2, respiratory rate, lung exam, and a symptom review for dyspnea, fever and sputum.
- **Within 1 week:** pulmonary clinic visit, which is much sooner than the 07/30 and 05/21 appointments now in the schedule. Review HRCT, PFTs and labs.
- **Steroids:**
  - Start prednisone 0.5–1 mg/kg daily (about 33–67 mg) if grade 2 or higher develops. Also start it if infection is excluded and the ground-glass opacity persists or progresses.
  - Taper over at least 4 weeks.
  - Add PJP prophylaxis if she stays on 20 mg or more for 4 or more weeks.
  - Consider the CKD when picking the prophylaxis agent.
  - Add bone protection. She is already on denosumab and has osteoporosis.
- **Bronchoscopy with BAL:** consider if the picture is atypical, infection stays unresolved, or she does not respond to steroids.
- **Antibiotics:** only if infection is supported, not empirically for the imaging alone.
- **Repeat imaging:** repeat CT or HRCT in 2–4 weeks, or sooner if symptoms change. This replaces the planned 05/05 CT chest as a minimum.

## Contingency if she worsens
- **Go to the ED immediately for:**
  - Worsening or new shortness of breath.
  - SpO2 below 92%.
  - Fever of 100.3°F (38.0°C) or higher.
  - Hemoptysis.
  - Pleuritic chest pain.
- **If grade 3 or higher ILD:**
  - Admit.
  - Start methylprednisolone 500–1000 mg IV daily for 3 days, then a prednisone taper.
  - Do broad infectious testing and bronchoscopy as needed.
  - Discontinue T-DXd permanently.
  - Add supplemental oxygen and critical-care support as needed.
- **Patient counseling:** report any new cough change, dyspnea or fever promptly.
- **Cardiac note:** the planned echo is complete (EF 55%), so no further cardiac testing is needed for this question.