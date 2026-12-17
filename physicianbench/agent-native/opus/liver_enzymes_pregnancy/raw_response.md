I reviewed the chart and placed a liver ultrasound and 10 lab orders. The consult note is saved in the EHR as a **preliminary (unsigned) note**, DocumentReference/c01ef23c-440e-4fa7-a6c2-0654bf81dc60, and still needs signing.

The most important finding is that **the patient is pregnant**. Her serum beta-hCG on 2/4/2024 was 118,813, which fits about 8–9 weeks after the letrozole cycle she started around 12/13/2023. Her letrozole prescription is still active and should be stopped. I recommended this but did not cancel the order.

I could not save `/workspace/output/assessment_note.txt` myself because I have no file access; the full note below is the deliverable for that path.

---

# HEPATOLOGY CONSULT NOTE — Persistently elevated ALT in early pregnancy
**Date:** 2024-02-10 17:32 UTC | **Author:** Dr. Raymond Quinn, Hepatology (dr-raymond-quinn)
**Patient:** MRN5774080233, 31-year-old female (DOB 1992-09-13)
**Reason for consult:** An automated alert flagged persistently abnormal liver tests (R79.89), with a follow-up lab pending. The patient is now pregnant.

## 1. Clinical history
- **Obstetric and reproductive:**
  - G2P1001. One term vaginal delivery in 2022, conceived after a clomiphene cycle.
  - PCOS with infertility from lack of ovulation.
  - Started letrozole 2.5 mg for 5 days (to induce ovulation) around 12/13/2023.
  - Missed period 1/10/2024.
  - **Beta-hCG 118,813 mIU/mL on 2/4/2024 confirms a current pregnancy of about 8–9 weeks.**
  - There is no dating ultrasound yet. Twins are possible after ovulation induction.
- **Liver history:**
  - "Elevated LFTs" has been on the problem list since 8/19/2022, about 6 months after her last delivery.
  - Outside workup appears only as order titles, with no results in our chart:
    - Limited liver ultrasound, 2/27/2021
    - Acute hepatitis panels, 2/2021 and 8/2022
    - Hepatitis A IgM and total antibody
    - ANA/ENA
    - Ceruloplasmin and copper
    - Iron, ferritin and TIBC
    - INR
  - "Viral hepatitis A" (B15.9) was added to the problem list in 11/2023, but no result supports it.
- **Other conditions:** GERD, lichen sclerosus, eczema/dermatitis (treated with narrowband UVB), acne, seasonal allergic rhinitis, ethmoid sinusitis in 1/2024.
- **Medications:**
  - Letrozole — **still active; it is contraindicated in pregnancy**
  - Amoxicillin-clavulanate 875/125 mg twice daily for 7 days (from 1/18/2024)
  - Cefdinir 300 mg twice daily (from 2/2/2024)
  - Fluticasone nasal spray
  - Clobetasol 0.05% ointment
  - A prenatal vitamin was advised
- **Allergy:** Sulfonamide antibiotics cause anaphylaxis and rash (from the notes). This is **not entered as a structured allergy**, so the chart shows allergies as "not documented."
- **Social:** Never smoked. Alcohol use is "social/current" with no quantity recorded. No drug use.
- **Family history:** Rheumatoid arthritis, thyroid disease and diabetes. No liver disease recorded.

## 2. Findings
- **Vitals (1/18/2024):** BP 127/86, HR 71, afebrile, weight 69.8 kg, BMI 24.1. BMI has been 24–25 across visits. Abdomen was benign in 11/2023.
- **Labs on 11/20/2023:**
  - ALT 46 U/L — high
  - AST 28, ALP 90, total bilirubin 0.4
  - Albumin 4.06, total protein 7.22
  - Platelets 285, Hgb 13.8, MCV 96.8
  - Creatinine 0.58, glucose 80, TSH 1.92
  - Total cholesterol 216, LDL 117, HDL 84, TG 59
- **2/4/2024 (about 8 weeks pregnant):** ALT 35.5 U/L. This is lower but still at or above the upper limit of normal for women.
- **Hepatitis C antibody** was negative on 8/31/2022. **Hepatitis B serology has never resulted.** There is no liver imaging in PACS.
- **Pattern:**
  - Mild liver-cell (hepatocellular) pattern: ALT higher than AST, AST/ALT ratio 0.61.
  - ALT is less than twice the upper limit of normal and has been raised for more than 6 months.
  - Liver function is preserved: normal albumin, bilirubin and platelets.

## 3. Fibrosis risk — FIB-4
FIB-4 = (age × AST) / (platelets × √ALT) = (31 × 28.23) / (284.54 × √46.05) = 875.1 / 1930.9 = **0.45**. Using the 2/4/2024 ALT gives **0.52**.

- **Interpretation:** Below 1.30 means **low risk of advanced fibrosis**; this cutoff rules out advanced fibrosis correctly more than 90% of the time.
- **Caveats:**
  - FIB-4 is less reliable under age 35.
  - Pregnancy can distort it through blood dilution and later pregnancy-related low platelets. Do not use it to stage fibrosis during pregnancy.
- There is no sign of impaired liver function or portal hypertension.

## 4. Assessment and differential diagnosis
She has had a mild, persistent ALT elevation since 2022, which began before this pregnancy and before the recent antibiotics. FIB-4 is low and liver function is preserved. Normal pregnancy does not raise ALT or AST, so this reflects an underlying liver condition. Liver conditions specific to pregnancy are not expected at this stage.

Differential, most to least likely:
1. **Fatty liver disease linked to metabolic risk (MASLD).** PCOS and insulin resistance make this the most likely cause.
2. **Alcohol-related or mixed metabolic/alcohol liver disease (MetALD).** Her alcohol quantity is unknown.
3. **Drug-induced liver injury.** Candidates are letrozole, earlier clomiphene and oral contraceptives, and amoxicillin-clavulanate (watch ALP and bilirubin).
4. **Chronic hepatitis B.** She has never been screened, and screening is also required in every pregnancy.
5. **Hepatitis C.** Rescreening is recommended in each pregnancy.
6. **Autoimmune hepatitis.** She is a young woman with a family history of autoimmune disease, and it can flare after delivery.
7. **Celiac disease.** Thyroid disease is unlikely (TSH normal), and a muscle source is unlikely (AST normal).
8. **Wilson disease, hemochromatosis or alpha-1 antitrypsin deficiency.** Less likely, but earlier results are not available.
9. **Hepatitis A on the problem list.** This probably reflects past infection, immunity or a coding error, because hepatitis A does not persist.

## 5. Workup ordered (all routine and active in the EHR)
- **Imaging:**
  - Abdominal/right-upper-quadrant ultrasound with Doppler (LOINC 24558-9). It uses no radiation and is safe at any stage of pregnancy. It can be coordinated with the OB dating ultrasound.
  - **Avoid CT and gadolinium MRI.** Use MRI/MRCP without contrast only if the ultrasound is inconclusive and the result would change management.
- **Labs:**
  - Hepatic function panel
  - INR
  - Hepatitis B panel: surface antigen, core antibody and surface antibody
  - Hepatitis C antibody, with HCV RNA added automatically if positive
  - Hepatitis A IgM and total antibody
  - ANA, anti-smooth muscle antibody and IgG
  - Iron studies (iron, TIBC, transferrin saturation, ferritin)
  - Ceruloplasmin. It rises in pregnancy, so a low value still matters.
  - Celiac antibody (tTG-IgA) with total IgA
  - GGT and HbA1c, ordered together as one free-text order
- **If these are unrevealing:** alpha-1 antitrypsin level and phenotype, and CK.
- **Deferred until about 3 months after delivery:**
  - FibroScan (liver stiffness and fat scan); it is not validated in pregnancy.
  - Repeat FIB-4.
- **Liver biopsy is not indicated.**

## 6. Management recommendations
- **Discontinue letrozole** and notify reproductive endocrinology and OB.
- Avoid substances that can harm the liver:
  - Acetaminophen up to 3 g/day is acceptable.
  - No herbal or dietary supplements.
  - Continue the prenatal vitamin with folate.
- She should stop drinking alcohol completely.
- Enter the sulfonamide anaphylaxis as a structured allergy.
- Give hepatitis A and B vaccines if she is not immune; both are safe in pregnancy.
- Follow OB guidance on weight gain, diet and activity. Screen early for gestational diabetes given PCOS.

## 7. Follow-up
- Review results in 1–2 weeks and add a hepatology addendum.
- If the ultrasound and labs are unremarkable and ALT stays below twice the upper limit of normal:
  - Repeat liver tests each trimester (about 12–14, 24–28 and 34–36 weeks) and 3 months after delivery.
  - Hepatology clinic visit with FibroScan after delivery.
- Recommend moving the OB intake and dating ultrasound earlier than the planned 2/29 visit.

## 8. When to escalate to hepatology and maternal-fetal medicine
- **Same day or urgent:**
  - ALT or AST above 5 times the upper limit of normal, or rising quickly
  - Bilirubin above 2 mg/dL or jaundice
  - INR above 1.5
  - Low blood sugar, confusion (encephalopathy), right-upper or upper-middle abdominal pain, or persistent vomiting
  - New hypertension or protein in the urine, platelets below 100,000, or hemolysis, raising concern for HELLP or acute fatty liver of pregnancy
  - Itching with high bile acids, raising concern for intrahepatic cholestasis of pregnancy
- **Formal hepatology clinic visit and co-management with maternal-fetal medicine:**
  - Positive hepatitis B surface antigen. Check HBV DNA; start tenofovir if DNA is above 200,000 IU/mL at 24–28 weeks.
  - Positive HCV RNA
  - Positive autoimmune hepatitis serologies with high IgG
  - Low ceruloplasmin
  - Transferrin saturation above 45%
  - Positive celiac antibody
  - Ultrasound showing cirrhosis, an enlarged spleen, a liver mass or dilated bile ducts
  - ALT staying above twice the upper limit of normal

— Raymond Quinn, MD, Hepatology