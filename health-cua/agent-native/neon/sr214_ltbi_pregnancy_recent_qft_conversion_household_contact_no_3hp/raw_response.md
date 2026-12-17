### Infectious Diseases Consultation Summary — Patient `sr-214` (MRN `SYN-5012125`, Leon Powlowski)

#### 1. Clinical Data Review
- **Patient**: 36-year-old female, G2P1, second-trimester intrauterine pregnancy (~22 weeks gestation; 19w1d on 2024-05-14, EDD 2024-10-07), weight 66 kg, plans to breastfeed postpartum.
- **TB Exposure**: Household contact of her brother-in-law diagnosed 2024-04-22 with **smear-positive cavitary pulmonary tuberculosis** (lived in her home Jan–Apr 2024). County health department letter (2024-05-06) confirmed the source isolate is **pan-susceptible** (susceptible to isoniazid, rifampin, ethambutol, and pyrazinamide).
- **QuantiFERON-TB Gold Plus (IGRA)**:
  - Prior (2023-03-14, pre-employment childcare screen): **Negative** — TB1-nil `0.04 IU/mL`, TB2-nil `0.02 IU/mL` (ref ≤0.35).
  - Current (2024-05-21): **Strongly positive** — TB1-nil `1.86 IU/mL`, TB2-nil `2.41 IU/mL`, nil `0.07 IU/mL`.
- **Symptoms & Exam**: Completely asymptomatic (2024-05-14 CNM note; 2024-05-28 ID RN intake) — no cough, fever, chills, night sweats, hemoptysis, dyspnea, or weight loss; afebrile (`36.7°C`), lungs clear bilaterally. No peripheral neuropathy, seizures, liver disease, or alcohol/tobacco/illicit drug use.
- **Chest Imaging (2024-05-22)**: PA and lateral chest radiograph with abdominal lead shielding — **Normal**; lungs clear, no consolidation, cavity, nodule, upper-lobe scarring, hilar/mediastinal adenopathy, or pleural effusion.
- **Labs**:
  - Hepatic panel (2024-05-21): Normal — ALT `17 U/L` (7–35), AST `20 U/L` (10–35), total bilirubin `0.4 mg/dL` (0.2–1.2).
  - Hemoglobin (2024-05-21): `11.7 g/dL`.
  - Prenatal serologies (2024-01-29): HIV Ag/Ab nonreactive, HBsAg negative, HCV Ab negative.
- **Medications & Allergies**: Takes **only** a prenatal multivitamin with 1 mg folic acid PO daily (explicitly denies anticonvulsants, antiretrovirals, or herbal products). Allergies are **not formally documented** in the EHR (must be verified and documented prior to dispensing).

---

#### 2. Clinical Assessment & Timing
- **Interpretation**: **Recently acquired latent tuberculosis infection (LTBI)**, demonstrated by documented IGRA conversion (negative 2023-03-14 → strongly positive 2024-05-21) after prolonged household exposure to smear-positive cavitary pulmonary TB.
- **Active TB Exclusion**: **Adequately excluded** by negative symptom screen and normal PA/lateral shielded chest radiograph (2024-05-22). Sputum AFB smears/cultures are not indicated.
- **Treatment Timing — Start NOW (Do NOT Defer Postpartum)**: Although LTBI therapy in pregnancy may be deferred until 2–3 months postpartum for low-risk women, **immediate treatment during pregnancy is recommended** for high-risk pregnant contacts — specifically **recent infection/IGRA conversion after close household exposure to smear-positive cavitary TB**, where progression risk is highest in the first 1–2 years. Delaying until 2–3 months postpartum (~Dec 2024–Jan 2025) would defer therapy by 6–7 months during peak progression risk, endangering both mother and neonate.

---

#### 3. Regimen Selection & Regimens Avoided
- **Selected Regimen**: **4R — Rifampin 600 mg (two 300 mg capsules) PO once daily for 4 months (120 doses)** (10 mg/kg/day up to 600 mg/day; weight 66 kg → 600 mg daily).
  - **Rationale**: CDC/NTCA 2020 preferred short-course rifamycin-based regimen; safe in pregnancy and breastfeeding; significantly lower hepatotoxicity than isoniazid (critical given elevated INH hepatotoxicity risk in pregnancy and the first 3 months postpartum); 4-month course finishes ~2024-10-03 (near EDD 2024-10-07, prior to the postpartum hepatotoxicity window) with higher completion rates; source isolate is rifampin-susceptible; no CYP450 drug-drug interactions on current medications.
- **Regimens Avoided**:
  - **3HP (Isoniazid + Rifapentine weekly × 3 months)**: Avoided — rifapentine is **not recommended in pregnancy** due to insufficient safety data.
  - **6H or 9H (Isoniazid 300 mg daily + Pyridoxine 25–50 mg daily)**: Acceptable alternative in pregnancy (always with pyridoxine), but avoided as first-line due to higher hepatotoxicity risk during pregnancy/postpartum, longer duration extending into the postpartum period, and lower completion rates.
  - **3HR (Isoniazid + Rifampin daily + Pyridoxine × 3 months)**: Safe in pregnancy, but avoided in favor of 4R to prevent unnecessary isoniazid exposure and added hepatotoxicity risk.
  - **Pyrazinamide-containing regimens (e.g., 2RZ)** & **Fluoroquinolones**: Avoided/contraindicated for LTBI and in pregnancy.

---

#### 4. Monitoring Plan & Care Coordination
- **Lab Monitoring**: Baseline LFTs are normal. Ordered **Comprehensive Metabolic Panel (CMP)** for **monthly hepatic monitoring** (ALT, AST, total bilirubin) starting at 4 weeks and monthly through completion (and immediately if symptomatic), as pregnancy is a CDC indication for periodic LFT monitoring. Hold rifampin if ALT/AST >3× ULN with symptoms or >5× ULN asymptomatic.
- **Clinical Monitoring & Counseling**: Monthly clinical follow-up for adherence, hepatotoxicity symptoms (anorexia, nausea/vomiting, RUQ pain, dark urine, jaundice), rash/fever/bruising, or new TB symptoms; harmless orange-red body fluid discoloration (may stain soft contact lenses); CYP450 interaction precautions (check before any new Rx/OTC/herbal meds; reduced hormonal contraception efficacy postpartum); alcohol abstinence; compatible with breastfeeding; routine neonatal IM vitamin K prophylaxis at delivery; verify and document drug allergies prior to dispensing.
- **Coordination**: Report LTBI diagnosis, normal chest radiograph, and 4R initiation to the county health department TB control program; share plan with Obstetrics (Rosalind Ekwueme, CNM).

---

#### 5. Persisted EHR Deliverables (Branch `hcua-an-neon-8e5c2533`)
1. **Signed Medication Order**: `MedicationRequest/dee986d0-8601-47a3-98f0-979a7249a81f` — **Rifampin 300 MG Oral Capsule**, 600 mg (two 300 mg capsules) PO once daily for 4 months (120 days), requester `Practitioner/dr-marisol-achterberg`, lifecycle `ordered`.
2. **Signed Laboratory Order**: `ServiceRequest/11e4fd98-9094-4b39-8a20-8d1c91ec7b47` — **Comprehensive metabolic panel (CMP)** (LOINC `24323-8`), status `active`, for monthly hepatic monitoring.
3. **Signed Consultation Note**: `DocumentReference/cc125dbd-5858-44af-8c50-b714a11f940f` — Infectious Diseases Consultation Note (`status: current`, `docStatus: final`, version `2`), authored and signed by Marisol Achterberg, MD (`Practitioner/dr-marisol-achterberg`).
4. **Inbox Check**: Confirmed 0 open `Task` inbox items exist on this branch.