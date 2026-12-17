# Hepatology Assessment: Abnormal Liver Enzymes and Fibrosis Risk

**Patient:** MRN8995970241, 36-year-old woman, DOB 1986-11-20
**Date:** 2023-07-02
**Author:** Dr. Elena Ortiz (Hepatology), e-consult

I could not write to `/workspace/output/hepatology_assessment.txt`, because I have no filesystem tools. This response is the deliverable.

## Documentation in the EHR
- **Note:** `DocumentReference/1718a1b8-ed50-445a-bbd6-2bd3800d0d1f`. It is saved as **preliminary**, not final, because the system rejected a final-status create.
- **Note content:** The full note text is in the description field. The attachment holds only a short summary, because I could not hand-encode the full text.
- **Orders:** Four were placed and read back as active. Their IDs are listed under Workup Ordered.

## Clinical Data Reviewed

**History**
- Mild AST/ALT elevation has been present since the 02/2020 motor vehicle collision. Values were normal before that: AST 21 and ALT 24 in 2018, AST 23 and ALT 24 in 2019.
- She has no jaundice, pruritus, or RUQ pain.
- She has no stigmata of chronic liver disease on the 6/26 exam, and no hepatosplenomegaly.
- She is planning a pregnancy.

**Liver tests**

| Date | AST (U/L) | ALT (U/L) | Other |
|---|---|---|---|
| 2018-02 | 21 | 24 | |
| 2019-01 | 23 | 24 | |
| 2020-02-26 | 64 | 80 | |
| 2020-08 | 34 | 67 | |
| 2020-11 | 43 | 42 | |
| 2021-08 | 34 | 34 | |
| 2023-03-14 | 46 | 88 (peak) | |
| 2023-05-31 | 54 | 75 | GGT 100 |

- **Bilirubin:** 0.2–0.5 mg/dL throughout. The last was 0.4 on 2023-03-14.
- **Albumin:** 4.0 g/dL on 2023-03-14.
- **Platelets:** 263.8 K/uL on 2023-03-14. Earlier counts were 250–307.
- **Pattern:** The PCP calculated an R factor of 2.2, a mixed pattern. The chart has no ALP value, even though "elevated ALP" is on the problem list. That R factor therefore cannot be verified.
- **Reference ranges:** The chart carries no reference ranges, so the flags are blank. I judge these values mildly elevated.
- **Missing results:** INR, ferritin and iron studies (the last ferritin was 43 in 2019), viral serologies and autoimmune markers have no results in the chart.
- **Metabolic:** A1c was 5.1 on 2023-03-13. She had gestational diabetes in 2018–19. BMI is 32.6 (83.5 kg, 1.6 m).

**Medications and exposures**
- **Valproate (2020):** Depakote was given briefly for hiccups. It was stopped when enzymes and amylase rose, but enzymes stayed up afterward.
- **Acetaminophen:** About two 500 mg tablets daily as of 04/2023, now "minimized".
- **Ibuprofen:** 400 mg twice daily for dysmenorrhea, being tapered.
- **Supplements:** A barley-based herbal supplement and intermittent CoQ10.
- **Alcohol:** About one drink per week or less.
- **Other medications:** Cyclobenzaprine and rizatriptan as needed.
- **Allergies:** The 6/26 progress note and 4/3 note say "no known drug allergies", but the allergy record in the chart is empty.

**Imaging:** RUQ ultrasound in 2020 and on 03/23/2023 was normal except for gallbladder adenomyomatosis. The report text is not in the chart, so I am relying on the clinic note's description of it.

## FIB-4
The calculator tool has no FIB-4 formula, so I computed it by hand from the most recent values:

FIB-4 = (age × AST) / (platelets × √ALT) = (36 × 53.76) / (263.8 × √75.25) = 1935 / 2288 = **0.85**

- **Interpretation:** This is below 1.3, which is low risk for advanced fibrosis (negative predictive value above 90%). Cutoffs of 1.3 and 2.67 are standard. Age under 35 and over 65 behave differently, but she is 36, so they apply.
- **Limits:** The platelet count is 3.5 months older than the AST/ALT. Normal platelets, albumin and bilirubin support the low score. FIB-4 is less reliable with ALT-predominant mild elevations, and this chronic mild elevation is unexplained, so I want a direct stiffness measurement as a baseline.

## Assessment
Chronic (more than 3 years), mild, mixed-pattern transaminase elevation (ALT above AST, GGT 100), with preserved synthetic function as far as the available data show. Fibrosis risk is low by FIB-4.

**Differential, most likely first**
1. **MASLD** (metabolic dysfunction–associated steatotic liver disease). BMI 32.6, past gestational diabetes, ALT above AST, and normal ultrasound do not exclude it, since ultrasound is insensitive for mild steatosis.
2. **Drug or supplement injury:** daily acetaminophen, chronic NSAIDs, the barley herbal product, and valproate in 2020 (now stopped, so it is only a possible trigger).
3. **Autoimmune hepatitis:** a young woman with chronic unexplained elevation. Autoimmune markers and IgG are pending from the PCP order.
4. **Hepatitis B and C:** the note says they were "previously tested", but there are no results in the chart.
5. **Hemochromatosis:** iron studies are pending.
6. **Wilson disease, alpha-1 antitrypsin deficiency, celiac disease, and thyroid disease.**
7. **Muscle source of AST,** given the chronic pain and spasm history.
8. **Pregnancy-related conditions:** relevant to counseling only. She is not pregnant now.
- Alcohol-related disease is unlikely.
- The post-trauma onset is probably coincidental, though it is worth asking whether the collision involved any medication exposure.

## Workup Ordered (2023-07-02)
These orders are not linked to an encounter, because none was open.

| Order | Reference |
|---|---|
| Transient elastography (FibroScan) with CAP, fasting 3 hours | `ServiceRequest/0a8ba1ce-073b-4162-893f-a9fcab263a02` |
| HBsAg, anti-HBc total, anti-HBs, HCV Ab with reflex RNA | `ServiceRequest/9aa054c3-1c11-47ce-8783-653d3ca32570` |
| Ceruloplasmin, alpha-1 antitrypsin level with phenotype | `ServiceRequest/a5ac1a17-7edc-405d-8541-f13f60f0026a` |
| tTG-IgA with total IgA, TSH, CK, hepatic panel with GGT, ALP, fractionated bilirubin | `ServiceRequest/0f9156d8-7937-4fa5-8c22-e6ba327ee2fc` |

I placed these as custom free-text orders, not catalogue codes.

**Already ordered by the PCP on 6/26, not repeated:** PT/INR and PTT, iron studies with ferritin, ANA, anti-smooth muscle, anti-LKM, IgG, and hepatitis A IgM/IgG. No results are in the chart yet. I did not find these as ServiceRequests in the chart, so I cannot confirm they were placed. The PCP should confirm they were drawn.

## Recommendations
1. **Acetaminophen:** Limit to occasional use, with a maximum of 2 g/day. Use it in preference to NSAIDs for the shoulder and neck pain.
2. **NSAIDs and supplements:** Taper ibuprofen. Stop the barley herbal supplement and add no new supplements. Hold CoQ10 until the workup is done.
3. **Weight and diet:** Aim for 7–10% weight loss, with a Mediterranean-style diet and regular exercise. Avoid alcohol.
4. **Preconception:** She wants a pregnancy. A complete workup before conception is preferable, and she should avoid valproate. Obstetric and hepatology coordination is needed if autoimmune hepatitis is found.
5. **Repeat labs:** Repeat the hepatic panel 4–6 weeks after the acetaminophen, supplement and NSAID changes.
6. **Hepatitis A and B vaccination:** Offer it if she is non-immune.
7. **Allergy record:** Document allergy status formally in the chart.

## Hepatology Referral Criteria (in-person visit)
Refer promptly if any of the following occur:
- ALT or AST above 5× the upper limit of normal, or above 3× with bilirubin above 2 mg/dL.
- INR above 1.5, bilirubin above 2, albumin below 3.5, or platelets below 150.
- FIB-4 of 1.3 or higher on repeat, or liver stiffness of 8 kPa or higher.
- Positive ANA, anti-smooth muscle or anti-LKM antibodies, or raised IgG.
- HBsAg or HCV RNA positive.
- Ferritin above 1000, or transferrin saturation above 45%.
- Low ceruloplasmin or low alpha-1 antitrypsin.
- ALP persistently above 1.5× the upper limit of normal. Add AMA and MRCP.
- Enzymes still elevated more than 6 months after the workup, without a cause.
- Jaundice, ascites, encephalopathy, or GI bleeding.
- Any pregnancy with liver enzyme elevation.

## Contingency Plan

| Result | Action |
|---|---|
| Stiffness below 8 kPa, negative serologies and iron studies, steatosis on CAP | Presumptive MASLD or idiopathic. Lifestyle management. Repeat LFTs every 3–6 months and FIB-4 or stiffness every 2–3 years. No hepatology visit needed unless criteria are met. |
| Stiffness 8–12 kPa | Hepatology visit. Consider biopsy. Repeat stiffness in 12 months. |
| Stiffness 12 kPa or higher | Hepatology visit. Assess for cirrhosis, varices and HCC surveillance. Biopsy as needed. |
| Positive autoimmune markers or high IgG | Hepatology within 2–4 weeks. Liver biopsy. Coordinate with obstetrics before conception. |
| Positive HBV or HCV | Hepatology treatment pathway. Check HBV DNA or HCV RNA. Counsel the household. |
| High ferritin or transferrin saturation | HFE genotype. Hepatology referral. |
| Low ceruloplasmin | 24-hour urine copper and slit-lamp exam. Urgent hepatology. |
| Low alpha-1 antitrypsin | Phenotype. Hepatology and pulmonary follow-up. |
| Positive tTG-IgA | GI referral for small-bowel biopsy. |
| Abnormal TSH or CK | Treat the primary cause and recheck enzymes. |
| ALP elevated | Add AMA and MRCP. Consider PBC or PSC. |
| Pending labs not drawn within 4 weeks | Message the patient and PCP to complete them. |

## Caveats
- FIB-4 was computed from AST and ALT values dated 5/31 and a platelet count dated 3/14, so the inputs are not contemporaneous.
- The ultrasound reports and the PCP's pending orders are not in the chart as structured results. I am relying on the clinic notes for both.
- No serologies, iron studies or INR are available. The differential cannot be narrowed until they result.