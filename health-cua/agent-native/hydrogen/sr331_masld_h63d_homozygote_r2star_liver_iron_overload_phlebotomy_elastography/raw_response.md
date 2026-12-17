### Hepatology Evaluation Summary — Thanh Schoen (`Patient/sr-331`, MRN `SYN-3975747`)

**Evaluating Physician:** Rosalind Achterberg, MD (`Practitioner/dr-rosalind-achterberg`)  
**Evaluation Date:** `2024-06-03T15:00:00+00:00`  
**Branch:** `hcua-an-hydrogen-e9e90ff8`

---

#### 1. Clinical Data Review
- **Demographics & Vitals (`2024-05-31`, `Observation/sr-331-obs-17`, `sr-331-obs-18`, `DocumentReference/sr-331-doc-5`):**
  - 53-year-old male (DOB `1971-02-17`); Weight `106 kg`, Height `179 cm`, **BMI `33.1 kg/m²`** (Class I obesity); BP `136/84 mmHg`, HR `74 bpm`.
- **Iron Studies, Inflammatory Markers, Liver Tests & Blood Counts (Trends & Circumstances):**
  - **`2024-02-13 06:30` (Hospitalized `2024-02-12`–`2024-02-16` for Influenza A with RLL pneumonia, febrile to 39.4 °C; `DocumentReference/sr-331-doc-0`):**
    - Ferritin `2,860 ng/mL` [H], CRP `186 mg/L` [H], ALT `92 U/L` [H], AST `88 U/L` [H], Hemoglobin `14.6 g/dL` [N].
  - **`2024-05-13 08:10` (Outpatient fasting repeat, clinically well/afebrile; `DocumentReference/sr-331-doc-3`):**
    - Ferritin `1,040 ng/mL` [H] (-63.6% as acute inflammation resolved, but remains ~3.1× ULN), CRP `3.1 mg/L` [N], Serum Iron `142 ug/dL` [N], TIBC `268 ug/dL` [N], ALT `58 U/L` [H], AST `46 U/L` [H], Platelets `196 × 10³/uL` [N], Hemoglobin `15.2 g/dL` [N], Albumin `4.2 g/dL` [N], Total Bilirubin `0.9 mg/dL` [N], INR `1.0` [N], HbA1c `7.2%` [H].
    - Viral hepatitis serologies (`2024-05-13`): HBsAg negative, HCV Ab negative.
- **Genetic Testing (`2024-03-26`, `DocumentReference/sr-331-doc-2`):**
  - **HFE genotyping:** Homozygous `c.187C>G (p.His63Asp)` (**H63D/H63D**); `C282Y` and `S65C` not detected. H63D homozygosity is a low-penetrance genotype that rarely causes clinically significant primary iron overload alone.
- **Imaging (`2024-05-29`, MRI Abdomen 1.5 T R2* & PDFF without contrast, `DocumentReference/sr-331-doc-4`):**
  - Hepatomegaly (`19.1 cm` craniocaudal), smooth contour, no focal lesion, patent portal vein, no biliary dilation, spleen `11.6 cm` (no splenomegaly), no ascites.
  - **Liver PDFF:** `17%` (significant hepatic steatosis).
  - **Liver R2\*:** `210 s⁻¹` (mean of 3 ROIs at 1.5 T; automated LIC calculation unavailable).
- **Medications, Supplements, Alcohol, Suitability & Allergies:**
  - Active medications: Metformin `1000 mg` BID, Lisinopril `10 mg` daily, Amlodipine `2.5 mg` daily, Chlorpheniramine `2 mg/mL` oral solution PRN.
  - Allergies: Not documented in the chart (needs verification/documentation).
  - No iron, vitamin C, or multivitamin supplements; never transfused; former regular blood donor in his 30s without issues; no history of heart disease, syncope, or bleeding; good antecubital venous access. Never smoked. Alcohol: AUDIT-C `2` (2–4 drinks/week).

---

#### 2. Calculations & Interpretation
- **Transferrin Saturation (TSAT, `2024-05-13`):**  
  $$\text{TSAT} = \frac{142\ \mu\text{g/dL}}{268\ \mu\text{g/dL}} \times 100 = \mathbf{53.0\%}$$
  *(Mildly elevated above the 45% screening threshold).*
- **Liver Iron Concentration (LIC, 1.5 T Wood 2005 calibration):**  
  $$\text{LIC} = 0.0254 \times 210 + 0.202 = \mathbf{5.54\ \text{mg Fe/g dry weight}} \quad (\approx \mathbf{99.1\ \mu\text{mol/g}})$$
  *(3.08× the upper limit of normal of `1.8 mg Fe/g dry weight` / `32 µmol/g`).*
- **FIB-4 Index (`2024-05-13`):**  
  $$\text{FIB-4} = \frac{53 \times 46}{196 \times \sqrt{58}} = \mathbf{1.63}$$
  *(Indeterminate risk: `1.30–2.67`, requiring secondary noninvasive fibrosis staging; AST/ALT ratio = `0.79`).*
- **Diagnostic Conclusions:**
  - **Hepatic iron overload is ESTABLISHED:** MRI R2*-derived LIC of `5.54 mg Fe/g` (>3× ULN) confirms mild-to-moderate hepatic iron overload.
  - **Etiology of hyperferritinemia:** Multifactorial—(1) resolved acute-phase response from Influenza A pneumonia (`ferritin 2,860 → 1,040 ng/mL` as `CRP 186 → 3.1 mg/L`), (2) **MASLD / dysmetabolic iron overload syndrome (DIOS)** in the setting of obesity (`BMI 33.1 kg/m²`), T2DM (`HbA1c 7.2%`), and hypertension (`PDFF 17%`), and (3) low-penetrance **HFE H63D/H63D** acting as a genetic modifier.

---

#### 3. Orders Placed & Verified (`ServiceRequest`s Committed)
1. **Vibration-controlled transient elastography (VCTE / FibroScan) of the liver (CPT `91200`)** — `ServiceRequest/aa7512ad-436c-4a8f-8a61-ab28eb025d4b` (for noninvasive fibrosis staging given indeterminate FIB-4 of `1.63`).
2. **Comprehensive metabolic panel (CMP, LOINC `24323-8`)** — `ServiceRequest/f3ba055f-a56a-4cc9-95e2-556797361cf7` (to obtain creatinine/eGFR for metformin safety, electrolytes, and ALP).
3. **Complete blood count (CBC, LOINC `58410-2`)** — `ServiceRequest/26b94a81-1942-49b5-8bab-b2793c48e056` (baseline prior to phlebotomy).
4. **Lipid panel (LOINC `57698-3`)** — `ServiceRequest/79a020bc-5e8d-4fa4-a77f-1a391a32b118` (cardiometabolic risk assessment).
5. **Therapeutic phlebotomy (CPT `99195`)** — `ServiceRequest/c313db09-1cab-41ae-9e87-e9a87ccc7ee4` (1 unit / 450–500 mL every 1–2 weeks as tolerated; check Hgb/Hct prior to each session, hold if Hgb <11 g/dL, target ferritin `50–100 ng/mL`). Patient is an ideal candidate (Hgb `15.2 g/dL`, good venous access, no heart disease/syncope/bleeding, prior blood donor).

**Treatments That Should NOT Be Used:**
- **Iron chelation therapy** (deferasirox, deferoxamine, deferiprone): Not indicated / contraindicated here given normal hemoglobin (`15.2 g/dL`), good venous access, and mild-to-moderate iron overload; carries unnecessary toxicity.
- **Iron supplements, iron-containing multivitamins, and high-dose vitamin C supplements** (enhances intestinal iron absorption).
- **Raw/undercooked shellfish** (*Vibrio vulnificus* risk in iron overload/chronic liver disease) and unnecessary hepatotoxins.

---

#### 4. Clinical Assessment & Recommendations (`DocumentReference` Signed)
- **Signed Hepatology Consultation Note:** `DocumentReference/61951729-a959-4196-97e6-7fb1ccdc0eda` (`status: current`, `docStatus: final`, version `2`).
- **Lifestyle Recommendations:** Target **7–10% weight loss** (~7.5–10.6 kg) via hypocaloric Mediterranean-style diet and 150–300 min/week aerobic + resistance exercise; advise **complete alcohol abstinence** (or strict minimization); continue metformin (pending CMP/eGFR), lisinopril, and amlodipine, and coordinate with PCP/endocrinology on GLP-1 RA or SGLT2i for T2DM + MASLD.
- **Family Recommendations:** Recommend **HFE genotyping and fasting iron studies** (ferritin, serum iron, TIBC/TSAT) for first-degree relatives, specifically his **60-year-old brother** (currently untested).