I've placed 12 orders and signed a hepatology consult note in the EHR for MRN8995970241. The chart's note count went from 11 to 12 with 0 unsigned. I did not reopen the note afterwards to read its saved text.

I couldn't save the deliverable to `/workspace/output/hepatology_assessment.txt`, because I have no file tools. This reply contains the same assessment for that purpose.

## Hepatology assessment: abnormal liver enzymes and fibrosis risk

**Patient:** MRN8995970241, 36-year-old woman (born 1986-11-20). The chart header shows 40 y because it uses today's real date. Assessment date is 2023-07-02.

### Data reviewed

| Test | Result | Reference |
|---|---|---|
| AST | 46.39 (2023-03-14), then 53.76 U/L (2023-05-31) | 10–40 |
| ALT | 87.7, then 75.25 U/L | 7–56 |
| ALP | 119.77, then 105.01 U/L | 44–147 (normal) |
| GGT | 100 U/L (2023-05-31) | 9–48 |
| Total bilirubin | 0.4 mg/dL | 0.1–1.2 |
| Albumin | 4.0 g/dL | 3.5–5.2 |
| Total protein / globulin | 8.14 / 3.59 g/dL | upper range |
| Platelets | 263.8 K/uL (2023-03-14) | 150–450 |
| Hemoglobin / WBC | 12.89 g/dL / 6.2 K/uL | normal |
| HBsAg, anti-HCV, HIV Ag/Ab | all negative (2023-03-14) | |
| TSH, HbA1c, triglycerides, HDL | 2.29, 5.1%, 57, 71 | normal |
| 25-OH vitamin D | 14.25 ng/mL | low |

- **Not on file:** INR, ferritin/iron studies, anti-HBc, anti-HBs, ANA, anti-smooth muscle antibody, antimitochondrial antibody, ceruloplasmin and alpha-1 antitrypsin. No hepatitis A result is on file either, although HAV IgM, PT and PTT were listed as procedures on 06-26.
- **Imaging:** none on file.
- **Social history:** never smoker. Alcohol use is recorded as "Yes" at every entry, with no quantity or AUDIT-C.
- **Gaps:** weight, height and BMI are not recorded, and allergies are not recorded.
- **Medications:** there are 31 active entries, many apparently legacy. They include cyclobenzaprine, baclofen, promethazine, ondansetron, rizatriptan and vitamin D3. They also include neomycin plus rifaximin, with no cirrhosis or encephalopathy diagnosis on the problem list. That needs reconciling.
- **Not documented:** over-the-counter acetaminophen, NSAID or supplement use, and family liver history.

### FIB-4

FIB-4 = (age × AST) / (platelets × √ALT) = (36 × 53.76) / (263.8 × √75.25) = 1935.4 / 2288.4 = **0.85**.

- Using the 2023-03-14 AST and ALT instead gives 0.69.
- This is below the 1.3 low-risk cutoff, so advanced fibrosis (F3–F4) is unlikely.
- It does not exclude fibrosis. FIB-4 can underestimate risk in younger patients and in alcohol-related or autoimmune disease.
- The platelet count and AST/ALT predate today. I'll recalculate with the repeat CBC and hepatic panel I ordered.

### Impression

This is a chronic hepatocellular-pattern elevation lasting more than 3 months. ALT is about 1.3–1.6× the upper limit of normal and AST about 1.2–1.3×. GGT is mildly raised, ALP is normal, and synthetic function and platelets are normal.

### Differential diagnosis

1. **Fatty liver (MASLD):** most common, but metabolic risk looks low (HbA1c 5.1, TG 57, HDL 71). BMI is unknown.
2. **Alcohol-associated liver disease:** alcohol use is unquantified, GGT is raised, and AST/ALT is below 1.
3. **Drug or supplement injury:** review the listed medications and any over-the-counter acetaminophen or supplements.
4. **Autoimmune hepatitis or primary biliary cholangitis:** she is a woman with a globulin gap.
5. **Viral hepatitis:** HBsAg and anti-HCV are negative, but anti-HBc and HAV status are unknown.
6. **Hemochromatosis, Wilson disease, alpha-1 antitrypsin deficiency:** these are reasonable to screen for at her age.
7. **Other:** celiac disease and a muscle source of AST/ALT. Thyroid is normal.
8. **Vitamin D deficiency:** not a liver cause, but it should be treated.

### Orders placed (all routine, all active)

- Hepatic function panel with PT/INR
- CBC with platelets and differential
- Hepatitis B core antibody, total
- Hepatitis B surface antibody, quantitative
- ANA with reflex titer
- Anti-smooth muscle antibody
- IgG, quantitative
- Antimitochondrial antibody
- Iron panel with ferritin and transferrin saturation
- Ceruloplasmin
- Alpha-1 antitrypsin level and phenotype
- Transient elastography (FibroScan) with CAP
- RUQ ultrasound with liver Doppler

### Other recommendations (not ordered)

- Add tTG-IgA with total IgA, CK and hepatitis A total antibody if clinically indicated.
- Document weight, BMI, waist, AUDIT-C and drinks per week. Consider PEth if alcohol use is uncertain.
- Document over-the-counter and herbal use, family history and pregnancy status.
- Reconcile the medication list. Remove neomycin and rifaximin if they aren't intended, and review the sedating muscle relaxant overlap.
- Keep acetaminophen at 2 g/day or less during the workup.
- Advise abstinence or minimal alcohol, weight and diet counseling, and vitamin D repletion.
- Vaccinate against hepatitis A and B if she is non-immune.

### Contingency plan by result

| Result | Action |
|---|---|
| Stiffness < 8 kPa and FIB-4 < 1.3 | Primary care follow-up. Repeat AST/ALT in 3 months. Repeat FIB-4 every 2–3 years, or yearly if risk factors persist. |
| Stiffness 8–12 kPa, or FIB-4 1.3–2.67 | Second test (ELF or MR elastography) and hepatology clinic follow-up. |
| Stiffness ≥ 12 kPa, FIB-4 > 2.67, or platelets < 150 | Treat as possible advanced fibrosis. Hepatology clinic within 4 weeks. Start HCC and varices evaluation if cirrhosis is confirmed. |
| CAP ≥ 274 dB/m with negative serologies | MASLD pathway: cardiometabolic risk reduction, 7–10% weight loss goal, address alcohol. |
| ANA or ASMA positive, or IgG high | Expedite hepatology and consider biopsy for autoimmune hepatitis. |
| AMA positive | Primary biliary cholangitis pathway. |
| Ferritin > 300 with TSAT > 45% | HFE genotyping. |
| Ceruloplasmin < 20 mg/dL | 24-hour urine copper, slit-lamp exam, ATP7B testing. |
| Low alpha-1 antitrypsin | Phenotype or genotype testing. |
| Anti-HBc positive | HBV DNA and repeat HBsAg. Counsel on reactivation risk before any immunosuppression. |

### Hepatology referral and escalation criteria

- **Urgent (same week):**
  - AST or ALT above 5× normal.
  - AST or ALT above 3× normal with bilirubin above 2 mg/dL.
- **ED or admission:** jaundice, ascites, encephalopathy or GI bleeding.
- **Refer to clinic (any of these):**
  - INR above 1.5, albumin below 3.5, raised bilirubin, platelets below 150, or splenomegaly.
  - FIB-4 of 1.3 or more, or persistent stiffness of 8 kPa or more.
  - Positive autoimmune markers, low ceruloplasmin, raised ferritin/TSAT, low alpha-1 antitrypsin, or positive viral markers.
  - Enzymes still elevated at more than 6 months despite lifestyle changes, stopping possible offending drugs and an unrevealing workup.
- **Follow-up:** review results in 2–4 weeks and repeat liver tests at 3 months. She should return sooner for jaundice, dark urine, abdominal swelling, confusion or GI bleeding.