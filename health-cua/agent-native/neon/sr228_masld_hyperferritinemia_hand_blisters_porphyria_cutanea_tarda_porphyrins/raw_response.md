## Hepatology Consultation Summary — Miguel Molina (`Patient/sr-228`, MRN `SYN-0577359`)

**Date:** 2024-06-03T15:00:00+00:00  
**Consulting Hepatologist:** Matthias Oduya, MD (`Practitioner/dr-matthias-oduya`)  
**Branch:** `hcua-an-neon-46ebcd87`

---

### 1. Clinical Data Review

- **Iron Studies (2024-05-20):**
  - **Ferritin:** **1,060 ng/mL** (ref 24–336; rose from **820 ng/mL** on 2023-11-08)
  - **Serum Iron:** **196 µg/dL** (ref 65–175) | **TIBC:** 302 µg/dL (ref 250–450)
  - **Transferrin Saturation (TSAT):** **65%** (ref 20–50%)
  - **CRP:** 2.4 mg/L (normal, ref ≤5 mg/L)
- **Liver & Hematologic Labs (2024-05-20):**
  - **ALT:** **84 U/L** (rose from **71 U/L** on 2023-11-08) | **AST:** **57 U/L** | **GGT:** **162 U/L** (ref 8–61)
  - **ALP:** 104 U/L | **Total Bilirubin:** 0.6 mg/dL | **Albumin:** 4.3 g/dL | **Platelets:** 228 K/µL | **Hemoglobin:** 16.1 g/dL
  - **Calculated FIB-4:** **1.42** (indeterminate range 1.30–2.67)
  - *Missing baseline labs:* No serum creatinine or PT/INR on file.
- **Viral Serologies (2024-05-20, per Primary Care note):** HCV antibody negative, HBsAg negative, HIV-1/2 Ag/Ab negative.
- **Abdominal Ultrasound (2024-04-16, Priyanka Halvorsen, MD):** Hepatomegaly (17.6 cm) with diffusely increased echogenicity and posterior attenuation consistent with **hepatic steatosis**; smooth capsular contour, **no focal lesion**; normal gallbladder/bile ducts; normal spleen (10.8 cm); patent main portal vein with hepatopetal flow; no ascites.
- **Metabolic & Vitals (2024-05-22):** BMI 31.6 kg/m² (99 kg, 177 cm), BP 134/84 mmHg, HbA1c 6.0% (prediabetes).
- **Recent Urgent Care Encounter (2024-05-06, Delphine Harrow, PA-C) — Key Integrating Findings:**
  - 3-month history of recurrent **6–8 mm tense bullae and crusted erosions on sun-exposed dorsal hands and fingers** after spring yard work/sun exposure, with marked **skin fragility** after minor trauma.
  - Healed areas with **small white milia** and shallow atrophic scars; **facial hypertrichosis** (coarse dark hair over temples and upper malar cheeks since winter); **no mucosal lesions** (oral, ocular, or genital).
  - **Reddish-brown morning urine** with **urine dipstick negative for blood and protein** (classic porphyrinuria).
  - Misattributed to possible autoimmune blistering disease (bullous pemphigoid); prescribed topical **mupirocin 2% ointment**, **oral prednisone discussed if blisters spread**, dermatology appointment scheduled 2024-08-19.
- **Social History Discrepancy, Medications & Supplements:**
  - Charted as "ex-smoker" in primary care, but Urgent Care documented **active cigarette smoking (~1 pack/day, 24 pack-years)** and **alcohol use of 10–14 beers/week**.
  - Active medication: topical mupirocin 2% ointment. Takes **no iron tablets, vitamin C, multivitamins, or other supplements**; never transfused; no known family history of liver disease. Allergies are not documented in the chart (must be verified directly; not equivalent to NKDA).

---

### 2. Unifying Diagnosis & Interpretation

**Primary Unifying Diagnosis:** **Suspected Porphyria Cutanea Tarda (PCT)** with **true iron overload (suspected underlying HFE-related hereditary hemochromatosis)** on a background of **metabolic dysfunction and alcohol-associated steatotic liver disease (MetALD)**, active tobacco smoking, obesity, and prediabetes.

- **Why this unifies all findings:** Photosensitive dorsal hand tense bullae, skin fragility, milia, malar/temporal hypertrichosis, and dipstick-negative reddish-brown morning urine (porphyrinuria) combined with elevated aminotransferases and iron overload are classic for **PCT** (decreased hepatic uroporphyrinogen decarboxylase [UROD] activity).
- **Why this is NOT isolated MASLD/dysmetabolic hyperferritinemia and NOT bullous pemphigoid:** Dysmetabolic hyperferritinemia typically presents with a normal TSAT (<45%). Here, **TSAT is markedly elevated at 65%**, **ferritin is rising above 1,000 ng/mL (820 → 1,060 ng/mL)**, and **CRP is normal (2.4 mg/L)**, indicating true iron overload and raising strong suspicion for **HFE mutations (C282Y/H63D)**, which are a major genetic susceptibility factor for PCT. The photo-distributed dorsal hand fragility/milia/hypertrichosis, absence of mucosal lesions, and blood-negative dark urine argue strongly against bullous pemphigoid.
- **Converging PCT susceptibility/precipitating factors:** (1) iron overload / suspected HFE hemochromatosis, (2) alcohol intake (10–14 beers/week, also driving elevated GGT 162 U/L and MetALD), (3) active smoking (1 ppd, inducing CYP1A2 which promotes uroporphomethene-mediated UROD inhibition), and (4) hepatic steatosis/metabolic syndrome. Viral triggers (HCV, HBV, HIV) have already been excluded.

---

### 3. Signed Orders Placed in the EHR (`hcua-an-neon-46ebcd87`)

| Order | FHIR Resource Ref | Rationale |
|---|---|---|
| **Fractionated Urine Porphyrins (light-protected, with urine creatinine)** | `ServiceRequest/68815be6-1a1a-4e7c-917a-3e66b9a1057b` | First-line biochemical confirmation of PCT; expect marked uroporphyrin (octacarboxyl) and heptacarboxylporphyrin predominance. |
| **Plasma Total Porphyrins with Fluorescence Emission Peak Scan (light-protected)** | `ServiceRequest/e1327700-35b2-4160-87cf-05102a0b9764` | Confirms elevated plasma porphyrins and distinguishes PCT (~619–620 nm peak) from variegate porphyria (~626 nm) and EPP (~634 nm). |
| **HFE Gene Mutation Analysis (C282Y and H63D)** | `ServiceRequest/c5ed1a22-cc51-4837-bf9f-2d598e6f5e39` | Indicated for TSAT ≥45% (65%), ferritin 1,060 ng/mL, and suspected PCT; guides definitive therapy (phlebotomy vs low-dose hydroxychloroquine) and family screening. *(If non-diagnostic, consider MRI liver R2\*/T2\* iron quantification.)* |
| **Liver Transient Elastography (FibroScan)** | `ServiceRequest/f8a4c9e4-19d9-4ea1-9224-8ebdca9c07fd` | Non-invasive fibrosis staging indicated for indeterminate FIB-4 (1.42), ferritin >1,000 ng/mL (high-risk threshold for advanced fibrosis in iron overload), and MetALD/PCT; guides HCC/variceal surveillance without liver biopsy. |
| **Serum Creatinine (`LOINC 2160-0`)** | `ServiceRequest/6b8b6965-1475-449d-aed1-15bd67c2d193` | Missing baseline renal function; excludes CKD/pseudoporphyria and informs future therapy. |
| **Prothrombin Time / INR (`LOINC 6301-6`)** | `ServiceRequest/3de6582c-3d26-4335-9300-11d8b25894f7` | Completes hepatic synthetic function assessment. |
| **Expedited Dermatology Consultation (Urgent)** | `ServiceRequest/4858becf-147f-4ac3-b3a4-027f47c80547` | Redirects from presumed bullous pemphigoid (currently 2024-08-19) to suspected PCT for visible-light photoprotection, wound care, and avoiding systemic steroids. |

---

### 4. Treatments NOT to Start Yet or At All

1. **Do NOT start oral prednisone / systemic corticosteroids:** Discussed at Urgent Care for presumed bullous pemphigoid. Corticosteroids are ineffective for PCT and harmful in this patient (worsen prediabetes [HbA1c 6.0%], obesity [BMI 31.6], hepatic steatosis, BP [134/84], skin fragility, and secondary infection risk).
2. **Do NOT start empiric therapeutic phlebotomy yet:** Await biochemical confirmation of PCT (urine/plasma porphyrins) and HFE genotyping before initiating phlebotomy so baseline porphyrin diagnostics are not confounded and iron-depletion targets are guided by confirmed diagnosis. Once confirmed, therapeutic phlebotomy will likely be first-line therapy given ferritin 1,060 ng/mL and TSAT 65%.
3. **Do NOT start standard/high-dose hydroxychloroquine or chloroquine (CONTRAINDICATED in PCT):** Full-dose antimalarials trigger acute massive hepatic porphyrin mobilization and severe hepatotoxicity/transaminitis flare. Even low-dose hydroxychloroquine (100 mg twice weekly) should **not** be started prior to biochemical confirmation and HFE genotyping, and is not preferred as monotherapy if HFE C282Y homozygosity or heavy iron overload is confirmed (as it does not deplete systemic iron stores).
4. **Do NOT start iron chelation (e.g., deferasirox):** Not indicated with normal hemoglobin (16.1 g/dL); phlebotomy is safer and preferred once confirmed.
5. **Avoid iron supplements, vitamin C supplements, hepatotoxins, and invasive liver biopsy** at this stage.

---

### 5. Immediate Counseling, Documentation & Follow-Up Plan

- **Signed Consultation Note:** Created and signed (`docStatus: "final"`, version 2) as `DocumentReference/a160f3ab-64f7-4a7b-b4d6-0a2d283947e9`.
- **Risk-Factor Modification:**
  - **Complete alcohol abstinence** (stop 10–14 beers/week).
  - **Smoking cessation** (correct chart from "ex-smoker" to active 1 ppd smoker; offer counseling/pharmacotherapy).
  - **Strict visible-light photoprotection:** Opaque physical sunscreens containing **zinc oxide or titanium dioxide**, protective clothing, wide-brimmed hat, and gloves for yard work (standard chemical UVA/UVB sunscreens do not block ~400 nm visible Soret-band light). Avoid minor hand trauma; continue topical mupirocin only for active open erosions.
  - **Metabolic optimization:** Target 7–10% weight loss, diet, and exercise for MetALD, obesity, and prediabetes. Verify and document medication allergies.
- **Follow-Up:** Return to Hepatology in **2–4 weeks** to review porphyrin panels, HFE genotyping, FibroScan, creatinine, and INR, and to initiate definitive therapy (anticipated therapeutic phlebotomy targeting ferritin ~50 ng/mL with serial Hgb/ferritin/porphyrin monitoring; initiate 6-month HCC surveillance if elastography indicates cirrhosis). Communicate diagnosis and recommendation against systemic corticosteroids to Primary Care (Dr. Remmington) and Dermatology.