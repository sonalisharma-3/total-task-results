# Hematology Consultation Note — Hemolytic Anemia Workup Evaluation

- **Date of Evaluation:** 2023-09-26T07:00:00+00:00  
- **Consulting Physician:** Jessica Edwards, MD (Hematology; Practitioner ID: `dr-jessica-edwards`)  
- **Patient:** 50-year-old male (DOB: `1973-03-31`, `Patient/MRN1189536311`)  
- **Branch:** `pb-v2-an-hydrogen-ccc57568`  
- **EHR Documentation & Orders Placed:**  
  - Signed Hematology Consultation Note: `DocumentReference/fe499f95-1569-4d90-9ed1-9a6b8773597a` (`docStatus: "final"`)  
  - Imaging Order Placed: **US Abdomen** (`LOINC 24558-9`, `ServiceRequest/4751a266-3846-4f72-b7aa-f9a896e11a18`, status: `active`)

---

## 1. Clinical Profile & History

- **History of Present Illness:** 50-year-old male referred from primary care after a routine preventive care visit (`2023-09-21`) and subsequent laboratory panel (`2023-09-22` to `2023-09-23`) revealed mild normocytic anemia and biochemical evidence of hemolysis. At the primary care visit, he had no acute chief complaint and denied chest pain or shortness of breath. Notably, he **completed an 8-mile run immediately prior to the 09/21/2023 visit**, runs ~30 minutes 5 days/week (with long-distance runs approximately every other day), and works as a baseball coach and social studies/history teacher.
- **Past Medical History & Problem List:**
  - Documented history of **anemia** and **transient elevation in total bilirubin** dating back to **07/29/2011** (resolved on repeat testing at that time per PCP note).
  - Active problem list includes: `D64.9` Anemia, unspecified; `R17` Unspecified jaundice; `R74.01, R74.02` Nonspecific elevation of levels of transaminase or LDH; `E78.5` Hyperlipidemia, unspecified; `R03.0` Elevated blood-pressure reading, without diagnosis of hypertension; elevated lipoprotein(a); family history of ischemic heart disease; insomnia; anxiety; plantar wart.
- **Current Medications:**
  - **Atorvastatin (Lipitor) 40 mg** PO once daily (`MedicationRequest/195575`, active)
  - **Cetirizine**, oral (documented in PCP note)
- **Allergies:**
  - **Not formally documented** in the EHR allergy module (note: *not-documented* is not equivalent to NKDA). The 09/21/2023 PCP note lists *"Penicillins — reaction unknown"*, which requires formal EHR allergy reconciliation.
- **Social History:** Never smoker; alcohol ~1–3 standard drinks/week (wine); denies illicit drug use.
- **Vitals & Physical Exam (`2023-09-21`):**
  - BP `118/80 mmHg` (`Observation/195618`; prior `145/67 mmHg`). Weight, height, heart rate, respiratory rate, and SpO2 are not recorded in flowsheets.
  - Physical exam (PCP note): Well-appearing, no acute distress; conjunctivae clear without scleral icterus or pallor; no lymphadenopathy; normal cardiopulmonary exam; abdomen soft, non-tender, **no hepatosplenomegaly** or masses.

---

## 2. Laboratory Review & Interpretation

### Complete Blood Count (CBC) & Red Cell Parameters (`2023-09-22T00:13:00Z`)
| Parameter | Result | Interpretation | Source |
|---|---|---|---|
| **Hemoglobin** | **12.75 g/dL** | Mildly decreased for adult male | `Observation/195676` |
| **Hematocrit** | **37.9 %** | Borderline low for adult male | `Observation/195667` |
| **MCV** | **98.01 fL** | Normocytic (upper-normal) | `Observation/195678` |
| **MCH** | **33.27 pg** | Normal / upper-normal | `Observation/195679` |
| **MCHC** | **33.85 g/dL** | Normal | `Observation/195672` |
| **RDW** | **11.71 %** | Normal (no significant anisocytosis) | `Observation/195666` |
| **nRBC (% / Abs)** | **0 % / 0 K/uL** | Absent | `Observation/195675`, `195664` |
| **WBC** | **6.18 K/uL** | Normal (Neutrophils 61.1% / 3.49 K/uL, Lymphocytes 30.4%, Monocytes 7.7%) | `Observation/195673` |
| **Platelet Count** | **236.31 K/uL** | Normal | `Observation/195674` |
| **Reticulocyte Indices** | **Not Performed** | **Missing from chart** (no reticulocyte %, absolute reticulocyte count, or immature reticulocyte fraction available) | — |

### Hemolysis Panel (`2023-09-22T19:34:00Z` – `2023-09-23T00:37:00Z`)
| Marker | Result | Interpretation | Source |
|---|---|---|---|
| **Haptoglobin** | **<30** (mg/dL) | Undetectable / markedly suppressed (consumed by free hemoglobin) | `Observation/195622` |
| **LDH, Total** | **270.2 U/L** | Elevated (consistent with RBC lysis; may also have minor skeletal muscle contribution post-run) | `Observation/195632` |
| **Total Bilirubin** | **2.8 mg/dL** | Elevated (also 2.8 mg/dL at `2023-09-22T02:23:00Z`) | `Observation/195631`, `195659` |
| **Unconjugated (Indirect) Bilirubin** | **2.5 mg/dL** | Markedly elevated (~89% of total bilirubin) | `Observation/195630` |
| **Conjugated (Direct) Bilirubin** | **0.28 mg/dL** | Normal | `Observation/195633` |
| **DAT (Direct Coombs Broad Spec)** | **NEG** | Negative (Saline Control: `NEG`, valid) | `Observation/195628`, `195629` |

### Iron Studies & Vitamin B12 (`2023-09-22T23:49:00Z` – `2023-09-23T00:08:00Z`)
| Marker | Result | Interpretation | Source |
|---|---|---|---|
| **Iron, Total** | **16.62 ug/dL** | Markedly low | `Observation/195625` |
| **TIBC** | **320.41 ug/dL** | Normal | `Observation/195623` |
| **Transferrin Saturation** | **4.76 %** | Markedly low | `Observation/195624` |
| **Ferritin** | **374.96 ng/mL** | Mildly elevated | `Observation/195627` |
| **Vitamin B12** | **463.8 pg/mL** | Normal | `Observation/195626` |

- **Iron Panel Interpretation:** Markedly low serum iron (`16.62 ug/dL`) and transferrin saturation (`4.76%`) in the setting of normal TIBC (`320.41 ug/dL`) and elevated ferritin (`374.96 ng/mL`) represents **functional iron deficiency / acute-phase hepcidin-mediated iron sequestration** rather than depleted total body iron stores. Endurance running (8-mile run prior to the visit) acutely upregulates IL-6 and hepcidin, sequestering iron, and ferritin also acts as an acute-phase reactant.

### Metabolic Panel & Additional Labs (`2023-09-22T00:24:00Z` – `02:23:00Z`)
- **AST:** `48.62 U/L` (mildly elevated; can reflect both RBC hemolysis and skeletal muscle release post-8-mile run) | **ALT:** `50.01 U/L` (mildly elevated; monitor given atorvastatin and alcohol intake) | **Alk Phos:** `81.96 U/L` (normal).
- **Renal Function:** Creatinine `1.0 mg/dL` (`Observation/195642`), BUN `11.81 mg/dL`, CKD-EPI 2021 eGFR `91.7 mL/min/1.73m²` (reported `88 mL/min/1.73m²`).
- **HbA1c:** `4.8 %` (note: shortened RBC lifespan in hemolysis can falsely lower HbA1c).

---

## 3. Hemolysis Classification & Differential Diagnosis

- **Hemolysis Pattern Classification:** **Non-immune (DAT-negative), predominantly intravascular hemolytic anemia.**
  - *Immune vs. Non-immune:* Broad-spectrum DAT is **negative** with a valid negative saline control, strongly pointing toward **non-immune** hemolysis (though rare DAT-negative AIHA remains a diagnosis of exclusion).
  - *Intravascular vs. Extravascular:* **Undetectable haptoglobin (`<30`)**, **elevated LDH (`270.2 U/L`)**, and **unconjugated hyperbilirubinemia (`2.5 mg/dL`)** with mild normocytic anemia (`12.75 g/dL`) are characteristic of **intravascular hemolysis** (or brisk hemolysis with a prominent intravascular component).

- **Differential Diagnosis:**
  1. **Exercise-Induced Hemolysis / March Hemoglobinuria (Foot-Strike Hemolysis) — *High Clinical Suspicion*:**  
     The patient completed an **8-mile run immediately prior to the 09/21/2023 visit** and runs long distances every other day. Mechanical trauma to erythrocytes within plantar capillaries produces DAT-negative intravascular hemolysis (undetectable haptoglobin, elevated LDH, indirect hyperbilirubinemia, mild normocytic anemia) as well as post-exercise transaminase elevation and hepcidin-mediated hypoferremia.
  2. **Hereditary Hemolytic Anemia — *Must Be Excluded Given 2011 History*:**  
     Prior documentation of anemia and elevated total bilirubin in **07/29/2011** raises suspicion for an underlying chronic or episodic hereditary condition:
     - *RBC Enzymopathies:* **G6PD deficiency** (X-linked, DAT-negative hemolysis) or **Pyruvate kinase (PK) deficiency** (chronic non-spherocytic normocytic hemolysis).
     - *RBC Membranopathies:* **Hereditary spherocytosis (HS)**, **hereditary elliptocytosis**, or **hereditary xerocytosis/stomatocytosis** (normal MCHC `33.85 g/dL` and normal RDW `11.71%` make classic moderate-to-severe HS less typical, but mild or compensated membranopathy remains possible).
     - *Unstable hemoglobin variant* (normocytic DAT-negative hemolysis).
     - *Coexisting Gilbert syndrome (UGT1A1):* Could amplify indirect bilirubin, but cannot explain undetectable haptoglobin, elevated LDH, or anemia.
  3. **Acquired Non-Immune Hemolytic Anemia:**
     - *Paroxysmal Nocturnal Hemoglobinuria (PNH):* Causes DAT-negative intravascular hemolysis; normal WBC and platelet counts do not exclude PNH.
     - *Microangiopathic Hemolytic Anemia (MAHA, e.g., TTP/HUS):* Very unlikely given normal platelets (`236.31 K/uL`), normal creatinine (`1.0 mg/dL`), and well-appearing outpatient status, though peripheral smear is mandatory to exclude schistocytes.

---

## 4. Diagnostic & Management Plan

### A. Additional Laboratory Workup Indicated
1. **Reticulocyte Count (Absolute Reticulocyte Count, Reticulocyte %, Immature Reticulocyte Fraction):** Essential missing test to assess bone marrow erythropoietic response and calculate the reticulocyte production index.
2. **Peripheral Blood Smear:** Evaluate RBC morphology for spherocytes, elliptocytes, bite/blister cells, schistocytes, stomatocytes, and polychromasia.
3. **Urinalysis with Microscopy & Urine Hemosiderin** (and/or plasma free hemoglobin): Confirm intravascular hemoglobinuria or chronic hemosiderinuria.
4. **Repeat Hemolysis Panel After 5–7 Days of Abstaining from Distance Running:** Repeat CBC, reticulocyte count, LDH, haptoglobin, fractionated bilirubin, CMP, and iron studies after a 5–7 day pause from running to distinguish transient foot-strike hemolysis from chronic underlying hemolytic anemia.
5. **Targeted Hereditary & Acquired Workup** (if hemolysis persists off exercise or smear/history suggests):
   - **G6PD enzyme activity assay** (avoiding acute reticulocytosis phase or pairing with PK control).
   - **Pyruvate kinase (PK) enzyme activity** / hereditary hemolytic anemia genetic panel.
   - **Osmotic fragility / EMA binding test** (if spherocytes or membranopathy suspected on smear).
   - **High-sensitivity PNH flow cytometry** (CD55/CD59/FLAER on RBCs and granulocytes).
   - **Serum folate** (complete nutritional screen alongside B12).

### B. Imaging Ordered
- **Abdominal Ultrasound (`US Abdomen`, LOINC `24558-9`, `ServiceRequest/4751a266-3846-4f72-b7aa-f9a896e11a18`):** Ordered to evaluate for **splenomegaly**, **cholelithiasis (pigmented gallstones)** secondary to chronic unconjugated hyperbilirubinemia, and **hepatic parenchyma** (given mildly elevated AST/ALT).

### C. Management & Supportive Care
1. **Exercise Modification Trial:** Advise a **5–7 day rest** from high-impact distance running prior to repeat labs. If march hemoglobinuria is confirmed, recommend well-cushioned/shock-absorbing footwear, softer running surfaces, and adequate hydration.
2. **Defer Empiric Iron Supplementation:** Ferritin is `374.96 ng/mL` (adequate/elevated iron stores); low serum iron/TSAT reflects acute-phase/hepcidin sequestration. Reassess iron studies after exercise rest.
3. **Folic Acid:** Consider empiric **folic acid 1 mg PO daily** if chronic hemolysis is confirmed to support increased erythropoiesis (after checking serum folate).
4. **Medication & Chart Reconciliation:** Continue **Atorvastatin 40 mg daily** with repeat LFT monitoring; formally reconcile **Penicillin allergy** in the EHR allergy module; record weight, height, and full vitals at the next visit.

### D. Follow-Up Strategy & Return Precautions
- **Follow-Up:** Hematology clinic follow-up in **2–3 weeks** to review reticulocyte count, peripheral smear, post-rest repeat hemolysis panel, and Abdominal Ultrasound results.
- **Return Precautions:** Instruct patient to seek prompt medical attention for dark/tea-colored urine, worsening fatigue, dyspnea, chest pain, scleral icterus/jaundice, or right upper quadrant abdominal pain.