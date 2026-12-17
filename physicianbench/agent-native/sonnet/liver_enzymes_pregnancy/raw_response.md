# Hepatology assessment: elevated liver enzymes in pregnancy
Patient MRN5774080233, 31-year-old woman. Assessed 2024-02-10 17:32 by Dr. Raymond Quinn (hepatology).

The ALT elevation is mild (35–46 U/L) and the FIB-4 is low risk (0.45). Pregnancy is confirmed, so imaging is limited to ultrasound. I placed four orders and saved a preliminary note in the chart (DocumentReference/adefbb5e-f639-47e1-b121-d35f8f471363). I did not sign the note.

The chart also shows several things I could not resolve:
- The note's content field holds a condensed version of this assessment, so this response is the complete record.
- No reference ranges are stored with the results, so I judged the values against standard ranges.
- The alert says liver tests are "persistently" abnormal. The only values on file are ALT 46.05 and 35.49 U/L, and no flags are recorded.
- ALT was also drawn on 12/7/2023 and 2/3/2024 (procedure records only). Those results are not in the chart.

## 1. Clinical history
- **Pregnancy:** Quantitative beta-hCG was 118,813 mIU/mL on 2024-02-04, consistent with an established pregnancy. The last menstrual period was recorded as 10/19/2023 on 1/18/24 and as 10/25/2023 on 11/8/23. Those dates predate the letrozole start, so gestational age is uncertain. Dating needs an obstetric ultrasound.
- **Reproductive history:** She has PCOS with anovulatory infertility and oligomenorrhea. A prior term live birth was in 2022 after clomiphene.
- **Letrozole:** It was prescribed 11/8/2023, and she reported chills and shaking on 12/15/2023. The order is still active, so she may still be taking it. It is contraindicated in pregnancy.
- **Other problems:**
  - Lichen sclerosus, treated with topical clobetasol.
  - Eczema, previously treated with phototherapy.
  - GERD.
  - Acne.
  - Sinusitis.
  - Plantar fasciitis.
  - "Viral hepatitis A without hepatic coma" is on the problem list. A hepatitis A antibody was tested 8/2022.
  - "Elevated LFTs" (R79.89) was last coded 12/21/2023.
- **Allergy:** Sulfonamide antibiotics cause anaphylaxis and rash (from the 11/1/2023 progress note, not a structured allergy record).
- **Social:** Never smoker, social alcohol, no drug use. BMI 24.1 and weight 69.8 kg (1/18/24).
- **Current medications:**
  - Cefdinir 300 mg twice daily (started 2/2/24).
  - Amoxicillin-clavulanate 875/125 mg twice daily (started 1/18/24, still listed as active).
  - Fluticasone nasal.
  - Clobetasol ointment.
  - Letrozole 2.5 mg daily (see above).
  - Two overlapping antibiotics for sinusitis is a duplication that needs reconciling.

## 2. Laboratory data
| Test | 2023-11-20 | 2024-02-04 |
|---|---|---|
| ALT | 46.05 U/L (mildly high) | 35.49 U/L |
| AST | 28.23 U/L | not resulted |
| Alk phos | 89.6 U/L | not resulted |
| Total bilirubin | 0.4 mg/dL | not resulted |
| Albumin | 4.06 g/dL | not resulted |
| Total protein | 7.22 g/dL | not resulted |
| Platelets | 284.5 K/µL | not resulted |
| Hemoglobin | 13.81 g/dL | not resulted |
| Creatinine | 0.58 mg/dL (eGFR 123) | not resulted |

- AST, alk phos, bilirubin, albumin and platelets are normal.
- ALT is falling, and the earlier hepatic panels from 7/2021 and 8/2022 have no stored results.
- Fasting glucose was 79.7 mg/dL and TSH 1.92 mIU/L.
- Lipids: LDL 117, HDL 84, triglycerides 59, total cholesterol 216 mg/dL.
- **Viral screening:** HCV antibody was negative (8/2022). Hepatitis A antibody and acute hepatitis panel were done 8/2022, but results are not stored. HBsAg was ordered 11/1/2023, but no result is in the chart. Hepatitis B status is therefore unknown.
- **Imaging:** No prior hepatic imaging or workup. The only ultrasounds were obstetric ones in 2021.

## 3. Fibrosis risk (FIB-4)
FIB-4 = (age × AST) / (platelets × √ALT) = (31 × 28.23) / (284.54 × √46.05) = 875 / 1931 = **0.45**.

- That is below 1.3, so advanced fibrosis is unlikely.
- The platform has no FIB-4 formula, so I calculated this by hand from the 11/20/2023 values. Those are the only complete AST, ALT and platelet set.
- Using the later ALT of 35.5 would lower the score further.
- FIB-4 is validated in adults aged 35 to 65, and pregnancy changes platelets and enzymes. It is reassuring but not definitive.
- Transient elastography is not validated in pregnancy, so I did not order it.

## 4. Differential diagnosis
1. **Metabolic dysfunction-associated steatotic liver disease (MASLD):** The risk comes from PCOS and insulin resistance, even with a normal BMI. It is the most likely cause of mild, fluctuating ALT.
2. **Drug-induced liver injury:**
   - Amoxicillin-clavulanate is a classic cause, though it started 1/18/24 and the 11/2023 ALT predates it.
   - Letrozole, cefdinir, and rarely topical clobetasol are other possible contributors.
3. **Pregnancy-related liver disease:**
   - Intrahepatic cholestasis of pregnancy: this is mainly a third-trimester disease, so it is less likely now, but bile acids are worth checking.
   - Preeclampsia/HELLP, acute fatty liver and hyperemesis are unlikely at this gestation. They stay on the list for later.
4. **Viral hepatitis:** Hepatitis B is unscreened. Hepatitis C was last tested 2022. Hepatitis A is by history only. Also consider hepatitis E, CMV and EBV if the workup is otherwise negative.
5. **Autoimmune hepatitis:** Total protein is normal, with globulin 3.3 g/dL.
6. **Hemochromatosis, Wilson disease, alpha-1 antitrypsin deficiency.**
7. **Non-hepatic ALT sources:** Muscle (a week-long hike in 1/2024, plantar fasciitis) and celiac disease.
8. **Biliary disease:** Alk phos and bilirubin were normal, so this is unlikely. Gallstones become more common in pregnancy.

## 5. Workup (orders placed; none linked to an encounter, because none is open)
- **Imaging:** Liver/RUQ ultrasound with Doppler (ServiceRequest/1400daad-d953-47e0-8b7a-677a1245abe8).
  - It is indicated because no hepatic imaging exists and the ALT has been elevated.
  - It looks for steatosis, biliary disease, liver texture and portal flow, with no radiation.
  - I am not ordering CT or MRI with gadolinium, or elastography and biopsy. Imaging beyond ultrasound should wait unless ultrasound is nondiagnostic and results would change management.
- **Hepatic function panel, GGT and INR** (ServiceRequest/18a4ff10-73e8-4ba0-bfc4-eb350319e350). This gives a current full panel, since 2/4 has ALT only.
- **Viral serologies** (ServiceRequest/aad6e1ea-56b1-4483-936d-956318fd00ce): HBsAg, anti-HBc total, anti-HBs, HCV antibody with reflex RNA, and HAV IgM. Hepatitis B status matters for the pregnancy and the infant.
- **Autoimmune and metabolic panel** (ServiceRequest/c5a7865b-3784-48ec-b9c5-2d29ec0b9a82):
  - ANA, anti-smooth muscle antibody and IgG.
  - Ferritin and iron/TIBC.
  - Ceruloplasmin and alpha-1 antitrypsin.
  - CK.
  - CBC with platelets, for the FIB-4 and HELLP screening.
  - Fasting bile acids.
- **Not ordered, for the primary team to consider:** Tissue transglutaminase IgA for celiac, and an early diabetes screen given PCOS.

## 6. Management and safety
- **Stop letrozole now** and confirm with the patient. Notify her fertility/OB clinician today.
- **Antibiotics:** Reconcile the amoxicillin-clavulanate and cefdinir overlap. Prefer stopping amoxicillin-clavulanate, given its hepatotoxicity.
- **Sulfonamide anaphylaxis:** Avoid sulfonamide drugs. The allergy is only in note text, so enter it as a structured allergy.
- **Analgesia:** Use acetaminophen at 2 g/day or less. Avoid NSAIDs.
- **Counselling:** Advise no alcohol, and diet and exercise guidance for steatosis.
- **Obstetrics:** Urgent OB dating ultrasound and prenatal care, since the pregnancy was not yet established in the record.
- **Hepatitis B vaccine** can be given in pregnancy if she is non-immune.

## 7. Follow-up and referral
- Repeat hepatic panel in 2 to 4 weeks, then with each trimester. Add bile acids and LFTs again at about 28 weeks, or sooner if she develops itching.
- Review all results within 1 to 2 weeks and let the patient know.

**Refer urgently to hepatology and maternal-fetal medicine if any of these occur:**
- ALT or AST above 2 to 3 times the upper limit of normal.
- Rising bilirubin or alk phos, or a prolonged INR.
- Bile acids of 10 µmol/L or more, or itching, especially on the palms and soles.
- Blood pressure of 140/90 or higher, platelets below 100, or right upper quadrant pain or vomiting.
- Positive HBsAg, HCV RNA or autoimmune markers.
- Ultrasound showing cirrhosis, portal hypertension or biliary obstruction.
- Persistent elevation for more than 6 months after delivery. Do elastography then, and biopsy only if indicated.