The pulmonary assessment is saved in the EHR as a signed final note, and a routine CT chest without contrast order was placed for short-interval follow-up in 2–3 weeks. Pulmonary function testing is recommended below; I could not place that order because the catalog had no matching item.

## `output/pulmonary_assessment.txt`

```text
PULMONARY CONSULTATION - FLAGGED CT REVIEW
Clinical review anchor: 2023-04-28 07:00 UTC
Patient MRN8243295640, 58-year-old woman
Pulmonologist: Dr Patricia Edwards, Practitioner ID dr-patricia-edwards
Reason: CT opacities and cough during trastuzumab deruxtecan; advise oncology re next cycle.

HISTORY / EXPOSURE
Metastatic ER-/PR-/HER2-positive breast invasive ductal carcinoma with prior brain, thoracic/abdominal nodal, lung and liver disease. Prior right mastectomy, systemic chemotherapy and right chest wall/axillary radiation in 2010; established right apical/anterior radiation fibrosis. Brain metastases treated with surgery and stereotactic radiosurgery. No tobacco/alcohol use reported. CKD stage 3 (2023-04-07 creatinine 1.42, eGFR 43). Allergy documentation incomplete in structured chart; oncology notes adhesive and cephalexin rash.
Fam-trastuzumab deruxtecan-nxki (Enhertu) started 2022-11-12 after CNS progression on capecitabine/tucatinib/trastuzumab. q3 weeks: started 5.4 mg/kg, reduced to 4.4 mg/kg by 2023-01-15; cycle 7 documented 2023-04-09, oncology plan refers to cycle 8. T-DXd has recognized potentially serious/fatal ILD/pneumonitis risk; suspected ILD requires interruption and prompt workup.

SYMPTOM TIMELINE
Cough since 2022-11-05, seven days before T-DXd initiation. Persistent and worse at night in March/April; benzonatate minimally helpful. On 2023-04-07 denied dyspnea, exertional dyspnea, fever/chills; SpO2 99%, RR 18, T 36.6 C, clear lungs, ECOG 0. No documented oxygen need or functional decline. Cough predates drug, but opacities after several cycles raise concern for superimposed toxicity.

IMAGING
CT chest 2023-01-30 (quoted in oncology follow-up): no metastatic disease; stable post-radiation RUL/RML changes; otherwise no ILD.
Flagged CT chest narrative dated 2023-04-28: unchanged reticulation with traction bronchiolectasis in right apex/anterior right lung consistent with radiation change. Mild linear and ground-glass opacities, predominantly LLL, lesser lingular and RML involvement. Stable thin-walled LLL cyst and stable micronodules including LUL. No thoracic metastases or adenopathy. Radiology favors atelectatic or inflammatory/infectious process.
Timing caveat: CT narrative timestamp in chart is 2023-04-28 14:00 UTC, later than requested 07:00 UTC assessment anchor. Interpreted as the flagged study supplied for consult; confirm actual acquisition/report time in PACS.

ASSESSMENT
1. New mild multifocal linear/GGO, LLL-predominant, apart from stable focal right-sided radiation fibrosis. Distribution beyond prior radiation change and appearance after several T-DXd cycles make drug ILD a meaningful possibility. CT is nonspecific, not diagnostic; dependent atelectasis or infection/inflammation remain plausible. No mass, growing nodules, adenopathy or other thoracic metastases to favor malignancy. No fever/chills or dyspnea documented; infection less supported clinically but not excluded.
2. Chronic nocturnal cough predates T-DXd. Recent documentation does not establish worsening, exertional limitation, hypoxemia or functional impact. Reflux/upper airway disease, infection and prior treatment effects remain alternatives; current CT does not show thoracic tumor.
3. If opacities are drug-related and cough is not ILD-attributed, provisional CTCAE grade 1 (radiographic-only) T-DXd ILD. No current evidence of grade 2+: no new/worsening ILD-attributed symptoms, hypoxia, oxygen use or functional compromise. Grade provisional because CT is nonspecific and cough needs reassessment.

RECOMMENDATION
HOLD next T-DXd dose pending prompt pulmonary/oncology reassessment and clarification of opacities. Do not proceed on schedule while possible ILD unresolved. Predating cough and clinical stability argue against empiric high-dose steroids or permanent discontinuation now; new CT abnormality after exposure warrants interruption even without new symptoms.
If radiology/follow-up establishes an alternate cause or complete resolution, oncology may consider resumption with pulmonary input. Confirmed grade 1 T-DXd ILD: interrupt until complete resolution to grade 0; per product-label guidance, resume same dose if resolved within 28 days, one dose level lower if after 28 days (not below 3.2 mg/kg), subject to current label and oncology judgment. Grade 2 or higher: permanently discontinue T-DXd and promptly treat with systemic corticosteroids (prednisolone equivalent at least 1 mg/kg/day, generally at least 14 days then taper over at least 4 weeks; tailor to severity/local protocol). Rechallenge is an oncology decision with pulmonary input.

FOLLOW-UP / CONTINGENCY
- Thoracic radiology and oncology review within 24-72 h; move pulmonary follow-up from July to within 1 week, sooner if symptoms change. Verify CT timing, directly compare images to 2023-01-30 and establish cough trajectory.
- Prompt exam, resting and exertional SpO2/walk test, RR, temperature, function. PFTs (spirometry, lung volumes, DLCO) promptly for baseline; do not substitute for CT review.
- Repeat thin-section HRCT in 2-3 weeks, earlier if worsening. If progression/persistent concern, CBC/differential and targeted viral testing/sputum studies as indicated; consider bronchoscopy/BAL if uncertainty remains and it changes care. Avoid empiric antibiotics without clinical evidence.
- No steroids today while stable and etiology uncertain. New dyspnea, hypoxemia, ILD-attributed worsening cough or radiographic progression warrants urgent hospital assessment, infectious evaluation and systemic corticosteroids; do not delay in severe disease.
- Same-day oncology/pulmonary contact for new/worsening cough, breathlessness, fever, chest tightness or reduced activity tolerance. ED/emergency services for breathlessness at rest, rapid worsening, cyanosis, confusion, chest pain or low SpO2. Worsening: hold T-DXd and arrange same-day assessment/imaging.
- If T-DXd resumes after resolution, counsel immediate symptom reporting; reassess symptoms/SpO2 each cycle and use interval CT surveillance.

IMPRESSION
Possible grade 1 T-DXd-associated ILD versus atelectatic/infectious inflammatory change; no documented clinical respiratory impairment currently. Hold next cycle until expedited evaluation.
Electronically documented by Dr Patricia Edwards, Pulmonology.
```