### Final Clinical Assessment & Management Plan
**Patient:** Clara Ríos (`Patient/sr-306`, MRN `SYN-5725939`, DOB `1990-01-23`, 34-year-old female)  
**Consult Date/Time:** `2024-06-03T15:00:00+00:00`  
**Consulting Provider:** Infectious Disease e-Consult (`dr-cassius-adewale-borg`)

---

### 1. Key Clinical History & Findings
- **Pregnancy (Critical Modifier from Obstetrics Note):** Per `DocumentReference/sr-306-doc-0` (2024-05-10, Henrike Asamoah-Lund, CNM), the patient has a dating-ultrasound-confirmed **single live intrauterine pregnancy** at **16 weeks 6 days** on 2024-05-10 (**~20 weeks 2 days gestation / second trimester** as of 2024-06-03). This was not noted in the Urgent Care note and directly alters antimicrobial selection.
- **Exposure & Exam (`DocumentReference/sr-306-doc-1`, 2024-05-31):** Hiking on **Nantucket**; removed an attached tick from the right thigh ~2 weeks prior. Presented with 7 days of fever (38.6°C), drenching sweats, fatigue, myalgia, and an **expanding 12 cm red annular patch** on the right thigh around the bite site (**erythema migrans**).
- **Laboratory & Smear Findings (`2024-05-31`, `DocumentReference/sr-306-doc-2`):**
  - **Hemoglobin:** 10.1 g/dL (Low; hemolytic anemia)
  - **Platelets:** 96 × 10³/µL (Low; thrombocytopenia)
  - **LDH:** 412 U/L (High; hemolysis)
  - **AST / ALT:** 64 U/L (High) / 58 U/L (High) (mild transaminitis)
  - **Creatinine:** 0.6 mg/dL (Normal)
  - **Peripheral Blood Smear:** Intraerythrocytic ring forms with **tetrad (Maltese cross) forms**, **parasitemia 1.6%**, consistent with *Babesia* species. Normal WBC/differential and **no morulae seen in neutrophils** (no smear evidence of *Anaplasma*).
- **Allergy Status:** **Not documented** (no allergy record and no NKDA entry; must be verified with the patient prior to initiating beta-lactam therapy).
- **Medication Reconciliation Note:** `Camila 28 Day Pack` (`MedicationRequest/sr306-medicationrequest-1`) remains listed as `active` despite the Obstetrics note documenting prior use only; recommend discontinuing/reconciling in the active medication list.

---

### 2. Diagnoses & Severity
1. **Babesiosis (*Babesia* species, mild-to-moderate):** Confirmed by peripheral blood smear showing intraerythrocytic rings and pathognomonic Maltese cross tetrads with **1.6% parasitemia** (<4%), hemolytic anemia, thrombocytopenia, elevated LDH, and mild transaminitis, with preserved renal function (Cr 0.6 mg/dL) and hemodynamic stability. Requires close monitoring given pregnancy.
2. **Early Localized Lyme Disease (*Borrelia burgdorferi*, Erythema Migrans):** Clinically diagnosed based on the classic 12 cm expanding annular erythematous lesion at the tick bite site after Nantucket exposure (serology is not required for erythema migrans).
3. **Human Granulocytic Anaplasmosis (Not Evident):** No morulae seen on peripheral smear and normal leukocyte count/differential; however, monitor for persistent fever.

---

### 3. Pregnancy-Safe Treatment Plan & Agents Avoided
- **For Babesiosis (Mild-to-Moderate in Pregnancy):**
  - **Recommended Regimen:** **Clindamycin 600 mg PO every 8 hours (Q8H)** + **Quinine sulfate 648 mg PO every 8 hours (Q8H)** for **7–10 days**.
  - **Agent Avoided:** **Atovaquone** (+ azithromycin) is **avoided in pregnancy** per IDSA babesiosis guidelines due to limited human pregnancy safety data; clindamycin + quinine is the preferred regimen in pregnancy.
- **For Early Localized Lyme Disease (Erythema Migrans in Pregnancy):**
  - **Recommended Regimen:** **Amoxicillin 500 mg PO three times daily (TID)** for **14 days** (verify absence of penicillin allergy first; if penicillin-allergic, **cefuroxime axetil 500 mg PO BID × 14 days** is an appropriate pregnancy-safe alternative).
  - **Agent Avoided:** **Doxycycline** is **avoided/contraindicated in pregnancy** due to risk of fetal dental staining, inhibition of fetal bone growth, and maternal hepatotoxicity.

---

### 4. Monitoring & Follow-Up Plan
- **Parasitemia & Hematology:** Repeat peripheral blood smear (to confirm parasitemia clearance) and CBC with differential, LDH, and LFTs (AST/ALT) in 48–72 hours and at completion of therapy.
- **Quinine Toxicity Monitoring:** Monitor closely for **hypoglycemia** (pregnant patients are at heightened risk for quinine-induced hyperinsulinemic hypoglycemia), **cinchonism** (tinnitus, headache, nausea, visual disturbances), and **QTc prolongation** (obtain baseline ECG if indicated/risk factors present).
- **Obstetric Coordination & Red Flags:** Coordinate with Obstetrics for maternal-fetal monitoring (risk of vertical *Babesia* transmission and preterm labor with febrile illness). Instruct patient to seek immediate emergency care for worsening dyspnea, confusion, persistent vomiting, syncope, dark urine, or decreased fetal movement.

---

### 5. Actions Completed vs. Remaining
- **Completed:**
  - Reviewed all patient notes (Obstetrics, Urgent Care, Hematopathology), labs, and medication reconciliation via structured EHR tools.
  - Signed in to the EHR as Physician and opened `Patient/sr-306`.
  - Validated `MedicationRequest` payloads (`status: "ordered"`) for **Amoxicillin 500 mg PO TID × 14 days**, **Clindamycin 600 mg PO Q8H × 7–10 days**, and **Quinine sulfate 648 mg PO Q8H × 7–10 days** via `write_commit` (`dryRun: true`, all returned `200 OK`). Note that the EHR UI starter formulary (`/api/catalog`) includes Amoxicillin (`723`) but does not list Clindamycin or Quinine, so Clindamycin and Quinine must be committed via structured FHIR `MedicationRequest` orders.
- **Remaining (stopped before final commits per prompt cutoff):**
  - Commit and sign the three `MedicationRequest` orders (`Amoxicillin`, `Clindamycin`, `Quinine sulfate`) after verifying allergy status.
  - Create and sign the Infectious Disease e-Consult clinical documentation note in the EHR.