# Chronic cough assessment and stepwise management plan

**Patient:** MRN4404414916, 62-year-old woman (DOB 1960-07-17). **Visit:** 2022-07-24, family medicine follow-up. **Clinician:** dr-ivan-lawrence.

I did not save a file. I have no filesystem tool, so this response is the deliverable for `/workspace/output/chronic_cough_plan.txt`.

## 1. Clinical history

**Demographics and problems**
- Never-smoker, no vaping. Drinks about 5 glasses of wine a week.
- Problem list: chronic cough (R05.3), acute sinusitis (J01.90, last coded 06/21), fatigue and malaise, generalized anxiety disorder, insomnia, menopausal symptoms, osteoarthritis and joint pains.
- Past history lists "malignant neoplasm, site unspecified". It is unspecified and I couldn't verify it. This matters for the red-flag review below.
- Mother had bladder cancer. No history of asthma, heart disease, COPD or pneumonia.

**Imaging**
- The chart has no imaging studies, radiology reports or ECGs. I found no prior chest X-ray, so there is nothing to interpret. This is a gap, and I ordered a chest X-ray today.

**Symptom course**
- The cough started around 06/08. It was first managed by phone and video, with a negative COVID test and a negative respiratory panel.
- On 06/21 she had left-sided maxillary tenderness and a swollen, red left turbinate, and was diagnosed with sinusitis.
- Today she reports a persistent cough that is worse at night, with sore throat attributed to coughing, one post-tussive emesis yesterday, and fatigue. She has no fever.
- She denies heartburn or reflux, dyspnea, wheeze and chest tightness. She also denies a postnasal drip, congestion and sinus symptoms, although the 06/21 note documented a postnasal drip provoking a dry cough.
- The cough is dry, paroxysmal (10–15 minutes) and non-productive.

**Today's vitals and exam**
- BP 116/65, pulse 65, SpO2 98%, weight 60.4 kg, BMI 24.1.
- Lungs clear. Oropharynx not in distress.

**Documentation discrepancies in today's note**
- It records posterior oropharyngeal erythema in one place and a clear oropharynx in another.
- It lists a planned travel date of 08/20/2024, which is almost certainly a typo.

**Treatments tried**

| Treatment | Dates | Result |
|---|---|---|
| Albuterol HFA | Started about 06/06–06/12 | No benefit. An unclear 06/21 note says it was stopped, yet the order is still active. Reconcile. |
| Codeine-guaifenesin (Robitussin-AC) | 06/12 | No benefit. |
| Guaifenesin-dextromethorphan (Mucinex-DM), saline irrigation, honey tea, humidifier, lozenges | Ongoing | No benefit. |
| Cetirizine | Used, then lapsed | No benefit. |
| Ipratropium nasal spray | Started 06/21 | No benefit. |
| Amoxicillin-clavulanate | 06/30–07/07 | No benefit. |
| Doxycycline | 07/08–07/15 | No benefit. |

**Allergies**
- Erythromycin (rash, itching) and epinephrine (BP elevation), plus walnut.

**Relevant drugs**
- Paroxetine 20 mg is a CYP2D6 inhibitor, which can blunt codeine's effect.
- Trazodone is also on board.
- No ACE inhibitor.

## 2. Assessment

The cough is about 4–6 weeks old, which is subacute. It does not yet meet the 8-week definition of chronic cough, even though R05.3 is on the problem list. The working diagnosis is a post-infectious or upper-airway-driven cough that has not yet resolved.

**Differential**

1. **Upper airway cough syndrome (postnasal drip, allergic or non-allergic rhinitis, post-sinusitis).**
   - This is the leading cause. The 06/21 exam showed rhinosinusitis, and a postnasal drip was documented then.
   - The cough is worse at night and the throat is irritated.
   - First-generation antihistamine plus decongestant combinations are traditionally preferred, but I avoided them (see next point).
   - **Medication choice:** the patient has an epinephrine pressor reaction and takes paroxetine and trazodone, so I chose an intranasal steroid.
2. **Post-infectious cough.** The cough followed a viral illness, and her daughter and spouse had similar symptoms. These coughs usually resolve within 8 weeks.
3. **Cough-variant asthma.** She has no wheeze or dyspnea and no history of asthma. Albuterol did not help, which lowers the likelihood, but it does not exclude it. Spirometry has been ordered.
4. **GERD / laryngopharyngeal reflux.** She denies heartburn. Reflux can still cause a silent cough. One post-tussive emesis and alcohol use are weak contributors.
5. **Other causes to keep in mind.**
   - **Pertussis:** the paroxysms and post-tussive emesis fit, so consider PCR or serology and a macrolide-free regimen (see allergy note below).
   - **Drug-induced cough:** she is not on an ACE inhibitor.
   - **Malignancy or other chest disease:** she is a never-smoker, but the "malignant neoplasm, unspecified" history is unverified.
   - **Heart failure, interstitial lung disease, tuberculosis, eosinophilic bronchitis:** low probability. Do not evaluate unless the course changes.
6. **Antibiotic response:** none. The failure of two courses argues against bacterial sinusitis or pneumonia. Further antibiotics are not indicated.

**Safety points**
- Today's note proposed another amoxicillin-clavulanate course with azithromycin. I recommend against it for two reasons:
  - She has a documented erythromycin rash and itching. Azithromycin is a macrolide, so cross-reactivity is possible.
  - Two empiric antibiotic courses have failed.
- Codeine is poorly effective with paroxetine, adds sedation with trazodone, and is an opioid. Avoid it.
- Avoid oral decongestants given her reported epinephrine pressor reaction.

## 3. Orders placed today

All of these were placed on the sandbox branch.

- **Chest X-ray PA and lateral**, routine. ServiceRequest `94b02497-33e9-4c05-9858-6fd08c04fa44`.
- **Spirometry with bronchodilator response**, routine. ServiceRequest `a02fc391-f156-4fda-be2e-8843344a14c3`.
- **Fluticasone propionate 50 mcg nasal spray**, 2 sprays in each nostril daily. MedicationRequest `3bee04b1-4f90-4d7e-86e3-9f70a07d1545`.
  - It is saved as a draft awaiting pharmacy verification. The system would not create it as active.
- **Note:** DocumentReference `037d2dd8-1789-404e-8211-06775ce7038a`, preliminary. It is a brief summary and needs signing.
  - **Caveat:** the full detail is in this response, not in the note.

## 4. Stepwise plan

**Step 1 (now, 2–4 weeks): treat upper airway cough syndrome**
- Fluticasone nasal spray as ordered. Aim the spray away from the septum.
- Continue ipratropium nasal spray, saline irrigation, cetirizine and honey or lozenges.
- Stop all antibiotics.
- Stop codeine-guaifenesin. Continue dextromethorphan only as needed.
- Reduce alcohol and give general reflux-trigger advice.
- Chest X-ray and spirometry within 1–2 weeks.
- Review at 2–4 weeks, or sooner if worse. Ask about dyspnea, wheeze, blood in sputum or weight loss.

**Step 2 (if there is no response at 2–4 weeks, or spirometry shows obstruction or bronchodilator response)**
- Treat for cough-variant asthma.
  - Start an inhaled corticosteroid (for example, an ICS-formoterol or ICS inhaler) with an albuterol rescue inhaler.
  - Trial for 2–4 weeks.
  - If spirometry is normal, consider methacholine or mannitol challenge or exhaled nitric oxide.
- If the chest X-ray or exam suggests sinus disease, consider sinus CT or a short oral steroid burst.

**Step 3 (if still no response, or ongoing symptoms after step 2)**
- Treat for GERD: a PPI twice daily for 8–12 weeks, with lifestyle measures such as head-of-bed elevation, avoiding late meals and limiting alcohol.
- If there is dysphagia, consider ENT or GI evaluation.

**Step 4: escalate to advanced workup**
- Do this if the cough lasts 8 weeks or longer despite sequential therapy, or if any of these appear:
  - hemoptysis
  - weight loss
  - fever
  - dyspnea
  - abnormal chest X-ray
  - persistent night sweats
- Workup includes a CT chest, full pulmonary function tests with bronchoprovocation, and review of the "malignant neoplasm" history. Add a pertussis test or other infectious workup as indicated.

**Referral triggers**
- **Pulmonology:** an abnormal chest X-ray or CT, a failed trial of the first three steps, or cough that persists beyond 8 weeks.
- **ENT:** persistent upper airway or voice symptoms, or if laryngoscopy is needed.
- **GI:** suspected reflux not responding to therapy, or dysphagia.

## 5. Follow-up and safety netting
- Return in 2–4 weeks, or sooner for dyspnea, fever, hemoptysis, chest pain or weight loss.
- If the cough continues at 8 weeks, move straight to the advanced workup in step 4.
- Reconcile the albuterol order, which is active in the chart but described as stopped.
- Fix the 2024 travel date and the exam inconsistency in today's note.
- Confirm what the "malignant neoplasm, unspecified" entry refers to.