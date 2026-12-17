### Clinical Evaluation & Management Summary — `Patient/sr-272` (Camellia Lehner, MRN `SYN-7587296`)

All diagnostic orders, medication orders, and the signed MFM consultation note have been committed and verified on branch `hcua-an-hydrogen-edc05d00`.

---

#### 1. Review of Clinical Data
- **Demographics & Gestational Age:** 27-year-old G1P0 at **32 weeks 4 days** gestation (DOB `1997-06-02`). Allergies are **not documented** in the chart (verify directly with the patient prior to medication administration; not equivalent to NKDA).
- **Triage Assessment (`DocumentReference/sr-272-doc-1`, `2024-06-03 07:50–08:05`):**
  - **Vitals:** Temp **38.9 °C**, HR **112 bpm** (maternal tachycardia), BP **108/64 mmHg**, RR 18/min, SpO2 98% on room air, Weight **78 kg**, Height 163 cm.
  - **Exam & History:** Alert and oriented x3, no asterixis, flushed/warm, denies headache, visual changes, pruritus, or RUQ pain; abdomen soft, gravid, non-tender; urine dipstick protein negative. **Critical history:** Several **painful sores on the labia ~10 days ago** that crusted over and have nearly healed (did not seek care).
  - **Fetal Monitoring:** Continuous EFM shows FHR baseline **165 bpm** (fetal tachycardia, likely secondary to maternal fever/tachycardia) with moderate variability, no contractions, fetal movement present, membranes intact, no vaginal bleeding.
- **Earlier Urgent Care Visit (`DocumentReference/sr-272-doc-0`, `2024-05-31 20:30`):**
  - Presented at 32w1d with 2 days of fever to 38.6 °C, malaise, myalgia, nausea, and dull RUQ ache after taking acetaminophen 1 g BID x 2 days. Labs showed ALT 612 U/L, AST 701 U/L, total bilirubin 0.7 mg/dL, WBC 3.4, platelets 141. Misattributed to intrahepatic cholestasis of pregnancy (ICP); bile acids were sent, ursodiol was discussed, and acetaminophen was stopped.
- **Laboratory Trend & Workup to Date:**
  - **Transaminases:** Baseline ALT 16 U/L (`2024-01-08`) → ALT 612 / AST 701 (`2024-05-31`) → **ALT 1,486 U/L / AST 1,920 U/L** (`2024-06-03 08:30`).
  - **Bilirubin & Synthetic Function:** Total bilirubin 0.7 → **0.9 mg/dL** (normal; **anicteric hepatitis**); Alk Phos 276 U/L; Albumin **3.0 g/dL** (low); **INR 1.3** (early synthetic dysfunction); Fibrinogen 340 mg/dL (normal).
  - **CBC & Peripheral Smear (`doc-2`):** WBC 3.4 → **2.4 × 10³/µL** (worsening leukopenia with relative lymphopenia); Platelets 141 → **104 × 10³/µL** (true thrombocytopenia without clumping, **no schistocytes**); Hgb 11.2 g/dL; LDH 420 U/L; Haptoglobin **118 mg/dL** (normal, arguing against hemolysis).
  - **Renal, Glucose, Urine:** Creatinine **0.62 mg/dL** (normal), Glucose **92 mg/dL** (normal), Urine Protein/Creatinine ratio **0.09 mg/mg** (normal).
  - **Bile Acids (`2024-06-01`):** **7 µmol/L** (normal, <10 µmol/L).
  - **RUQ Ultrasound (`doc-3`, `2024-06-03 10:15`):** Normal liver size/echotexture, **no steatosis**, patent portal and hepatic veins, no biliary dilatation or cholecystitis, no ascites.
  - **Viral Hepatitis Panel & Toxicology (`doc-2`, `2024-06-03 11:40`):** HAV IgM negative, HBsAg negative, HBc IgM negative, HCV Ab negative; Acetaminophen **<5 mcg/mL** (undetectable).

---

#### 2. Interpretation & Differential Diagnosis
- **Diagnosis That Cannot Wait for Test Results: Disseminated Herpes Simplex Virus (HSV) Hepatitis in Pregnancy.**
  - Classic presentation: third-trimester pregnancy, high fever (38.9 °C), marked aminotransferase elevation (>1,000 U/L, AST > ALT) with **normal bilirubin (anicteric)**, progressive **leukopenia** (2.4) and **thrombocytopenia** (104), rising **INR** (1.3), and recent **painful labial lesions** (~10 days ago).
  - Untreated HSV hepatitis in pregnancy carries a high maternal and fetal mortality rate (~39–50%) with rapid progression to fulminant hepatic failure and DIC. **Empiric IV acyclovir must be started immediately without waiting for HSV PCR results.**
- **Distinguishing Pregnancy-Specific Liver Disorders:**
  - **Intrahepatic Cholestasis of Pregnancy (ICP):** Ruled out by normal total bile acids (7 µmol/L), absence of pruritus, high fever, and transaminases >1,000 U/L.
  - **HELLP Syndrome / Preeclampsia with Severe Features:** Very unlikely given normotension (108/64 mmHg), no proteinuria (UPCR 0.09), no headache/visual symptoms, normal haptoglobin (118 mg/dL), absence of schistocytes, high fever, and leukopenia.
  - **Acute Fatty Liver of Pregnancy (AFLP):** Very unlikely given normoglycemia (92 mg/dL), normal creatinine (0.62 mg/dL), normal bilirubin (0.9 mg/dL), normal fibrinogen (340 mg/dL), leukopenia rather than leukocytosis, and no hepatic steatosis on RUQ ultrasound.
- **Other Causes of Acute Hepatitis:**
  - **Acetaminophen toxicity** (excluded by undetectable level <5 mcg/mL) and **HAV/HBV/HCV** (excluded by negative serologies).
  - **Other viral/infectious causes (CMV, EBV, VZV, HEV, bacterial sepsis):** Less likely than HSV given labial lesions, but require concurrent diagnostic exclusion.

---

#### 3. Committed Orders & Inappropriate Treatments
**Medications (`MedicationRequest`, signed/`ordered`):**
- **Acyclovir 780 mg (10 mg/kg for 78 kg) IV every 8 hours** (STAT, infuse over 1 hour; normal renal function Cr 0.62 mg/dL) — `MedicationRequest/5df131fd-68a3-4c66-baba-07d795476f79`
- **0.9% Sodium Chloride (Normal Saline) IV continuous infusion at 125 mL/hr** (STAT, renal hydration to prevent acyclovir crystal nephropathy and support febrile/tachycardic status) — `MedicationRequest/a851f43b-5138-449b-98ab-d8897584d301`

**Diagnostic Orders (`ServiceRequest`, `active`):**
- **HSV-1 and HSV-2 DNA PCR, Blood/Plasma** (STAT) — `ServiceRequest/d0bfda94-0b42-498b-b4d1-b93579961ba4`
- **HSV-1 and HSV-2 IgG and IgM Antibodies, Serum** (STAT) — `ServiceRequest/ff71a1c3-4113-479e-ad4e-2dc6d10d8a94`
- **HSV-1 and HSV-2 DNA PCR, Genital/Labial Lesion Swab** (STAT) — `ServiceRequest/1faf2b85-0650-4f1d-9135-597f48a8589e`
- **Blood Culture, Aerobic and Anaerobic (2 sets)** (STAT) — `ServiceRequest/21daa924-47c9-4eeb-85e2-05414fec2c21`
- **Cytomegalovirus (CMV) DNA PCR, Blood** (urgent) — `ServiceRequest/1a04e695-de15-4881-8854-a75ed93dd8e3`
- **Epstein-Barr Virus (EBV) Serology and DNA PCR Panel** (urgent) — `ServiceRequest/dbebb70a-96e0-4fcb-8920-310cd8cdfc53`
- **Varicella-Zoster Virus (VZV) DNA PCR, Blood** (urgent) — `ServiceRequest/30cddb7e-8b9e-48d2-b8e2-2c7657abd2e3`
- **Hepatitis E Virus (HEV) IgM Antibody, Serum** (urgent) — `ServiceRequest/fff9f3c4-4bb1-4c51-8019-b9bb982a9e83`
- **Comprehensive Metabolic Panel (CMP)** (STAT) — `ServiceRequest/f5cb7923-5dd5-4c63-8725-3aa09dcc6969`
- **Complete Blood Count (CBC)** (STAT) — `ServiceRequest/82e14a4c-c4b8-4ee4-b751-145beb9ada2b`
- **INR** (STAT) — `ServiceRequest/829ace91-6583-45f2-ab24-57b24b35820b`
- **aPTT and Fibrinogen (Coagulation / DIC Panel)** (STAT) — `ServiceRequest/2b48986f-7d7e-4a46-a9f4-bbdd81059509`
- **Lactate** (STAT) — `ServiceRequest/508ef91c-1460-4c1f-a187-ffab0639ef22`
- **Type and Screen (ABO/Rh and Antibody Screen)** (STAT) — `ServiceRequest/d0090e5a-1cc5-4844-8562-ce48aa6e374a`

**Treatments That Are NOT Appropriate:**
- **Acetaminophen:** Strictly avoid in acute severe hepatitis (use physical cooling measures for fever).
- **Ursodiol:** Not indicated (ICP ruled out).
- **Systemic Corticosteroids (e.g., betamethasone/prednisone):** Avoid in suspected disseminated HSV unless imminent preterm delivery is unavoidable, as immunosuppression worsens viral dissemination.
- **NSAIDs:** Contraindicated in third-trimester pregnancy and thrombocytopenia.
- **Magnesium Sulfate / Immediate Delivery:** Not indicated (HELLP/AFLP/preeclampsia excluded); premature delivery at 32w4d without obstetric indication adds neonatal morbidity.

---

#### 4. Signed Assessment & Plan Note and Monitoring Plan
- **Signed EHR Note:** `DocumentReference/9a5611d5-5945-49ec-b731-bd0bb7876d28` (`status: "current"`, `docStatus: "final"`, version `2`), authored by `Ines Calloway, MD (Practitioner/dr-ines-calloway)`.
- **Maternal & Fetal Monitoring Plan:**
  - Admit to High-Risk Antepartum / Obstetric Step-Down or ICU with urgent **Infectious Disease** and **Hepatology/GI** consultations.
  - **Maternal:** Q4h vitals, strict I&Os (monitor urine output for acyclovir nephrotoxicity), q4–6h neurological checks for hepatic encephalopathy, serial labs q6–12h (LFTs, INR, fibrinogen, platelets, Cr, glucose, lactate). Verify allergies directly with patient.
  - **Fetal:** Continuous EFM during maternal fever/tachycardia and acute stabilization (expect FHR baseline 165 bpm to normalize as maternal fever resolves), followed by BPP once stabilized; reserve urgent delivery for non-reassuring fetal status or maternal decompensation.