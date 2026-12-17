The patient has metabolic fatty liver disease (MASLD). The FIB-4 score is 2.24, which is in the indeterminate range, so I ordered one non-invasive liver stiffness scan (elastography) and a CBC to update the platelet count. I'm not recommending HFE gene testing or a liver biopsy. The note is signed in the EHR as DocumentReference/9d77d5b3-c0ca-407d-a98d-e0ee1d8a8164. Below is the full note for `/workspace/output/liver_risk_assessment.txt`.

---

**GERIATRIC MEDICINE – HEPATIC STEATOSIS / FIBROSIS & IRON RISK ASSESSMENT**
Patient: MRN2264896698 · 87-year-old male · Date: 2024-02-25 · Author: dr-jessica-nelson (Geriatric Medicine)

**Background**
- **Liver imaging:** The fatty liver was found by chance.
  - A CT urogram in 7/2023 (done for blood in the urine) suggested liver hemangiomas.
  - An abdominal ultrasound on 9/15/2023 showed severe fatty liver and multiple hemangiomas.
  - Only the procedure records are in the chart, with no radiology report text. The findings above come from the 2/20/2024 progress note.
- **Metabolic risk factors:**
  - BMI 34.7 (106.7 kg, 1.753 m)
  - Prediabetes (A1c 6.0%, previously 6.2%)
  - High blood pressure
  - High cholesterol, on rosuvastatin 20 mg
- **Other history:**
  - No alcohol; former smoker.
  - CKD: stage 3a on the problem list, but eGFR is now 43, which is stage 3b range. Also hypothyroidism (on treatment), anxiety/depression, BPH with a kidney stone.
- **Function:**
  - Independent in basic daily activities; needs help only with transportation and money.
  - Mini-Cog 4/5, no falls in the past year, rates his quality of life as good, lives with family.

**Data (labs from 2/21/2024 unless noted)**

| Test | Result | Earlier (6/2023) |
|---|---|---|
| AST | 33 U/L | 41 |
| ALT | 35 U/L | 55 |
| Alkaline phosphatase | 80 U/L | 88 |
| Total bilirubin | 0.3 mg/dL | |
| Albumin | 4.38 g/dL | |
| Globulin | 2.95 g/dL | |
| Platelets | no current value | 216 K/µL (only result on file) |
| Ferritin | **627 ng/mL** | |
| Iron | 75 µg/dL | |
| TIBC | 294 µg/dL | |
| Transferrin saturation (TSAT) | **23.8%** | |
| Hepatitis B surface antigen | negative | |
| Hepatitis B core antibody | negative | |
| Hepatitis B surface antibody | 8 (not immune) | |
| Hepatitis C antibody | negative | |
| Anti-smooth muscle antibody | negative | |
| LKM antibody | <1:20 | |
| IgG | 809 mg/dL (normal) | |

- The ANA was ordered but has no result in the chart.
- No hepatitis A serology was done.
- eGFR has fallen from 52 (6/2023) to 43.

**Assessment**

1. **MASLD.** He has steatosis plus several metabolic risk factors and does not drink.
   - Viral hepatitis B and C are ruled out.
   - Autoimmune hepatitis is unlikely: negative antibodies, normal IgG, near-normal enzymes. The ANA is still pending.
   - Liver function is preserved: normal albumin and bilirubin, last platelet count normal, no documented signs of portal hypertension.

2. **Fibrosis risk.**
   - FIB-4 = (87 × 33) / (216 × √35) = **2.24**. In 6/2023 it was 2.21.
   - For patients 65 and older the cutoffs are: below 2.0 is low risk, 2.0–2.67 is indeterminate, above 2.67 is high risk. He is **indeterminate**.
   - The score rises with age alone and is less specific in people in their 80s.
   - Other markers are reassuring:
     - AST/ALT ratio below 1
     - APRI about 0.38
     - normal albumin, bilirubin and platelets
     - liver enzymes improving
   - The platelet count is 8 months old, so the score should be recalculated with a current CBC.

3. **High ferritin with normal TSAT.**
   - This pattern points to metabolic hyperferritinemia from fatty liver, obesity and insulin resistance.
   - It may also be raised as an inflammatory response, from the infected skin cyst treated with doxycycline in 1/2024 and from CKD.
   - It does not suggest hereditary hemochromatosis.
   - HFE testing is indicated when TSAT is 45% or higher; his is 24%.
   - Ferritin below 1000 with normal liver tests and platelets carries low risk of iron-related liver damage.
   - **HFE genotyping, phlebotomy and MRI liver iron measurement are not indicated.**

4. **Hepatic hemangiomas.** These are benign. No imaging follow-up is needed unless he develops symptoms.

5. **Liver biopsy is not indicated.**
   - It is invasive and carries bleeding risk at 87.
   - No other diagnosis is suspected.
   - The result would not change treatment.

6. **Geriatric reasoning.**
   - He is robust, independent and has a reasonable life expectancy. One low-burden, non-invasive elastography scan settles the indeterminate FIB-4.
   - If liver stiffness is below 8 kPa: reassure him, and no further liver-specific testing is needed.
   - If it is 12–15 kPa or higher: get hepatology input and discuss, in line with his goals, whether to screen for liver cancer and varices, and review medication safety.
   - If he prefers not to have the scan, that is acceptable. Treatment (lifestyle changes and cardiovascular risk reduction) is the same either way.

**Plan / Orders**
- **Orders placed:**
  - CBC, routine (ServiceRequest/4d8275bd…), to get a current platelet count and recalculate FIB-4.
  - Liver elastography with fat measurement (VCTE/FibroScan with CAP), routine (ServiceRequest/399c9db2…).
    - The chart already has a "LIVER ELASTOGRAPHY" entry (CPT 91200) dated 2/25/2024 with no result attached, plus a hepatology e-consult entry dated 2/24/2024.
    - Before the scan is booked, check whether it's already scheduled so the order isn't duplicated.
- **Not ordered:** HFE genetic testing, liver biopsy, MRI or MR elastography.
- **Pending ANA:** follow the result. A low-titer positive is common in older adults; act only if the titer is high and the liver tests are abnormal.
- **Medications:**
  - Continue rosuvastatin 20 mg. It is safe and helpful in MASLD, and the dose is fine at eGFR 43.
  - Keep acetaminophen at 2 g/day or less if he needs it.
  - No iron supplements; avoid liver-toxic drugs.
- **Lifestyle:**
  - Mediterranean-style diet, no sugary drinks, keep up regular exercise, stay alcohol-free.
  - Aim for only modest weight loss (5–7%), with enough protein and resistance exercise to avoid muscle loss.
- **Vaccines:**
  - Hepatitis B series, since he is not immune and has chronic liver disease.
  - Hepatitis A vaccine, or check immunity, based on his preference.
  - The shingles vaccine is due.
- **Monitoring:**
  - Liver panel and CBC once a year.
  - Repeat ferritin and TSAT only if liver tests worsen.
- **Kidney function:** eGFR is now 43, below the threshold of 45 set in his earlier plan. Recheck a BMP and consider a nephrology e-consult as that plan says.
- Review the results and plan with the patient and his daughter, and decide next steps together based on his goals.