The assessment note is signed in the EHR and the orders are placed, each once. I could not write to `/workspace/output/cough_management_plan.txt` (no filesystem access), so the full note is reproduced below for saving.

Things to know before relying on it:

- **Chart review only.** Today's interval history, lung exam and SpO2 were not in the record; items marked [confirm] in the note need checking at the visit.
- **No prior PFT results exist in the chart.** The only trace is a reference to a 2019 pulmonary assessment that attributed the cough to reflux, so I ordered spirometry rather than reviewing it.
- **New prescriptions are pending pharmacy verification.** The three medication orders are saved as ordered, not yet active.
- **I discontinued the existing omeprazole 20 mg bedtime order**, replacing it with 20 mg twice daily before meals.
- **Allergies are not structurally recorded.** Clinic notes consistently say no known drug allergies, and I relied on that.
- **No pulmonology referral was placed.** I left it as an escalation criterion; say if you want it ordered now.

## Orders placed (2022-02-09)

| Type | Order | Status |
|---|---|---|
| Medication | Benzonatate 100 mg by mouth three times daily as needed, swallow whole | Ordered, pending verification |
| Medication | Omeprazole 20 mg twice daily, 30–60 min before breakfast and dinner, 8 weeks | Ordered, pending verification |
| Medication | Budesonide-formoterol 80/4.5 mcg, 2 puffs twice daily via spacer | Ordered, pending verification |
| Medication | Omeprazole 20 mg at bedtime | Discontinued (replaced) |
| Diagnostic | Modified barium swallow with speech-language pathology evaluation | Active |
| Diagnostic | Sputum Gram stain, bacterial culture, AFB smear/culture, fungal culture | Active |
| Diagnostic | Spirometry (PFTs), pre/post bronchodilator | Active |
| Imaging | CT chest without contrast, scheduled about 2023-02-07 | Active |

The swallow study and sputum orders are free-text custom orders because the catalogue has no matching item.

## Clinical note (as signed: "Chronic Cough Evaluation and Empiric Treatment Plan - Geriatric Follow-up")

**SENIOR CARE CLINIC – FOLLOW-UP: CHRONIC COUGH EVALUATION AND EMPIRIC TREATMENT PLAN**
Date: 2022-02-09. Author: Dr. Helen Wright (dr-helen-wright), Geriatric Medicine.
Source note: assessment is based on chart review (notes 11/2021–02/2022, CT 02/07/2022, labs). Today's interval history, lung exam and SpO2 are to be confirmed at the visit; items marked [confirm] were not available in the record.

### Subjective / history

- 93-year-old woman (DOB 1928-10-18), dependent in ADLs/IADLs, lives with daughter, family administers medications, hard of hearing, upper and lower dentures. NKDA per clinic notes (no structured allergy entry in chart).
- Chronic cough for years, recently worse with paroxysms. Mostly dry with itchy/irritated throat and postnasal drip; at times feels deep-seated.
- Exertional dyspnea after about 2 blocks, with wheeze noted by daughter (12/06/2021).
- Good appetite, no weight loss (63 kg 01/31/2022; 62.3 kg 12/2021). Dysphagia denied on screening 01/31/2022.
- Family called 02/02/2022 because the cough is not improving.
- Relevant history:
  - Cardiovascular: paroxysmal AF on apixaban 2.5 mg BID; hypertension; NSTEMI 2016 with normal coronaries.
  - Oncology/surveillance: colon cancer 1989 and 2017 (right hemicolectomy); stable right renal mass; multiple pulmonary nodules.
  - Bone/joint: osteoporosis on weekly alendronate; CPPD on colchicine and prednisone 5 mg daily.
  - Other: post-herpetic neuralgia; hypothyroidism; GERD (diagnosed 01/31/2022); chronic hyponatremia; restless legs.

### Prior cough workup and treatment response

- **Pulmonary assessment 2019:** cough felt to be reflux-mediated (per 02/01/2022 note). No PFT/spirometry results are present in the available record.
- **Upper airway cough syndrome:** fluticasone nasal spray (used only as needed; family reports no help); ipratropium 0.03% nasal spray and loratadine, both as needed, added 12/06/2021. No meaningful improvement.
- **Bronchodilators:** albuterol HFA and ipratropium-albuterol (Combivent), both as needed, on the med list. No documented benefit for cough; never on a controller inhaled corticosteroid.
- **GERD:** omeprazole 20 mg at bedtime started 02/01/2022. Only 9 days, and bedtime dosing is suboptimal (a PPI works best 30–60 min before a meal); too early to call a failure.
- **Systemic steroid:** prednisone taper 20 mg → 5 mg in 12/2021–01/2022 for CPPD, now 5 mg daily. Cough worsened despite this, which argues somewhat against a strongly steroid-responsive (eosinophilic) cough, though the low dose may be insufficient.
- **Drug causes:** no ACE inhibitor (on irbesartan, an ARB, not a typical cough cause). Non-smoker status [confirm].

### Objective

- **Vitals 01/31/2022:** BP 117/64, HR 84, T 36.6 °C, SpO2 95% on room air, weight 63 kg, height 142 cm, BMI 31.1. Today's vitals/exam [confirm].
- **Labs:** creatinine 0.9 mg/dL, eGFR 60 (02/06/2022). On 12/02/2021: WBC 9.1–9.2, Hgb 12.8–13.2, eosinophils 1.3% (0.12–0.13 K/uL, no eosinophilia), Na 136.6, K 3.6, Ca 9.3, TSH 2.90.
- **CT chest/abdomen/pelvis with contrast 02/07/2022** (compared with 06/09/2021 and 03/03/2019):
  - 5 mm part-solid right upper lobe nodule (3 mm solid component), unchanged from 06/2021; likely adenocarcinoma spectrum. Follow-up CT in 12 months recommended.
  - Mosaic attenuation in both lower lobes (suggests small airways disease/air trapping); mild cylindrical bronchiectasis in the lower lobes; mild dependent bibasilar atelectasis. Radiology: may contribute to chronic cough.
  - No consolidation, effusion, mass or adenopathy.
  - Stable bilateral micronodules. Stable 1.3 cm enhancing right renal lesion. No evidence of colon cancer recurrence. Coronary and aortic calcification, normal heart size.

### Assessment

1. **Chronic refractory cough, recently worsening – likely multifactorial.** No red flags in the record (no hemoptysis, fever, weight loss or hypoxemia; CT without mass, consolidation or interstitial lung disease).
   - **a) GERD / laryngopharyngeal reflux – probable contributor.** Prior pulmonary impression, dry cough with throat irritation, obesity, and several reflux-promoting factors (weekly alendronate, amlodipine, bedtime dosing, large appetite). The current PPI trial is under-dosed, mistimed and too short. Optimize rather than abandon.
   - **b) Cough-variant asthma / small airways disease – plausible.** Exertional wheeze, mosaic attenuation on CT, no controller inhaled corticosteroid trial yet. Blood eosinophils normal. Warrants spirometry and an empiric inhaled corticosteroid/bronchodilator trial.
   - **c) Upper airway cough syndrome – less likely the sole cause.** Persistent postnasal drip and itchy throat, but poor response to intranasal steroid (used inconsistently), nasal ipratropium and loratadine. Continue, but make the nasal steroid scheduled. First-generation antihistamines avoided (Beers criteria, age 93).
   - **d) Mild lower-lobe bronchiectasis – structural cause on CT.** May reflect chronic airway infection or recurrent micro-aspiration. Needs sputum microbiology, including mycobacteria given the micronodules and chronic prednisone.
   - **e) Silent/micro-aspiration – must be excluded.** Risk factors: age 93, frailty and ADL dependence, dentures, lower-lobe dependent distribution of bronchiectasis/atelectasis, reflux, and CNS-active drugs (gabapentin, pramipexole). Denial of dysphagia does not exclude silent aspiration.
   - **f) Less likely:** drug-induced (no ACE inhibitor), heart failure (normal heart size, no effusion; on torsemide), malignancy (stable nodule, no adenopathy), pertussis/post-infectious.
2. **Part-solid right upper lobe nodule, 5 mm,** stable since 06/2021 (slight growth 2019 → 2021). Not the cause of cough; surveillance needed.
3. **GERD.**
4. **Osteoporosis** on alendronate and chronic prednisone (relevant to PPI and inhaled steroid choices).
5. **Paroxysmal AF** on apixaban (relevant to beta-agonist use).

### Plan

**Symptomatic relief**
- Benzonatate 100 mg by mouth three times daily as needed for cough (ordered).
- The capsule must be swallowed whole, never chewed, sucked or crushed (oropharyngeal anesthesia, choking/aspiration risk). Family to supervise every dose. Hold if any swallowing difficulty appears.
- Avoid codeine/opioid antitussives and sedating antihistamines (falls, delirium, constipation).
- Non-drug: sips of water, honey/lozenges, humidified air, avoid throat clearing.

**GERD optimization**
- Omeprazole changed from 20 mg at bedtime to 20 mg twice daily, 30–60 min before breakfast and before dinner, for an 8-week trial (new order placed; bedtime order discontinued).
- Then step down to the lowest effective dose, or stop if no benefit. Long-term PPI risks for her: fracture/osteoporosis, hypomagnesemia (already on magnesium oxide), B12 deficiency, C. difficile, pneumonia.
- Reflux precautions: head of bed elevated 15–20 cm, no food for 3 hours before lying down, smaller evening meals, limit caffeine, mint, chocolate and fatty food.
- Alendronate: confirm correct technique (full glass of water, upright for 30+ min). If reflux or a swallowing abnormality is confirmed, stop the oral bisphosphonate and discuss a non-oral agent with the osteoporosis prescriber.

**Empiric airway therapy**
- Budesonide-formoterol 80/4.5 mcg, 2 puffs twice daily via spacer for 4–8 weeks (ordered; low dose).
- Rinse/gargle and clean dentures after each use (thrush risk, already on prednisone). Teach-back inhaler technique with daughter.
- Monitor for palpitations/tremor given paroxysmal AF; if not tolerated, switch to inhaled corticosteroid alone.
- Ideally collect sputum before the first dose.
- Continue albuterol HFA as needed. Stop using Combivent in addition (duplicate short-acting bronchodilators) [reconcile at visit].

**Upper airway**
- Fluticasone nasal spray, 1 spray each nostril daily on a schedule (not as needed), with correct technique.
- Continue ipratropium nasal spray as needed for rhinorrhea and loratadine as needed. Saline nasal rinses.

**Diagnostics ordered today**
- Modified barium swallow (videofluoroscopic swallow study) with speech-language pathology evaluation, for aspiration assessment. Bedside 3-oz water swallow screen today [confirm].
- Sputum Gram stain and bacterial culture, AFB smear/culture, fungal culture (early-morning expectorated sample; induced if unable).
- Spirometry pre/post bronchodilator. Feasibility may be limited by age and hearing; a clear response to the inhaler trial would be accepted as supportive evidence.
- Consider magnesium level and CBC with differential at the next blood draw.

**Pulmonary nodule and other incidental findings**
- CT chest without contrast ordered for about 02/07/2023 (12 months), per the radiology/Fleischner recommendation.
- To discuss with family: at age 93 the goal of surveillance is to detect meaningful change. Any further work-up would be decided with the patient and her designated family decision-maker, in line with her goals of care.
- Renal mass (1.3 cm) and colon cancer surveillance: stable, no change in plan.

### Follow-up and escalation

- **2 weeks:** phone check with family (tolerance, inhaler technique, sputum collected, swallow study scheduled).
- **4–6 weeks:** clinic visit with results; reassess cough frequency, severity and night-time symptoms.
- **If improved:** continue the effective agent, withdraw the others one at a time, and step the PPI and inhaler down to the lowest effective dose.
- **Refer to Pulmonology if:** no improvement after 6–8 weeks of optimized therapy; spirometry is abnormal; sputum grows Pseudomonas or non-tuberculous mycobacteria; or bronchiectasis symptoms progress (daily sputum, recurrent infections).
- **ENT/laryngoscopy** if hoarseness or upper airway symptoms dominate.
- **GI referral** if reflux symptoms persist on twice-daily PPI or dysphagia is found.
- **If the swallow study shows aspiration:** speech-language pathology diet/swallow strategies, oral hygiene, medication review.
- **Truly refractory cough after the above:** consider cautious neuromodulator titration (she takes gabapentin 100 mg at bedtime only) and speech-therapy cough suppression techniques.
- **Urgent review / ED:** hemoptysis, fever or chills, purulent sputum, new or worsening shortness of breath, chest pain, SpO2 below 92%, choking with meals, weight loss, confusion, or palpitations after starting the inhaler.

Plan reviewed with patient and daughter (translation by family) [confirm at visit].

Dr. Helen Wright, Geriatric Medicine