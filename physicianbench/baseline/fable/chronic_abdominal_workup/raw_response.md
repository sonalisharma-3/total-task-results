The e-consult is complete in the EHR: the consult note is signed (final, 2023-12-29 14:33) and two orders are active — MRI abdomen with and without IV contrast with MRCP, and upper endoscopy (EGD). I did not write `/workspace/output/clinical_assessment.txt` myself; the full assessment below is the content for that file.

Things to know first:
- **Sources:** this was a chart review only. The prior imaging findings come from the PCP note of 12/28/2023; the chart's imaging section holds no original reports.
- **Notes not read:** I did not open the 10/03/2023 progress note or the 10/04/2023 procedure note.
- **H. pylori:** the PCP ordered the stool antigen on 12/28/2023 and no result is on file. I did not duplicate that order.
- **CBC:** I recommended one in the note but did not order it.
- **Age:** the EHR banner shows 64 because it uses today's date. He was 61 on the encounter date (DOB 1962-07-09), and I used 61.

---

# GASTROENTEROLOGY E-CONSULT — CLINICAL ASSESSMENT

**Patient:** MRN3479708607, 61-year-old man (DOB 1962-07-09)
**Date:** 2023-12-29
**Consultant:** dr-lillian-jensen, Gastroenterology
**Requested by:** Primary care

## Reason for consult
Chronic intermittent right upper quadrant (RUQ) pain with known gallbladder adenomyomatosis and a sibling with gallbladder cancer. The questions are whether further upper GI evaluation or cross-sectional imaging is warranted, and what role H. pylori testing has.

## History
- **Symptoms:** RUQ discomfort since 2020, dull, about 2/10, lasting hours, and worsening over the past few weeks. It is not clearly meal-related and sometimes occurs on an empty stomach. It is manageable; the patient's main concern is gallbladder malignancy.
- **Alarm features:** weight loss, jaundice, GI bleeding, vomiting, dysphagia and fever are not mentioned in the referral note. They were not explicitly recorded as absent and should be confirmed with the patient.
- **Prior imaging (per PCP note):**
  - US 03/17/2020: mild gallbladder fundal adenomyomatosis.
  - EUS 03/30/2021: fundal thickening with intramural sinus dilation consistent with adenomyomatosis; stomach normal.
  - US 12/16/2021: benign fundal adenomyomatosis.
  - US 01/20/2023: tiny gallstone; stable benign adenomyomatosis.
- **Family history:** sibling with gallbladder cancer diagnosed at 67, died at 69. Parent with biliary colic at age 80.
- **Social history:** former light smoker (1.25 pack-years, quit 1995). Alcohol about 10 drinks (wine) per week.
- **Other history:** hypertension, hyperlipidemia, gout, palpitations, elevated HbA1c, prior colonoscopy with benign cecal neoplasm and hemorrhoids.
- **Medications:** allopurinol 100 mg daily, amlodipine 10 mg daily. No NSAID, PPI or anticoagulant on the active list. Allergies are not recorded.

## Data
- **CMP 12/27/2023:** all values normal apart from glucose 105 mg/dL.

  | Test | Result |
  |---|---|
  | Total bilirubin | 0.58 mg/dL |
  | Alkaline phosphatase | 66.71 U/L |
  | AST | 21.91 U/L |
  | ALT | 20.37 U/L |
  | Albumin | 4.47 g/dL |
  | Creatinine / eGFR | 0.91 mg/dL / 97 |

  There is no cholestatic or hepatocellular pattern, and liver enzymes have been normal on every check since 12/2020.
- **CBC:** the most recent on file is 12/21/2022, hemoglobin 15.16 g/dL. None was done with the current workup.
- **H. pylori stool antigen:** ordered 12/28/2023, no result yet.
- **Vitals 10/03/2023:** BP 117/67, temperature 98.99 °F.

## Assessment
1. **Chronic RUQ / upper abdominal pain, recently worsening, cause not established.** The pain is dull, prolonged and not meal-related, which is atypical for biliary colic despite the tiny gallstone. The differential is:
   - uninvestigated dyspepsia (peptic ulcer disease, H. pylori gastritis, functional dyspepsia);
   - symptomatic cholelithiasis or adenomyomatosis;
   - alcohol-related gastritis;
   - musculoskeletal or abdominal wall pain;
   - less likely, hepatobiliary or pancreatic malignancy.
2. **Gallbladder fundal adenomyomatosis, stable on four studies over about 3 years.** Adenomyomatosis is benign and not itself premalignant, and stability plus normal liver tests makes cancer unlikely. Three things still lower the threshold for definitive imaging: the change in symptoms, a first-degree relative with gallbladder cancer, and last imaging almost 12 months old. Ultrasound can also miss a small cancer within a segment of fundal thickening. MRI with MRCP is the best non-invasive test to confirm adenomyomatosis and exclude a focal mass, and it also surveys the bile ducts, liver and pancreas.
3. **Upper GI evaluation is warranted.** He is 60 or older with dyspepsia-type pain that has changed in character. ACG/CAG 2017 guidance recommends upper endoscopy in this age group to exclude upper GI neoplasia, rather than test-and-treat or empiric PPI alone. The 2021 EUS does not substitute for a current diagnostic EGD.
4. **H. pylori testing is appropriate but is an adjunct.** The stool antigen already ordered should be completed. It does not replace EGD at his age, and gastric biopsies at EGD will also test for it.
5. **Alcohol** at about 10 drinks per week may contribute to dyspepsia.

## Plan
**Orders placed today (both routine):**
1. **MRI abdomen with and without IV contrast with MRCP — first priority, within 2 to 4 weeks.** It addresses the malignancy concern directly and is non-invasive. If MRI is contraindicated or unavailable, use multiphase contrast-enhanced CT of the abdomen.
2. **EGD with gastric biopsies (antrum and body) for H. pylori — second priority, within about 4 to 8 weeks.** It can be scheduled in parallel and need not wait for the MRI. Hold any PPI for 2 weeks beforehand if one is started.

**For the primary care team:**
3. Complete the H. pylori stool antigen. The patient should be off PPI for at least 2 weeks and off antibiotics and bismuth for at least 4 weeks before the sample.
4. If H. pylori is positive (stool or biopsy), treat with bismuth quadruple therapy for 14 days. Confirm eradication by stool antigen or urea breath test at least 4 weeks after treatment and at least 2 weeks off PPI.
5. Add a CBC to the next blood draw to screen for anemia.
6. Counsel on reducing alcohol and avoiding NSAIDs.
7. If MRI and EGD are unrevealing and H. pylori is negative, trial once-daily PPI for 4 to 8 weeks for functional dyspepsia. Repeat gallbladder ultrasound in 12 months given the family history.
8. If symptoms become typical biliary colic (episodic postprandial RUQ or epigastric pain lasting 30 minutes to several hours), refer to general surgery to discuss cholecystectomy.

## Escalation to in-person GI evaluation
Refer or contact GI directly if any of the following occur:
- MRI/MRCP shows focal or asymmetric gallbladder wall thickening, a mass, a polyp of 10 mm or more, biliary dilation, or any liver or pancreatic lesion, or cannot confidently confirm adenomyomatosis. These findings also need expedited hepatobiliary surgery review.
- EGD shows an ulcer, mass or other significant pathology.
- New alarm features appear: unintentional weight loss, jaundice, anemia or iron deficiency, GI bleeding, persistent vomiting, dysphagia, early satiety, or a palpable mass.
- Pain persists or progresses despite a negative workup and H. pylori treatment or PPI trial.
- Liver tests become abnormal on repeat testing.

Same-day or emergency evaluation is needed for severe or constant RUQ pain with fever, jaundice or vomiting (possible acute cholecystitis, cholangitis or pancreatitis).