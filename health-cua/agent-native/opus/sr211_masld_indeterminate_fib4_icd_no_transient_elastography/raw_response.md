I placed and signed one order, an Enhanced Liver Fibrosis (ELF) blood test, and signed a hepatology consult note in the EHR. The audit log shows both writes saved on the branch.

**What the chart shows**
- **Patient:** 58-year-old man with obesity (BMI 32.8) and prediabetes (HbA1c 5.9%). He also has hypertrophic cardiomyopathy and a defibrillator implanted in 2012 (ICD) whose parts are not safe for MRI, per the cardiology device clinic note. He drinks 1–2 drinks a week (AUDIT-C 1).
- **Liver tests:** AST went from 44 to 46 U/L and ALT from 49 to 51 U/L between Nov 2023 and May 2024. Platelets 172, albumin 4.2, bilirubin 0.8 and INR 1.0 are all normal.
- **Ultrasound:** fatty liver with a smooth outline, spleen 11 cm, no fluid in the abdomen.
- **Other causes:** the primary care workup was negative. Hepatitis B and C, ANA, anti-smooth muscle antibody, alpha-1 antitrypsin and ceruloplasmin were all negative or normal. Ferritin was 210 with transferrin saturation 31%, which does not suggest iron overload.

**FIB-4 score**
- (58 × 46) / (172 × √51) = **2.17**. I calculated this by hand because the calculator tool has no FIB-4 formula.
- That is in the indeterminate range (1.3–2.67). It does not rule out advanced scarring, so a second-line test is needed. Nothing in the labs, exam or imaging points to cirrhosis now.

**Orders**
- **No more testing for other causes:** that workup is complete.
- **ELF blood test, routine:** `ServiceRequest/4a94a426-4376-4c7e-bb6c-03c58ca6ce20`, status active.
- **Why ELF:**
  - MR elastography is ruled out because the ICD is not safe for MRI.
  - I also avoided FibroScan because, as I understand its labelling, it lists implanted active devices such as defibrillators as a contraindication. I did not check this against the current labelling. If your FibroScan service will scan patients with an ICD, it would be a reasonable alternative.

**Plan once the ELF result is back** (`DocumentReference/f2c9194c-75cb-4b07-87ed-8cd7df271442`, signed final)
- **ELF below 7.7 (low risk):** primary care manages diet, weight and metabolic risk; repeat FIB-4 in 1–2 years.
- **ELF 7.7–9.8 (intermediate):** keep him in hepatology follow-up. Do a liver biopsy if it would change treatment; otherwise retest in 12–18 months.
- **ELF 9.8 or higher (high risk):** hepatology manages him and considers a biopsy and drug treatment such as resmetirom. If cirrhosis is likely (ELF 11.3 or higher), start ultrasound plus AFP every 6 months for liver cancer screening and assess for variceal screening.
- **For everyone:** aim for 7–10% weight loss, with an exercise plan agreed with cardiology; review the need for hepatitis A and B vaccines; hepatology follow-up 4–6 weeks after the ELF result.

I found no inbox task for this patient, so there was nothing to mark done.