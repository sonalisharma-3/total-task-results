# Urgent Infectious Disease E-Consult: Tick-Borne Infection and Co-Infection Management

**Patient:** Clara Ríos (MRN: SYN-5725939 / `Patient/sr-306`), 34-year-old female  
**Consult Date/Time:** 2024-06-03T15:00:00+00:00  
**Consulting Provider:** Dr. Cassius Adewale-Borg (`Practitioner/dr-cassius-adewale-borg`), Academic Infectious Disease Clinic  
**Referring Service:** Urgent Care (Augustus Rinaldi-Obi, PA-C)  

---

## 1. Clinical History & Chart Review

- **Obstetric / Special Host Status (Critical Finding):**  
  Per Obstetrics Prenatal Intake note (2024-05-10, Henrike Asamoah-Lund, CNM), the patient has a **well-dated single live intrauterine pregnancy** at 16 weeks 6 days on 2024-05-10, making her **20 weeks 2 days pregnant** as of 2024-06-03. Active medications include a daily prenatal multivitamin (prior progestin-only pill *Camila 28 Day Pack* was discontinued prior to prenatal care, though still listed on the active medication profile and should be reconciled/stopped). Allergies are currently undocumented in the EHR and must be confirmed directly prior to administration.
- **Tick Exposure & Symptom Course:**  
  Removed an attached tick from her right thigh approximately 2 weeks prior to her 2024-05-31 urgent care visit after hiking on **Nantucket, MA** (hyperendemic for *Ixodes scapularis*-transmitted *Borrelia burgdorferi*, *Babesia microti*, and *Anaplasma phagocytophilum*). Presented with 7 days of fever (38.6 °C), drenching sweats, fatigue, and myalgias.
- **Physical Exam & Rash:**  
  Vital signs stable/unremarkable except fever to 38.6 °C (weight 64 kg; lungs clear, regular cardiac rate/rhythm, abdomen soft/gravid). Skin examination demonstrates a **12 cm expanding erythematous annular patch** on the right thigh surrounding the tick bite site without fluctuance, drainage, or ulceration—classic **erythema migrans (EM)**.
- **Laboratory & Peripheral Blood Smear Findings (2024-05-31):**  
  - **Hemoglobin:** 10.1 g/dL (Low; mild normocytic normochromic hemolytic anemia)  
  - **Platelets:** 96 × 10³/µL (Low; thrombocytopenia)  
  - **LDH:** 412 U/L (High; hemolysis)  
  - **AST / ALT:** 64 U/L / 58 U/L (Mildly elevated transaminases)  
  - **Creatinine:** 0.6 mg/dL (Normal)  
  - **Peripheral Blood Smear (Hematopathology, 2024-05-31):** Intraerythrocytic ring forms including **pathognomonic tetrad ("Maltese cross") forms** without pigment, consistent with ***Babesia* species**; **parasitemia 1.6%**. Normal total leukocyte count and differential; **no morulae** seen in neutrophils or monocytes.

---

## 2. Diagnostic Assessment & Severity

1. **Early Localized Lyme Disease (*Borrelia burgdorferi*) — Mild-to-Moderate (Uncomplicated Cutaneous Disease):**  
   Diagnosed clinically by a classic 12 cm expanding annular erythema migrans lesion at the tick bite site 2 weeks after *Ixodes* exposure on Nantucket. No clinical evidence of neurologic Lyme disease, Lyme carditis, or arthritis. (Serologic testing is unnecessary and insensitive at the EM stage.)
2. **Acute Babesiosis (*Babesia microti* co-infection) — Mild-to-Moderate Parasitemia in a High-Risk Host (Pregnancy, 20w2d gestation):**  
   Confirmed by peripheral blood smear demonstrating intraerythrocytic rings and Maltese cross tetrads with **1.6% parasitemia**, accompanied by hemolytic anemia (Hgb 10.1 g/dL, LDH 412 U/L), thrombocytopenia (platelets 96 × 10³/µL), and mild transaminitis (AST 64, ALT 58).  
   - *Severity stratification:* Parasitemia is <4% (1.6%) and there is no severe end-organ dysfunction (normal creatinine 0.6 mg/dL, lungs clear, hemodynamically stable, alert), classifying clinical severity as **mild-to-moderate** rather than severe (>4% parasitemia or severe organ failure/Hgb ≤7 g/dL requiring RBC exchange transfusion). However, **pregnancy** increases the risk of maternal complications and **vertical/congenital transmission**, directly altering antimicrobial selection.
3. **Evaluation for *Anaplasma phagocytophilum* (HGA):**  
   Normal WBC count and absence of neutrophil morulae on peripheral smear argue against overt HGA, though early *Anaplasma* co-infection should be definitively excluded via *Anaplasma phagocytophilum* PCR if fevers persist >48–72 hours on therapy (especially because amoxicillin and clindamycin/quinine do not cover *Anaplasma*).

---

## 3. Actions Completed in the EHR

- **Reviewed complete multi-service chart**, labs, hematopathology smear report, medication reconciliation, and EHR inbox (verified 0 pending inbox items).
- **Placed and signed in EHR:**  
  - **Amoxicillin 500 mg PO TID (three times daily)** (`MedicationRequest/d50a4bd2-ef70-4a81-aa10-554de1f7de71`, signed/submitted for pharmacy verification) for early localized Lyme disease (14-day course).
- *(Note: The second prescription modal in the EHR was opened to complete the babesiosis regimen order; complete exact dosing orders for babesiosis and baseline/follow-up monitoring orders are specified below for immediate execution/verification.)*

---

## 4. Comprehensive Management Plan

### A. Antimicrobial Regimens (Pregnancy-Safe Selection)

1. **For Early Localized Lyme Disease:**
   - **Regimen:** **Amoxicillin 500 mg PO TID (every 8 hours) for 14 days** *(Order placed and signed in EHR)*.
   - *Alternative if beta-lactam allergy is uncovered upon allergy verification:* Cefuroxime axetil 500 mg PO BID for 14 days (if non-severe penicillin allergy) or Azithromycin 500 mg PO daily for 7–10 days (second-line).

2. **For Acute Babesiosis in Pregnancy (20w2d Gestation):**
   - **Regimen (IDSA Guideline-Preferred in Pregnancy):**  
     - **Clindamycin 600 mg PO every 8 hours (TID)**  
     **PLUS**  
     - **Quinine sulfate 650 mg PO every 8 hours (TID)**  
     - **Duration:** **7 to 10 days**.
   - *Rationale:* Per IDSA Babesiosis Guidelines, **clindamycin plus quinine** is the **preferred regimen in pregnant patients** across all severities because clindamycin and quinine cross the placenta more reliably than atovaquone + azithromycin to prevent **transplacental/congenital babesiosis**, and atovaquone has insufficient safety/efficacy data for preventing vertical transmission in human pregnancy. (If oral quinine is not tolerated due to severe cinchonism/GI toxicity or if hospitalization is needed, IV clindamycin 600 mg q6–8h + PO quinine 650 mg q8h may be administered under inpatient obstetric/ID observation.)

### B. Agents & Regimens Explicitly Avoided and Rationale

- **Doxycycline — AVOIDED:**  
  Standard first-line agent for erythema migrans in non-pregnant adults (100 mg PO BID × 10 days), **avoided due to 2nd-trimester pregnancy (20w2d)** given risks of fetal tooth discoloration, enamel hypoplasia, and transient inhibition of fetal skeletal bone growth with tetracyclines in the 2nd/3rd trimesters.
- **Atovaquone + Azithromycin — AVOIDED as First-Line in Pregnancy:**  
  Although first-line for mild-to-moderate babesiosis in non-pregnant adults, **atovaquone is avoided as first-line therapy in pregnancy** due to limited human pregnancy safety data and inferior placental transfer compared with clindamycin + quinine for preventing congenital babesiosis.
- **Primaquine / Tafenoquine / Fluoroquinolones / TMP-SMX — AVOIDED:**  
  Not indicated for *Babesia* or *Borrelia* and carry pregnancy/fetal toxicity risks (e.g., fetal G6PD hemolysis with 8-aminoquinolines, cartilage toxicity with fluoroquinolones).
- **Medication Reconciliation Action:**  
  **Discontinue/stop *Camila 28 Day Pack* (norethindrone)** on the active EHR medication list, as the patient is 20w2d pregnant and discontinued it prior to prenatal intake. Confirm and document drug allergies (currently "Not on File") before first antibiotic dose.

### C. Monitoring, Supportive Care & Interdisciplinary Follow-Up

1. **Clinical & Obstetric Triage / Monitoring:**
   - Strongly consider **short-stay inpatient obstetric/medical admission or 24–48 hour close outpatient monitoring** when initiating quinine + clindamycin in a febrile 2nd-trimester pregnant patient, both to monitor maternal tolerance and fetal well-being (fetal heart tones/tocometry with Maternal-Fetal Medicine/Obstetrics notification) and to watch for a **Jarisch-Herxheimer reaction** during the first 24 hours of amoxicillin therapy.
   - Use **acetaminophen** (avoid NSAIDs in pregnancy at ≥20 weeks gestation due to fetal renal/oligohydramnios risk) and oral/IV hydration for fever control, as sustained high maternal fever poses fetal risk.
2. **Laboratory & Parasitemia Monitoring:**
   - **Peripheral blood smear (% parasitemia) and CBC with differential + platelet count:** Repeat every **48–72 hours** until parasitemia decreases to <0.1% / clears and symptoms resolve, and recheck Hgb/LDH/reticulocyte count for resolving hemolysis. (Note: *Babesia* PCR can remain positive for weeks after cure and should not be used to guide routine treatment duration in immunocompetent hosts once smears clear and symptoms resolve.)
   - **Hepatic & Renal Panel + Glucose (CMP):** Obtain baseline bilirubin/electrolytes/glucose and repeat **CMP in 3–5 days**. **Quinine stimulates pancreatic beta-cell insulin release and poses a heightened risk of maternal/fetal hypoglycemia in pregnancy**—monitor blood glucose closely (especially if nausea/poor PO intake occurs).
   - **Baseline 12-Lead ECG:** Check QTc interval at baseline and if concomitant QT-prolonging antiemetics (e.g., ondansetron) are needed, as **quinine prolongs the QT interval**.
3. **Drug Adverse Effect Surveillance:**
   - **Quinine:** Monitor for **cinchonism** (tinnitus, high-frequency hearing impairment, headache, nausea/vomiting, vertigo, visual disturbances), **hypoglycemia**, **QTc prolongation**, and drug-induced immune thrombocytopenia/hemolysis.
   - **Clindamycin & Amoxicillin:** Monitor for severe diarrhea / *Clostridioides difficile* colitis and rash/hypersensitivity.
4. **Escalation & Co-Infection Precautions:**
   - Immediate ED/inpatient escalation if parasitemia rises (especially ≥4–10%), Hgb drops to ≤7–8 g/dL, or dyspnea/hypoxemia (ARDS/pulmonary edema), hypotension, confusion, or intractable vomiting develop (indications for inpatient IV therapy and consideration of **red blood cell exchange transfusion**).
   - If fevers fail to improve within **48–72 hours**, send ***Anaplasma phagocytophilum* blood PCR** (rifampin is the pregnancy-safe agent if HGA co-infection is confirmed).
   - Coordinate neonatal/pediatric notification at delivery to screen the newborn for **congenital babesiosis** (neonatal CBC, peripheral blood smear/PCR if fever, anemia, thrombocytopenia, or hepatosplenomegaly occur in the first 4–6 weeks of life).