# GI Clinical Assessment: RUQ Pain, Gallbladder Adenomyomatosis, Family History of Gallbladder Cancer
Patient MRN3479708607, 61-year-old male. Date 2023-12-29. Author: Gastroenterology (Dr. Lillian Jensen). This is a chart-based e-consult. I did not examine the patient.

Documented in the EHR as DocumentReference/ff3816bc-21c8-4bce-862c-e1fd1ad712be. It is saved as a preliminary note and still needs signing. The note is a condensed version of this assessment.

## Clinical history
- **Symptoms:** Intermittent dull RUQ pain since 2020, about 2/10, lasting hours. It is not clearly meal-related and sometimes occurs fasting. It has worsened over the past few weeks. The patient's main worry is gallbladder cancer.
- **Prior imaging:** Radiology reports are not in the chart; this comes from the 12/28/2023 PCP note.
  - US 3/2020: mild fundal adenomyomatosis.
  - EUS 3/2021: fundal wall thickening with intramural sinus dilation, consistent with adenomyomatosis. The stomach was normal.
  - US 12/2021: benign fundal adenomyomatosis.
  - US 1/2023: tiny gallstone, with adenomyomatosis stable.
- **Family history:** A sibling had gallbladder cancer (diagnosed at 67, died at 69). A parent had biliary colic at 80.
- **Social history:** About 10 glasses of wine per week. Former smoker (1.25 pack-years, quit 1995).
- **Other history:** Hypertension, hyperlipidemia, gout on allopurinol, and palpitations. The 10/2023 Zio monitor was benign. The echo showed a 4.3 cm ascending aorta. No drug allergies are documented, which is not the same as no known allergies.
- **Labs 12/27/2023:**

  | Test | Result |
  |---|---|
  | ALP | 66.7 U/L |
  | AST | 21.9 U/L |
  | ALT | 20.4 U/L |
  | Total bilirubin | 0.58 mg/dL |
  | Albumin | 4.47 g/dL |
  | Creatinine | 0.91 mg/dL (eGFR 97) |
  | Calcium | 9.43 mg/dL |
  | Glucose | 105 mg/dL |

  - There is no cholestatic or hepatocellular pattern.
  - The last CBC was 12/2022 (Hgb 15.2, platelets 205). It is a year old.
- **Not documented:** Weight trend (only a single 168 lb weight on the 10/2023 echo), anorexia, GI bleeding, dysphagia, vomiting, NSAID use. No H. pylori test is on record.

## Assessment
1. **Chronic RUQ pain with recent worsening.** The character is atypical for biliary colic, because it is dull, prolonged and not meal-related. Possible causes include:
   - the gallbladder (adenomyomatosis or the small stone);
   - upper GI causes such as gastritis, peptic ulcer, H. pylori or alcohol-related gastropathy;
   - less likely, a biliary or hepatic cause.
2. **Fundal adenomyomatosis, stable for about 3 years, with a tiny gallstone.** Adenomyomatosis is benign, but it can be hard to distinguish from early gallbladder cancer. Gallstones are the main risk factor for gallbladder cancer.
3. **A first-degree relative with gallbladder cancer.** This raises the patient's risk. Malignancy is low probability given the stability and the normal labs. It is not excluded, because the symptoms have changed and the last study is 11 months old. Ultrasound has limited sensitivity for fundal wall changes.
4. **Normal liver tests.** These are reassuring but do not exclude early gallbladder cancer.
5. **Alcohol at about 10 drinks per week.** This is above low-risk limits and is a possible contributor to the symptoms.

## Diagnostic recommendations

**Priority 1, urgent (within 2–4 weeks): MRI abdomen with and without contrast plus MRCP.**
- This is the best test to characterize the gallbladder wall and fundus.
- It looks for focal thickening, a mass, a polyp, intramural cysts (Rokitansky-Aschoff sinuses) and the "pearl necklace" sign.
- It also looks for lymphadenopathy, liver invasion and bile duct disease.
- Contrast CT is the fallback if MRI is unavailable or contraindicated.

**Priority 2, routine (within 4–8 weeks): EGD with gastric biopsies.**
- Indications: persistent and worsening upper abdominal pain at age 61, regular alcohol use, and no endoscopic evaluation of the stomach on record. The 2021 EUS found a normal stomach, but this is a new symptom trajectory.
- Take a biopsy set with the updated Sydney protocol for H. pylori, gastritis and intestinal metaplasia.
- Document duodenal findings.
- Review NSAID use.

**Priority 3: H. pylori stool antigen test.**
- It is non-invasive and treatable, so it is justified.
- The patient must be off PPIs for 2 weeks and off antibiotics and bismuth for 4 weeks before the sample is collected.
- If positive, treat with a guideline regimen and confirm eradication at least 4 weeks after therapy.
- If the EGD occurs first with biopsies, the stool test can be omitted or used as a cross-check.

**Supporting steps:**
- Repeat CBC and lipase.
- Hepatic panel with the MRI.
- Record weight and weight trend.
- Counsel on alcohol reduction.
- I am not ordering CA 19-9 routinely. It has poor specificity, and it is only useful if the MRI is suspicious.
- No cholecystectomy decision now. Revisit after the MRI. A stone with stable adenomyomatosis and atypical pain does not by itself require surgery.

## Orders placed (all active)
| Order | Priority | Reference |
|---|---|---|
| H. pylori stool antigen (LOINC 17780-8) | Routine | ServiceRequest/642ba1f4-0b84-473f-8586-47f92fc37334 |
| MRI abdomen with and without contrast with MRCP | Urgent | ServiceRequest/35196664-753c-4112-b616-7253074ec6f6 |
| EGD with gastric biopsies | Routine | ServiceRequest/399567e1-dfb9-4df1-b794-44a2f89cb5ba |

I did not order the repeat CBC or lipase, so they still need to be ordered. The MRI and EGD orders are free-text custom orders, because there was no catalogue code. They are not linked to an encounter, because none is open.

## Escalation criteria
Convert to an in-person GI visit and expedite the workup if any of the following occur.

**Clinical**
- Jaundice, dark urine or pale stools.
- Fever or rigors, or severe or colicky post-prandial pain.
- Weight loss, anorexia or early satiety.
- Melena, hematemesis, anemia, dysphagia or persistent vomiting.
- Progressive pain despite the plan.

**Laboratory**
- Rising ALP, GGT or bilirubin.
- New anemia or elevated lipase.

**MRI findings**
- Gallbladder wall thickening or a focal mass.
- A polyp of 10 mm or larger or a growing polyp.
- Loss of wall layers or liver invasion.
- Lymphadenopathy or a bile duct abnormality.
- For any of these, add EUS (with FNA if indicated) and refer to hepatopancreatobiliary surgery.

**EGD or H. pylori**
- Ulcer, mass, or high-risk histology.
- H. pylori treatment failure.
- Persistent symptoms with a negative workup, which calls for a GI clinic visit.

## Follow-up
- Review the results of all three tests when available.
- If the MRI is benign and the EGD is negative, I would consider the pain functional or alcohol-related. Counsel on alcohol, and see the patient in clinic if symptoms persist.
- If the adenomyomatosis is stable, surveil with ultrasound or MRI about every 6–12 months for 1–2 years, given the family history.
- Because of the family history, review the sibling's gallbladder cancer diagnosis and consider genetic counseling if there is a wider pattern of cancers.
- The patient has not seen primary care since 11/2022. Advise a PCP visit.
- Incidental finding: a 4.3 cm ascending aorta is already being followed by cardiology. No GI action is needed. If cross-sectional imaging is done, request that the radiologist comment on aortic size.