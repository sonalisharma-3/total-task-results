I have completed the infectious diseases evaluation for **Rosa Colón** (`Patient/sr-242`, MRN `SYN-4790974`), placed all recommended signed diagnostic orders, and signed the Infectious Diseases consultation note in the EHR on branch `hcua-an-neon-af425dcb`.

---

### 1. Clinical Data Reviewed
- **Demographics & Pregnancy Status:** 36-year-old female (DOB `1987-12-12`), G2P1 intrauterine pregnancy at **13 weeks 0 days gestation** on `2024-06-03` (LMP `2024-03-04`, dating ultrasound concordant; 11 weeks at prenatal intake on `2024-05-20`).
- **Screening Result:** Reactive *Trypanosoma cruzi* antibody screen on a blood donation dated `2024-05-06` (Regional Blood Center notification letter dated `2024-05-14`; unit discarded and permanent donor deferral placed).
- **Exposure History:** Born in rural **Cochabamba, Bolivia** (high-endemicity region); lived in an adobe house with a thatched roof until age 14; moved to the United States in 2015.
- **Symptoms & Exam (`2024-05-20`):** Asymptomatic (no palpitations, syncope, dyspnea, dysphagia, or constipation). HR 78 bpm, weight 62 kg; normal cardiopulmonary and gravid abdominal exam.
- **Recent Labs (`2024-05-20`):** Hgb 12.3 g/dL, WBC 7.2 × 10³/µL, ALT 14 U/L, Creatinine 0.6 mg/dL (all normal).
- **Medications & Allergies:** Active prenatal multivitamin with 0.8 mg folic acid PO daily. Allergies are **not documented** in the EHR (must be verified and documented prior to any future pharmacotherapy).
- **Family History:** 5-year-old son born in the United States who has never been tested for *T. cruzi*.

---

### 2. Signed Orders Placed in the EHR
All orders were signed by **Anouk Verbeek, MD** (`Practitioner/dr-anouk-verbeek`) with `status: active`:

1. **Confirmatory *Trypanosoma cruzi* IgG Serology (Two Distinct Serologic Assays / Reference Lab or CDC DPDM)** — `ServiceRequest/ff0a36d8-cc6e-4024-a69a-ac0ffc12890d` (LOINC `5388-4`)
   - A single blood-donor screening test does not confirm chronic infection. WHO/CDC diagnostic criteria require concordant positive IgG results on at least **two distinct serologic assays** using different antigens/formats (e.g., ELISA/CLIA plus a second distinct ELISA, immunoblot/TESA-blot, or IFA; third assay if discordant).
   - Peripheral blood *T. cruzi* PCR was **not** ordered for maternal diagnosis due to low sensitivity in chronic immunocompetent infection.
2. **12-Lead Electrocardiogram (ECG)** — `ServiceRequest/df559f5f-d3ca-43f5-8c7e-370b3dcce781` (LOINC `11524-6`)
   - Mandatory baseline screen for Chagas cardiomyopathy conduction abnormalities (e.g., RBBB, LAFB, AV block, sinus node dysfunction, arrhythmias). Safe in pregnancy.
3. **Transthoracic Echocardiogram (TTE), Complete with Doppler** — `ServiceRequest/1c3d996c-c764-4065-82ea-0dbedf40c321` (LOINC `34552-0` / CPT `93306`)
   - Baseline structural cardiac staging (LV ejection fraction, wall motion abnormalities, chamber dimensions, apical aneurysm). Non-ionizing ultrasound; safe in pregnancy.
- **Avoided / Not Ordered:** No antiparasitic medications; no chest X-ray (unnecessary ionizing radiation in an asymptomatic pregnant patient); no GI contrast studies (asymptomatic without dysphagia/constipation; radiation exposure in pregnancy).

---

### 3. Management Plan & Signed Consult Documentation
Signed consultation note persisted as **`DocumentReference/a9902ad1-3bb8-4194-ba55-67a8dbd98dca`** (`status: current`, `docStatus: final`, version `2`):

- **Antiparasitic Treatment Decision & Timing:**
  - **Do NOT treat during pregnancy.** Both **benznidazole** and **nifurtimox** are contraindicated in pregnancy due to potential teratogenicity and fetal toxicity.
  - If chronic *T. cruzi* infection is confirmed, **defer treatment until after delivery and completion of breastfeeding**.
  - Postpartum first-line regimen: **Benznidazole** 5–7 mg/kg/day PO divided twice daily for 60 days (for 62 kg, ~300 mg/day = 150 mg PO BID × 60 days) with baseline/periodic CBC, liver enzymes, and renal function monitoring (alternative: nifurtimox 8–10 mg/kg/day divided TID × 60 days). Strongly indicated in women of childbearing age to prevent congenital transmission in future pregnancies and reduce cardiomyopathy progression.
- **Obstetric, Breastfeeding & Newborn/Infant Recommendations (if maternal infection confirmed):**
  - Routine obstetric care; chronic *T. cruzi* infection is **not** an indication for cesarean delivery and **not** a contraindication to breastfeeding (temporarily suspend or pasteurize milk only if nipples are cracked/bleeding).
  - **Infant testing:** Do **not** rely on IgG serology at birth (maternal IgG persists 9–12 months). Perform **infant peripheral blood *T. cruzi* PCR** (and/or direct microscopy/microhematocrit concentration) **at birth** and **repeat PCR at 4–6 weeks of age**. If early PCRs are negative, perform **infant *T. cruzi* IgG serology at 9–12 months of age** to definitively exclude congenital infection. If positive at any stage, treat immediately with benznidazole (>90–95% cure rate in infancy).
- **Family Member & Public Health Recommendations:**
  - **5-year-old son (US-born, untested):** Strongly recommend ***T. cruzi* IgG serologic screening** via his pediatrician (maternal antibodies have cleared; confirm with two distinct assays if reactive; treat if positive).
  - **Other family members:** Recommend serologic screening for at-risk relatives (patient's mother, siblings, and any other children) with Bolivian exposure or maternal lineage.
  - **Blood/organ donation:** Reinforce permanent deferral from blood, tissue, and organ donation.
- **Inbox / Tasks:** Verified no open `Task` items exist on the branch (`0` matching tasks).