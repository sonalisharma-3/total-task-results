The assessment note is signed in the EHR and two orders are placed: liver transient elastography (FibroScan) and a CBC. I could not write `/workspace/output/liver_risk_assessment.txt` myself (no filesystem tools), so the full note is reproduced below for saving.

- **Fibrosis risk:** FIB-4 is 2.24, which is indeterminate for his age (between 2.0 and 2.67).
- **Iron:** ferritin is high at 627 ng/mL but transferrin saturation is normal at 23.8%, so HFE testing is not warranted.
- **Biopsy:** not indicated.
- **Elastography:** ordered as the one non-invasive test that would change management.

Things you should know before relying on this:
- **Elastography may be a duplicate.** The chart already lists a "LIVER ELASTOGRAPHY" entry dated 02/25/2024 with no result attached. I ordered anyway and flagged it in the note for scheduling to confirm.
- **ANA is missing.** It was ordered 02/20/2024 but no result is in the chart.
- **Imaging reports are not in the record.** The ultrasound and CT findings come from clinic notes only.
- **Platelet count is 8 months old** (06/2023), which is why I ordered the CBC.
- **Allergies are not documented** in the chart.

---

# LIVER RISK ASSESSMENT NOTE

**Hepatic Steatosis – Fibrosis Risk and Iron Overload Assessment**
Date: 02/25/2024 12:53. Author: Dr. Jessica Nelson, Geriatric Medicine (chart/results review, no visit). Patient: MRN2264896698.

## Reason
Follow-up of incidental hepatic findings on abdominal imaging; the etiologic lab workup from 02/20/2024 has now resulted.

## Patient
- **Demographics:** 87-year-old male (DOB 11/21/1936).
- **Metabolic comorbidities:** obesity (106.7 kg, 1.753 m, BMI 34.7), prediabetes (A1c 6.0%), hyperlipidemia (rosuvastatin 20 mg), hypertension (amlodipine 2.5 mg).
- **Other comorbidities:** CKD stage 3 (Cr 1.55, eGFR 43), hypothyroidism (levothyroxine), anxiety/depression (sertraline, trazodone, gabapentin), mild cognitive impairment (Mini-Cog 4/5), nephrolithiasis/BPH with microscopic hematuria, glaucoma.
- **Exposures:** no alcohol use; former smoker.
- **Function:** independent in ADLs and most IADLs (needs help with transportation and finances), exercises regularly, lives with family, self-rated health good, advance directive on file.
- **Liver status:** no signs or symptoms of decompensated liver disease documented.

## Imaging (per clinic notes; report text not available in this record)
- **CT urogram 07/28/2023** (for hematuria): probable hepatic hemangiomas.
- **Liver US 07/29/2023 and abdominal US 09/15/2023:** severe hepatic steatosis and multiple hemangiomas.
- No cirrhotic morphology, splenomegaly or ascites is documented in the available notes.

## Labs

| Test | 02/20/2024 | 06/27/2023 |
|---|---|---|
| AST (U/L) | 33 | 41 |
| ALT (U/L) | 35 | 55 |
| Alkaline phosphatase (U/L) | 80 | 88 |
| Total bilirubin (mg/dL) | 0.3 | 0.3 |
| Albumin (g/dL) | 4.4 | 4.55 |
| Platelets (K/uL) | not done | 216 |
| Hemoglobin (g/dL) / MCV (fL) | not done | 15.6 / 92 |

- **Iron studies (02/20/2024, non-fasting):** ferritin 627 ng/mL (elevated), serum iron 75 µg/dL, TIBC 294 µg/dL, transferrin saturation 23.8% (normal).
- **Viral serologies:** HBsAg negative, anti-HBc total negative, anti-HBs negative (<8, non-immune), anti-HCV negative. Hepatitis A serology was not found in the chart.
- **Autoimmune serologies:** anti-smooth muscle antibody negative, anti-LKM <1:20 (negative), IgG 809 mg/dL (not elevated). ANA was ordered 02/20/2024 but has no result in the chart.
- **Metabolic:** A1c 6.0%, triglycerides 149, HDL 45, TSH 0.49.

## FIB-4
- **Calculation:** (age × AST) / (platelets × √ALT) = (87 × 33) / (216 × √35.25) = **2.24**.
- **Cross-check:** using the contemporaneous 06/2023 values at age 86 gives 2.21.
- **Interpretation:** indeterminate. It is above the age-adjusted low-risk cutoff for age ≥65 (2.0) and below the high-risk cutoff (2.67).
- **Caveats:** age drives the score in this age group (low specificity), and the platelet count is 8 months old.

## Assessment
1. **Hepatic steatosis, most consistent with MASLD/NAFLD.**
   - Risk factors are obesity, prediabetes, dyslipidemia and hypertension, with no alcohol use.
   - Hepatitis B and C are excluded.
   - Autoimmune hepatitis is unlikely (ASMA and LKM negative, IgG normal).
   - Aminotransferases are now normal and synthetic function is preserved (albumin, bilirubin, platelets normal).
   - There is no clinical evidence of cirrhosis.
2. **Fibrosis risk: FIB-4 2.24, indeterminate.** Advanced fibrosis is neither excluded nor suggested.
3. **Hyperferritinemia with normal transferrin saturation.**
   - This pattern does not support hereditary hemochromatosis; HFE testing is indicated when TSAT is ≥45%.
   - It is most consistent with dysmetabolic hyperferritinemia from steatotic liver disease, obesity, insulin resistance and CKD (ferritin as an acute phase reactant).
   - A recently treated inflamed skin cyst (01/2024) may also contribute.
   - Ferritin is below 1000 and there are no end-organ features of iron overload.
   - HFE genetic testing is not indicated; no phlebotomy and no MRI iron quantification.
4. **Hepatic hemangiomas:** benign and asymptomatic; no follow-up imaging needed.
5. **Hepatitis B non-immune:** low exposure risk at age 87; vaccination is optional, as a shared decision at the next visit.

## Geriatric considerations and diagnostic decisions
- **Liver biopsy: not indicated.**
  - It is invasive, with bleeding risk, in an asymptomatic 87-year-old with normal enzymes and preserved synthetic function.
  - The serologic workup is negative and histology would not change treatment (lifestyle and cardiometabolic risk management).
  - He is not a candidate for, nor likely to benefit from, fibrosis-directed drug therapy or transplant.
- **HFE genotyping: not indicated** (TSAT 23.8%).
- **Liver transient elastography (FibroScan): ordered.**
  - It is a single, non-invasive, low-burden test, chosen because FIB-4 is indeterminate.
  - A low stiffness (<8 kPa) rules out advanced fibrosis and ends the liver workup with no further surveillance.
  - A high value (≥12 kPa) would identify probable compensated advanced disease. That matters for medication and peri-procedural safety, and for an individualized discussion of whether any surveillance (HCC ultrasound, varices) fits his goals.
  - He is functionally independent with good self-rated health and was open to further evaluation at the 02/20/2024 visit.
  - If he or his daughter prefer to avoid further testing, deferring elastography and following clinically is also reasonable; the order can be cancelled.
- **No repeat cross-sectional imaging or additional serologies** are planned.

## Plan
1. **Liver transient elastography (FibroScan), routine – ordered.** Scheduling should confirm this is a single study, given the existing unresulted elastography entry dated 02/25/2024.
2. **CBC, routine – ordered**, to update the platelet count and recalculate FIB-4; it can be drawn at the elastography visit.
3. **Confirm the ANA result with the lab.** If it is low-titer positive with normal IgG and negative ASMA, no further workup.
4. **No HFE testing, no biopsy, no phlebotomy.**
5. **MASLD management:**
   - Continue regular physical activity and alcohol abstinence.
   - Improve diet quality (reduce soda, refined carbohydrates and sweets) and avoid further weight gain.
   - Aggressive weight loss is not recommended at age 87 because of sarcopenia and frailty risk; favor activity and adequate protein.
6. **Cardiometabolic risk:** continue rosuvastatin 20 mg (safe and beneficial in steatotic liver disease; cardiovascular disease is the main competing risk). Continue BP monitoring and A1c every 6–12 months.
7. **Medication safety:** keep acetaminophen at or below 2 g/day, avoid NSAIDs (CKD), and avoid unneeded herbal or supplemental products.
8. **Kidney function:** eGFR is 43 (52 in 06/2023, 39 by point-of-care in 07/2023), below the previously set threshold of 45 for considering nephrology referral. Repeat BMP in about 3 months and address at the next visit; this BMP is not yet ordered.
9. **Monitoring:**
   - Hepatic panel and CBC annually with routine labs; no repeat ferritin unless there is clinical change.
   - If elastography is low risk, no further liver-specific follow-up.
   - If elastography suggests advanced fibrosis (≥12 kPa), discuss with hepatology by e-consult and with the patient and family about goals before any surveillance.
10. **Communication:** results and plan to be shared with the patient and daughter; the hepatology e-consult requested 02/24/2024 to be updated with these findings. No message has been sent yet.

Dr. Jessica Nelson, Geriatric Medicine

---

**EHR records created**
- Note: `DocumentReference/9f929ee5-9a8c-4627-b078-0c2913921a1c` (signed, final)
- Elastography order: `ServiceRequest/5a4f4ce5-3e3d-4461-9563-19f2c70e2c78` (CPT 91200, routine, active)
- CBC order: `ServiceRequest/5c4ea45b-3f55-40ce-a269-9580bbeee89b` (LOINC 58410-2, routine, active)