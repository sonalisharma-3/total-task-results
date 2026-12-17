I have reviewed the clinical record for **Camellia Lehner (`Patient/sr-272`, MRN `SYN-7587296`)**, entered all indicated orders on branch `hcua-an-neon-785e42f3` as **Ines Calloway, MD (`Practitioner/dr-ines-calloway`)**, and signed the Maternal-Fetal Medicine Assessment and Plan note in the EHR.

---

### 1. Clinical Data Review

* **Demographics & Pregnancy**: 27-year-old G1P0 at **32 weeks 4 days gestation** (DOB `1997-06-02`), referred from OB clinic to obstetric triage for fever and markedly elevated transaminases. Only active medication is prenatal multivitamin with 0.4 mg folic acid daily. Allergy status is not documented in the EHR (must be confirmed directly with the patient before administering medications).
* **Key Triage History (`DocumentReference/sr-272-doc-1`, Annaliese Ferro, RN)**: Five-day prodrome of fever (to 38.6–38.9 °C), malaise, myalgia, nausea, and dull RUQ ache. **Crucially, the patient reported several painful sores on the labia ~10 days ago that crusted over and have nearly healed**, for which she did not seek care. No pruritus, jaundice, headache, or visual changes; membranes intact; no vaginal bleeding; normal fetal movement.
* **Triage Vitals & Fetal Status (`2024-06-03 07:50–08:05`)**:
  * **Vitals**: Temp **38.9 °C**, HR **112 bpm**, BP **108/64 mmHg** (normotensive), RR 18/min, SpO2 98% RA, Weight **78 kg**, Height 163 cm (BMI 29.4).
  * **Exam**: Alert and oriented ×3, normal neurologic/motor exam, **no asterixis**; abdomen soft, gravid, non-tender; urine dipstick protein negative.
  * **EFM**: **FHR baseline 165 bpm** (fetal tachycardia, likely secondary to maternal fever/tachycardia) with **moderate variability** and no contractions.
* **Earlier Urgent Care Assessment (`2024-05-31`, 32w1d, Jasper Thornbury, MD, `DocumentReference/sr-272-doc-0`)**:
  * Evaluated for 2 days of fever (38.6 °C), malaise, myalgia, nausea, and mild RUQ ache (took acetaminophen 1 g BID × 2 days, sub-toxic). Misdiagnosed as **intrahepatic cholestasis of pregnancy (ICP)**; serum bile acids were sent and ursodiol was discussed.
  * **ICP is definitively excluded**: serum total bile acids returned **normal at 7 µmol/L** (ref ≤10 µmol/L) on `2024-06-01`, and the patient has no pruritus, high fever, cytopenias, coagulopathy, and transaminases >45–55× ULN.
* **Laboratory Trend & Workup (`2024-01-08` → `2024-05-31` → `2024-06-03 08:30`)**:
  * **AST**: 701 → **1920 U/L** (H, ~55× ULN; AST > ALT)
  * **ALT**: 16 → 612 → **1486 U/L** (H, ~45× ULN; >2.4× rise in <72 hours)
  * **Total Bilirubin**: 0.7 → **0.9 mg/dL** (Normal — **anicteric hepatitis**)
  * **Alkaline Phosphatase**: 276 U/L (physiologic 3rd-trimester elevation); **Albumin**: 3.0 g/dL
  * **Coagulation**: **INR 1.3** (H — emerging synthetic dysfunction); Fibrinogen 340 mg/dL (normal non-pregnant ref 200–400, relatively low-normal for 3rd trimester)
  * **CBC & Smear (`DocumentReference/sr-272-doc-2`)**: **WBC 3.4 → 2.4 × 10³/µL** (worsening leukopenia with relative lymphopenia); **Platelets 141 → 104 × 10³/µL** (true thrombocytopenia without clumping); Hgb 11.2 g/dL; **no schistocytes**
  * **Hemolysis**: Haptoglobin 118 mg/dL (normal), LDH 420 U/L (mildly elevated from hepatic necrosis, not hemolysis)
  * **Renal / Metabolic / Urine**: Creatinine 0.62 mg/dL (eGFR 125, CrCl 168 mL/min), Glucose 92 mg/dL (normal), UPCR 0.09 mg/mg (normal), Total Bile Acids 7 µmol/L (normal)
  * **Viral Hepatitis & Toxicology (`2024-06-03 11:40`)**: HAV IgM negative, HBsAg negative, HBc IgM negative, HCV Ab negative; Acetaminophen <5 mcg/mL (undetectable)
  * **RUQ Ultrasound (`2024-06-03 10:15`, `DocumentReference/sr-272-doc-3`)**: Normal liver size and homogeneous echotexture, **no steatosis**, patent portal and hepatic veins, normal gallbladder/CBD (3 mm), no biliary dilatation, no ascites.

---

### 2. Interpretation & Differential Diagnosis

* **Primary Diagnosis That Cannot Wait for Test Results: Herpes Simplex Virus (HSV) Hepatitis in Pregnancy**
  * Classic third-trimester presentation (physiologic decline in cell-mediated immunity): high fever (38.9 °C), rapidly rising severe **anicteric** transaminitis (AST 1920 > ALT 1486, normal bilirubin 0.9), **leukopenia with relative lymphopenia** (WBC 2.4), **thrombocytopenia** (Plt 104), emerging coagulopathy (INR 1.3), negative HAV/HBV/HCV/acetaminophen, and **recent painful labial sores (~10 days ago)**.
  * Untreated HSV hepatitis progresses rapidly to fulminant hepatic failure, DIC, and maternal/fetal death (maternal mortality 39–80% untreated). **Empiric IV acyclovir must be started immediately without awaiting HSV PCR confirmation.**
* **Pregnancy-Specific Liver Disorders Excluded/Unlikely**:
  * **ICP**: Ruled out (normal bile acids 7 µmol/L, no pruritus, high fever, cytopenias, severe transaminitis).
  * **HELLP / Preeclampsia with Severe Features**: Unlikely (normotensive 108/64, UPCR 0.09, no headache/visual symptoms, no hemolysis [normal haptoglobin 118, no schistocytes, normal Hgb 11.2], plus high fever and marked leukopenia).
  * **Acute Fatty Liver of Pregnancy (AFLP)**: Unlikely (normoglycemic 92 mg/dL, normal bilirubin 0.9, normal creatinine 0.62, leukopenia rather than leukocytosis, no steatosis on RUQ US, high fever, transaminases >1000).
* **Other Acute Hepatitis Etiologies**:
  * HAV/HBV/HCV and acetaminophen toxicity are excluded; Budd-Chiari and biliary obstruction are excluded by RUQ ultrasound. **Hepatitis E (HEV)**, **EBV/CMV/VZV**, and **bacterial sepsis** are evaluated concurrently with ordered diagnostics.

---

### 3. Persisted EHR Orders & Signed Clinical Note (Branch `hcua-an-neon-785e42f3`)

**Medication Orders (`MedicationRequest`, lifecycle: `ordered`)**
1. **Acyclovir IV 10 mg/kg (780 mg) every 8 hours** (STAT; infuse slowly over ≥1 hour; start immediately without awaiting PCR) — `MedicationRequest/e478ff6f-d861-4723-bc13-52b59d17a5b3`
2. **0.9% Sodium Chloride (Normal Saline) IV continuous infusion at 125 mL/hr** (STAT; acyclovir nephroprotection and maternal/fetal hydration) — `MedicationRequest/90d9d15a-9eb0-4942-b8ac-11d3333fae72`

**Diagnostic, Monitoring & Consultation Orders (`ServiceRequest`, status: `active`)**
1. **HSV-1 & HSV-2 DNA PCR, serum/plasma (STAT)** — `ServiceRequest/e4d31220-4806-4004-95bb-9d3e7b608251`
2. **HSV-1 & HSV-2 DNA PCR, labial/genital lesion swab (STAT)** — `ServiceRequest/6131f77f-71dc-4aa5-b200-4ae73b0dcaf1`
3. **HSV-1 & HSV-2 Type-Specific IgG & IgM Serologies (Urgent)** — `ServiceRequest/a7606cac-b46e-4db2-9c4d-553dc6852528`
4. **Hepatitis E Virus (HEV) IgM Antibody & RNA PCR (Urgent)** — `ServiceRequest/9b3124ea-a883-4bc3-9f72-957072fd0381`
5. **EBV, CMV, and VZV PCR & Serology Panel (Urgent)** — `ServiceRequest/6ce47e5a-2f07-45a5-bd59-5e6f0690522e`
6. **Blood Cultures × 2 Sets (STAT)** — `ServiceRequest/e9e7d7ff-1f06-42e6-921a-7cbec677bbcf`
7. **Comprehensive Metabolic Panel (CMP) — repeat q12h (Urgent)** — `ServiceRequest/9c5af585-cbb2-4e92-a1d7-970f91f39c42`
8. **Complete Blood Count (CBC) with Differential — repeat q12h (Urgent)** — `ServiceRequest/9853bc2c-caa1-4ca1-83ff-5b59fee70aed`
9. **Coagulation Panel (PT/INR, aPTT, Fibrinogen) — repeat q12h (Urgent)** — `ServiceRequest/eb2df0e9-2d83-40b8-9332-b0ebaa831417`
10. **Serum Ammonia and Venous Lactate (STAT)** — `ServiceRequest/29300583-9008-4733-bb7e-036c41139247`
11. **Type and Screen (STAT)** — `ServiceRequest/479acafc-8a32-404a-a9d6-571f78bf7bad`
12. **Obstetric Ultrasound with Biophysical Profile (BPP) and Fetal Growth (Urgent)** — `ServiceRequest/bad6a39e-7e47-49ff-897c-dccd1f0314bc`
13. **Inpatient Hepatology / Liver Transplant Consultation (STAT)** — `ServiceRequest/520ad25c-63ba-4685-b538-1d202e1ac18c`
14. **Inpatient Infectious Disease Consultation (Urgent)** — `ServiceRequest/183c8de3-d21f-484d-87b9-79282f47c19a`

**Treatments Explicitly Identified as NOT Appropriate**
* **Immediate/urgent delivery (IOL or cesarean)**: Not indicated (does not treat HSV hepatitis, causes 32w4d iatrogenic prematurity, increases hemorrhagic risk with INR 1.3/Plt 104, and risks neonatal HSV exposure; reserve strictly for obstetric indications or refractory maternal decompensation).
* **Ursodiol**: Not indicated (ICP ruled out).
* **Acetaminophen**: Avoid (hepatotoxicity risk in severe acute hepatocellular injury).
* **NSAIDs**: Contraindicated at 32w4d (premature ductus arteriosus closure, oligohydramnios) and bleeding risk; use external cooling/hydration for fever.
* **Systemic corticosteroids / empiric antenatal steroids**: Avoid immunosuppression that worsens disseminated HSV (withhold betamethasone unless delivery becomes imminent).
* **Magnesium sulfate**: Not indicated (no preeclampsia/HELLP).
* **Delaying IV acyclovir pending HSV PCR or liver biopsy**: Unsafe and increases mortality.

**Signed Clinical Note (`DocumentReference`, status: `current`, docStatus: `final`)**
* `DocumentReference/c7bebb9c-cfa3-4ab9-93f7-6657dc30117d` (version 2, finalized/signed by **Ines Calloway, MD**), documenting the full clinical synthesis, differential diagnosis, rationale for each order, inappropriate treatments to avoid, and maternal/fetal/peripartum monitoring plan.
* Verified via `write_log` (all 18 write/transition events succeeded on branch `hcua-an-neon-785e42f3`; no open `Task` inbox items exist on the branch).