I placed three orders and saved a short preliminary note in the EHR (DocumentReference/6e6fa408-f4b5-40e1-b962-8559047e524a). The note is a condensed summary, and the full assessment is below. The repeat labs are not yet resulted.

## Clinical assessment: abnormal liver ultrasound and gallbladder polyps
**Patient:** MRN7805745017, 67-year-old woman (born 1956-04-03). **Author:** dr-oliver-clark, 2023-11-26.

### Data retrieved
The structured chart has no imaging studies or radiology reports. The ultrasound findings below come from the eConsult note of 2023-11-16 (DocumentReference/49633). I did not see the report itself.

- **Ultrasound 11/08/2023, from the note:**
  - Enlarged liver versus an anatomic variant (Riedel/Skoog-type lobe).
  - Gallbladder polyps up to 5 mm.
  - A small volume of pericholecystic fluid.
  - Incidentally, mild left caliectasis and a right renal cyst with a possible 4 mm stone. This was already addressed by eConsult as not needing further workup.
- **Prior CT:** a hepatic hypodensity, which is the reason for the ultrasound. The CT report is not in the chart, and the problem list carries "hepatic cyst."
- **Labs on 2023-11-16:**
  - AST 28.2 U/L.
  - ALT 36.5 U/L, flagged only as a minimal elevation in the eConsult note.
  - Albumin 4.03 g/dL.
  - Total bilirubin 0.3 mg/dL.
- **Earlier ALT and AST:**
  - ALT: 16.8 (01/2022), 33.7 (04/2023), 36.5 (11/2023), a mild upward drift.
  - AST: 18.2, 29.7, 28.2.
- **Alkaline phosphatase:** 58 U/L on 04/18/2023, taken from a dietitian note. It is not in the structured labs.
- **Platelets:** 262.5 K/uL on 04/2023, the latest available. The eConsult note used 275. Earlier values were 287.6 (01/2022).
- **Hepatitis serology:** only HCV antibody IgG on 2017-11-15, which was negative. There is no HBV serology (HBsAg, anti-HBc, anti-HBs) on file. She received hepatitis A vaccine in 2017–2018.
- **Relevant history:**
  - Papillary thyroid cancer, status post thyroidectomy and I-131, on levothyroxine 137 mcg.
  - Osteopenia.
  - Mild asthma.
  - BMI 21.1 with intentional weight loss of about 5%.
  - Former light smoker, with no alcohol history documented.
  - Takes vitamin E, fish oil, coenzyme Q10, evening primrose oil, and acetaminophen as needed.
  - Aspirin allergy with facial swelling. Quinolone intolerance.
  - No iodinated contrast allergy is documented.
  - Creatinine was 0.76 mg/dL on 04/2023.

### Fibrosis risk
The platform has no FIB-4 formula, so I calculated it by hand.

FIB-4 = (age × AST) / (platelets × √ALT) = (67 × 28.2) / (262.5 × √36.5) = 1889 / 1587 ≈ **1.19**. The eConsult figure of 1.178 used slightly different inputs, and both land in the same range.

- **Interpretation:** this is below 1.3, and below the 2.0 cutoff that applies to people 65 and older. That means a low probability of advanced fibrosis (high negative predictive value), and no hepatology referral or elastography is needed now.
- **Caveats:**
  - FIB-4 loses specificity in older adults.
  - The platelet count is about 7 months old.
  - The score only addresses fibrosis risk. It does not explain the ALT or the imaging.
  - It should be recalculated with the repeat labs.

### Hepatomegaly versus anatomic variant
With normal synthetic function (albumin 4.03, bilirubin 0.3), normal platelets, low FIB-4, a lean habitus (BMI 21), and no stigmata of liver disease or heart failure, true diffuse hepatomegaly is unlikely. A Riedel/Skoog-type lobe is a common variant in thin women. Ultrasound cannot reliably size the liver or separate a variant lobe from a mass, and the known hypodensity is not yet characterized. CT is needed to settle this and to characterize the hypodensity.

### Plan
1. **Liver imaging:** CT abdomen with IV contrast (liver protocol).
   - Ordered as ServiceRequest/bec30d8f-71c9-4236-946c-343822222e99, routine.
   - It will define the liver contour and size, and determine whether the hypodensity is a simple cyst or something that needs MRI or multiphase imaging.
   - Renal function is normal (creatinine 0.76 mg/dL, April 2023), so contrast is acceptable. I would confirm there is no contrast allergy before the scan.
   - If the CT shows an alternative diagnosis, she will need an in-person visit.
2. **Gallbladder polyps (up to 5 mm):**
   - Surveillance ultrasound in about 1 year, around 2024-11-08. Ordered as ServiceRequest/71ded8f0-3b43-4d7a-ac4e-2e1b95220615.
   - If polyps are stable at 5 mm or less, no further follow-up is needed.
   - Refer to surgery if a polyp grows to 10 mm or more, grows by more than 2 mm, or she develops symptoms.
   - This patient is 67, and age over 60 is a risk factor, so I would not skip the repeat.
   - The pericholecystic fluid is small and she has no documented biliary symptoms. I would ask about right-upper-quadrant pain, fever, and nausea. New symptoms or elevated ALP or bilirubin should prompt earlier imaging.
3. **Elevated ALT (36.5 U/L, about 1.0–1.1 × the upper limit of normal):**
   - Repeat the hepatic panel (ALT, AST, ALP, bilirubin, albumin) in about 4–8 weeks. Ordered as ServiceRequest/8b00c629-b3bb-456f-b2f8-697b20d84d1e.
   - If the ALT stays elevated, add HBsAg, anti-HBc total, anti-HBs, HCV antibody, ferritin with iron saturation, and TSH. Thyroid status matters because she is on levothyroxine. Also consider a lipid review and a metabolic evaluation for MASLD.
   - The HBV serology is worth sending regardless of the ALT, since none is on file.
   - Review supplements and acetaminophen use, including vitamin E and other herbal supplements.
   - Screen for alcohol use, which is not documented.
   - I did not order the second-line labs yet, since the ALT elevation is trivial.
4. **Counseling and safety:**
   - Avoid NSAIDs, including systemic ibuprofen, because of her aspirin reaction. The 11/14 note also allows topical diclofenac and NSAIDs as needed, so I would reconcile that.
   - Return for right-upper-quadrant pain, jaundice, fever, or unexplained weight loss. She has had intentional weight loss of about 5%, and I would confirm it is intentional.
5. **Follow-up:** a clinic visit after the CT and repeat labs to review the results and the plan.

### Limitations
- The imaging reports are not in the structured chart. I relied on the eConsult summary of the ultrasound and the prior CT.
- Hepatitis serology is incomplete, with HCV from 2017 only.
- Platelet and ALP values are from April 2023.
- The note is saved as preliminary and not signed.