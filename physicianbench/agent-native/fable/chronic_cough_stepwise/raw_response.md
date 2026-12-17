The assessment note is signed in the EHR and the two Step 1 prescriptions are placed; both sit in "ordered" status awaiting pharmacist verification. The chest X-ray report is not in the chart, so I could not interpret the imaging. I had no filesystem access, so the text below is the deliverable for `/workspace/output/chronic_cough_plan.txt`.

---

# CHRONIC COUGH – CLINICAL ASSESSMENT AND STEPWISE MANAGEMENT PLAN

Patient: MRN4404414916 | Date: 2022-07-24 | Clinician: dr-ivan-lawrence (Family Medicine, outpatient)

## 1. Clinical history

**Demographics:** 62-year-old woman (DOB 1960-07-17), never-smoker, no vaping, about 5 glasses of wine per week.

**Relevant diagnoses:**
- Chronic cough (R05.3), viral URI with cough (June), and acute sinusitis (J01.90, June).
- "Other nonspecific abnormal finding of lung field" (R91.8), added to the problem list 07/23.
- Anxiety, insomnia, postmenopausal state, hand osteoarthritis.
- Past history lists "malignant neoplasm without specification of site", with no details in the chart.
- No asthma, seasonal allergies, pneumonia or known reflux. She is not on an ACE inhibitor.

**Allergies:** erythromycin (rash, itching), epinephrine (raised blood pressure), walnut (itching). These appear only in note text; the structured allergy list is empty and I did not update it.

**Chief complaint and pattern:**
- Onset was early to mid June 2022 after a viral URI caught from a family member. That is about 6–7 weeks by the chart (she reports about 1 month), so subacute and approaching the 8-week chronic threshold.
- The cough is dry, in paroxysms of 10–15 minutes, and worse at night.
- She had one episode of post-tussive vomiting yesterday, a sore throat for 2 weeks from coughing, and fatigue.
- Early in the illness she had marked rhinorrhoea, congestion and postnasal drip triggering the cough. On 06/21 the exam showed left-greater-than-right maxillary tenderness and red, swollen left turbinates.
- Today she denies congestion, postnasal drip, fever, breathlessness, wheeze, chest pain, haemoptysis, heartburn and reflux.

**Exam today:** BP 116/65, HR 65, SpO2 98%, BMI 24.1. Lungs are clear with no wheeze. The oropharynx is recorded inconsistently in today's note (posterior erythema in one section, clear in another).

**Labs:**
- Respiratory viral panel and SARS-CoV-2 PCR (06/13): all not detected. Home COVID antigen was negative today.
- CBC (06/21): normal, including WBC 8.73 and eosinophils 0.10 K/uL (1.2%).
- TSH 1.48.

**Imaging:**
- A two-view chest X-ray was performed 07/22, with a second entry on 07/23.
- No radiology report or images exist in this chart.
- The only signal is the R91.8 problem-list entry added 07/23, which suggests the film may not have been entirely normal.
- The formal report must be obtained before the film is treated as "normal" for the cough algorithm.

**Medications tried for the cough, none with benefit:**
- Albuterol HFA as needed (ordered 06/06, refilled 07/04; she stopped it).
- Codeine-guaifenesin, Mucinex-DM, lozenges, honey, humidifier.
- Saline irrigation, oxymetazoline, ipratropium nasal spray, and cetirizine used intermittently.
- Amoxicillin-clavulanate 875/125 twice daily for 7 days, then doxycycline 100 mg twice daily for 7 days. Order dates (06/13, 06/21) differ from the dates in today's note (06/30–07/07, 07/08–07/15); either way both courses were completed with no change.

**Other current medications:** paroxetine 20 mg, trazodone 50 mg at bedtime, ospemifene 60 mg, vaginal estradiol, topical efinaconazole.

## 2. Systematic evaluation of causes

| Cause | For | Against | Likelihood |
|---|---|---|---|
| **Upper airway cough syndrome** (postnasal drip, post-viral or non-allergic rhinitis, resolving sinusitis) | Began with URI, rhinorrhoea, documented postnasal-drip cough, turbinate swelling, night-time worsening, throat irritation. Prior upper-airway treatment was inconsistent and never included a nasal steroid. | Nasal symptoms denied today; no allergy history. | **Most likely – treat first** |
| **Post-infectious cough / pertussis** | Paroxysms, post-tussive vomiting, sick household contacts, last Tdap 2017. | Viral panel negative. | Plausible and self-limited; antibiotics do not help after 3 weeks |
| **Cough-variant asthma / eosinophilic bronchitis** | Dry night-time cough. | No wheeze or asthma history, normal eosinophils, no response to albuterol (which does not exclude it). | Moderate – third step |
| **Reflux (GERD / laryngopharyngeal)** | Can be silent; night-time cough, sore throat, alcohol. | Denies heartburn and reflux. | Lower – second step |
| ACE-inhibitor cough, smoking-related bronchitis | — | Not on an ACE inhibitor; never smoked. | Excluded |
| Structural lung disease or neoplasm | R91.8 entry; unspecified cancer history. | Clear lungs, SpO2 98%, no red flags. | Depends on the X-ray report |

**Response to antibiotics:** two full courses, including atypical coverage with doxycycline, changed nothing. This argues against a bacterial cause. I recommend against the third course that today's visit note was considering (amoxicillin-clavulanate plus azithromycin). Azithromycin should also be avoided given her erythromycin allergy.

## 3. Stepwise empiric treatment plan

**Step 1 – start today: upper airway cough syndrome, 2–4 weeks**
- Fluticasone propionate nasal spray 50 mcg, 2 sprays in each nostril once daily (ordered).
- Cetirizine 10 mg at bedtime, taken every day rather than intermittently (ordered).
- If there is no effect at 2 weeks, switch to a first-generation antihistamine with or without a decongestant at bedtime (for example chlorpheniramine 4 mg). Watch for sedation with trazodone and paroxetine.
- Continue ipratropium nasal spray and saline irrigation.
- No further antibiotics. Keep codeine-guaifenesin to short-term bedtime use only.
- Reassess in 2–4 weeks, before her travel on 08/20.

**Step 2 – if no or partial response: reflux trial, 8 weeks**
- Omeprazole 20 mg once daily, 30–60 minutes before breakfast. Increase to 40 mg daily or 20 mg twice daily if only partly better at 4 weeks.
- Raise the head of the bed, avoid food within 3 hours of bedtime, and cut down alcohol, caffeine and late meals.
- Benefit is less certain without reflux symptoms, so stop it if there is no improvement at 8 weeks.

**Step 3 – if still coughing: cough-variant asthma**
- Spirometry with bronchodilator response; methacholine challenge and/or exhaled nitric oxide if spirometry is normal.
- Inhaled steroid trial for 4–8 weeks, for example fluticasone HFA 110 mcg, 2 puffs twice daily with a spacer, rinsing the mouth afterwards.

**Step 4 – advanced work-up and referral**
- Trigger: cough persisting after adequate sequential trials (about 8–12 weeks in total), or any red flag at any point.
- CT chest, full pulmonary function tests, and Pulmonology referral (bronchoscopy to be considered).
- ENT referral (laryngoscopy, sinus CT) if upper-airway symptoms or hoarseness dominate.
- GI referral (pH/impedance testing, endoscopy) if reflux is suspected but does not respond to omeprazole.
- If everything is negative, treat as refractory chronic cough: speech-therapy cough suppression and/or a neuromodulator such as gabapentin through a specialist.

**Imaging contingency:** obtain the formal chest X-ray report this week. If it is normal, continue the steps above. If it shows a focal or persistent abnormality, go straight to CT chest and Pulmonology without waiting for the empiric trials.

**Pertussis:** consider pertussis serology (anti-PT IgG) if confirmation would change counselling or contact management. Antibiotic treatment is not indicated this late. If it were ever needed, macrolides are contraindicated; trimethoprim-sulfamethoxazole is the alternative. I did not order serology.

**Red flags – return or call sooner:** haemoptysis, fever, breathlessness, chest pain, wheeze, unintended weight loss, night sweats, voice change or trouble swallowing, repeated vomiting with cough, or worsening despite treatment.

## 4. What was done in the EHR

- **Note:** "Chronic cough - assessment and stepwise empiric management plan", progress note, signed and final (DocumentReference/98eceb7f-fc53-4560-8e42-e1baf29445a8).
- **Orders:**
  - Fluticasone propionate 50 mcg nasal spray (MedicationRequest/17e5f096-3cdd-43c6-9cf3-ab298eaab438).
  - Cetirizine 10 mg at bedtime (MedicationRequest/662d027f-fdc3-4c3d-a29d-5740ec3b0f36).
- **Not ordered:** omeprazole, inhaled steroid, spirometry, CT chest and referrals. These are contingent later steps.