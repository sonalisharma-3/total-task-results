I've reviewed the chart, calculated FIB-4, placed 4 orders and signed the assessment note in the EHR (`DocumentReference/e07a0749-1957-4eee-b316-72ba1a6a7916`). FIB-4 is about 1.2, which means low risk of advanced liver scarring (fibrosis). The large-looking liver is most likely a normal shape variant (Riedel's lobe), not a true enlarged liver.

**Gaps in the record:**
- The chart has no imaging reports or images. The ultrasound findings come from the hepatology eConsult note of 11/16/2023, and the earlier CT that showed the hypodensity isn't on file.
- That eConsult names the variant "Skoog's lobe" and "Quinones's lobe." These look like names swapped in when the record was de-identified, so I read them as Riedel's lobe.
- There is no platelet count from 11/2023. FIB-4 uses the 04/2023 count (262).
- I have no local file access, so the text below is the deliverable for `/workspace/output/liver_gb_assessment.txt`.

---

## LIVER / GALLBLADDER ASSESSMENT — MRN7805745017
**Date:** 2023-11-26 · **Author:** Dr. Oliver Clark, Internal Medicine

### Patient
- 67-year-old woman.
- History: papillary thyroid cancer (pT1aN1b), treated with total thyroidectomy in 2018 and radioactive iodine in 2019; now on levothyroxine 137 mcg. Also Hashimoto's thyroiditis, mild asthma, osteopenia, and a known liver cyst (K76.89).
- BMI 21.1 (61.2 kg), after about 5% intentional weight loss.
- Drinks about 1 glass of wine a few days a week.
- Supplements: vitamin E, CoQ10, evening primrose oil, fish oil, multivitamin, vitamin D3, digestive enzymes.
- Allergies (from clinic notes; no formal allergy record): aspirin (face and mouth swelling), quinolones, fexofenadine.

### Data
**Abdominal ultrasound, 11/08/2023** (done for a liver hypodensity seen on an earlier CT):
- Enlarged liver versus an anatomic variant (Riedel-type lobe).
- Gallbladder polyps up to 5 mm.
- Small amount of fluid around the gallbladder (pericholecystic fluid).
- Incidental kidney findings: mild left caliectasis and a right renal cyst with a 4 mm stone or milk of calcium. The urology eConsult (11/14/2023) said no further workup is needed.

**Liver tests:**

| Date | AST | ALT | Alk phos | Total bilirubin | Albumin |
|---|---|---|---|---|---|
| 11/16/2023 | 28.2 | 36.5 | 68 | 0.3 | 4.03 |
| 04/2023 | 29.7 | 33.7 | 60 | 0.5 | 4.64 |

- Total protein 7.1 on 11/16/2023.
- ALT has ranged 17–48 since 2006 (peak 48 in 2012).

**Blood counts:** platelets 262 K/µL (04/2023), stable at 247–288 since 2006. Hemoglobin 12.9.

**Hepatitis tests:**
- Hepatitis B surface antigen negative (04/2023).
- Hepatitis C antibody negative (11/2017).
- No hepatitis B core antibody on file.
- Ferritin 77 (2012).

**Other:** eGFR 80, creatinine 0.79, A1c 5.5, triglycerides 61.

### FIB-4 score
Formula: (age × AST) / (platelets × √ALT)
- With 11/2023 AST and ALT: (67 × 28.2) / (262.5 × 6.05) = **1.19**
- With the 04/2023 panel: (67 × 29.7) / (262.5 × 5.80) = **1.31**
- The hepatology eConsult reported 1.18.

**Interpretation:** low risk of advanced fibrosis.
- For patients 65 and older, the low-risk cutoff is below 2.0; she is also under the standard 1.3 cutoff.
- Other signs agree: normal platelets, albumin and bilirubin; AST lower than ALT; no signs of chronic liver disease.
- Liver stiffness testing (elastography) isn't needed now.

### Assessment and plan

**1. Abnormal liver imaging (R93.2): low-density spot on CT, "enlarged liver" on ultrasound**
- The enlargement most likely reflects Riedel's lobe, a tongue-shaped downward extension of the right lobe that is common in slim older women. True liver enlargement is unlikely because:
  - liver function and bilirubin are normal;
  - platelets are normal and FIB-4 is low;
  - nothing suggests congestion or an infiltrating process.
- Ultrasound can't reliably tell a variant from a mass. The CT spot (probably the known simple cyst) still needs to be characterized, especially given her history of cancer.
- **Ordered:** CT abdomen with and without IV contrast, multiphase liver protocol (`ServiceRequest/5b67de48…`). Kidney function is fine for contrast.
- If contrast can't be given or the CT is unclear, get an MRI of the liver with and without contrast.
- If the CT shows Riedel's lobe and a simple cyst, no further liver imaging is needed.
- If it shows something else (solid lesion, true enlargement, fatty liver, cirrhotic shape), arrange an in-person visit and a hepatology referral.

**2. Gallbladder polyps, multiple, up to 5 mm (K82.4)**
- She has no symptoms and no primary sclerosing cholangitis (PSC). Polyps this small carry very low cancer risk and are often cholesterol pseudopolyps. Surgery isn't indicated.
- The small fluid collection around the gallbladder means little without right-upper-belly pain or fever. The CT will look at it again.
- **Ordered:** abdominal ultrasound in 12 months, targeted 11/08/2024 (`ServiceRequest/9269bc7a…`).
- If the polyps stay at 5 mm or less, stop surveillance.
- Refer to surgery if any polyp:
  - grows by 4 mm or more;
  - reaches 6–9 mm and she has risk factors;
  - reaches 10 mm or more;
  - is sessile (flat-based) or comes with gallbladder wall thickening.
- She should seek care for right-upper-belly pain, fever or jaundice.

**3. Mildly raised ALT (36.5)**
- This is above the ACG upper limit for women (about 25–33); the lab didn't report its own range. It is less than twice the upper limit, and it is the only abnormal liver test, with normal synthetic function.
- Possible causes: alcohol, supplements (vitamin E, enzymes, herbal products), thyroid replacement status, or metabolic fatty liver (less likely given her BMI, triglycerides and A1c).
- A big workup isn't needed yet; recheck first.
- **Ordered:** hepatic function panel and CBC, targeted 01/08/2024 (`ServiceRequest/7fa91252…` and `45b16cd0…`). The CBC updates the platelet count so FIB-4 can be recalculated.
- Advise her to:
  - cut back on alcohol;
  - stop non-essential supplements until the recheck;
  - keep acetaminophen under 2 g a day.
- **If ALT is still high:**
  - Hepatitis B tests (surface antigen, core antibody, surface antibody).
  - Hepatitis C antibody, last done in 2017, with hepatitis C RNA if positive.
  - Ferritin, iron and transferrin saturation; TSH; GGT.
  - Consider autoimmune liver tests (ANA, ASMA, IgG) given her autoimmune history, and a celiac test (tTG-IgA).
  - Refer to hepatology and consider elastography if ALT stays high more than 6 months or goes above twice the upper limit.

**4. Incidental kidney findings**
- Handled by the urology eConsult; no further workup.

### Follow-up
- Review the CT result when it's available and tell the patient.
- Visit after the repeat labs.
- Confirm she has no contrast allergy when the CT is scheduled.