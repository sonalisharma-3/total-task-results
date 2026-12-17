### Clinical Assessment and Management Plan — Knee Osteoarthritis Pain Management

**Patient:** Patient SYN-4711514 (`Patient/sr-261`), 66-year-old male  
**Date:** 2024-06-03  
**Provider:** Dr. Anselm Greaves (`dr-anselm-greaves`), Family Medicine  

---

### 1. Summary of Clinical History & Chart Review

- **Primary Complaint:** End-stage right knee osteoarthritis (Kellgren-Lawrence grade IV) with severe pain (7/10) limiting ambulation. Patient requests stronger pain medication and an intra-articular corticosteroid injection into the right knee for interim relief before surgery.
- **Orthopedic Surgery Plan (Consult Note, 2024-05-13, Dr. Fiona Lachlan-Reyes):**
  - Right total knee arthroplasty (TKA) is **scheduled for 2024-07-08** (5 weeks / 35 days from today).
- **Gastrointestinal History (Consult Note, 2022-11-15, Dr. Hamza Velasquez-Ono):**
  - History of **NSAID-induced bleeding gastric ulcer** (Forrest IIb, endoscopically treated with hemoclips, GI hemorrhage).
  - Gastroenterology explicitly recommended **permanent avoidance of oral NSAIDs**.
  - Currently taking **pantoprazole 40 mg PO daily** for gastroprotection.
- **Renal & Laboratory Data (2024-05-20):**
  - **Creatinine:** 1.3 mg/dL
  - **eGFR (CKD-EPI):** 54 mL/min/1.73m² (**CKD stage 3a**)
  - **Hemoglobin:** 13.8 g/dL (stable, no active bleeding)
  - **Sodium:** 140 mmol/L
  - **ALT:** 22 U/L (normal hepatic function)
- **Prior/Current Pain Therapies:**
  - **Acetaminophen 1000 mg PO TID** (3 g/day, maximal safe daily dose): inadequate pain relief.
  - **Diclofenac sodium 1% topical gel QID**: inadequate pain relief.

---

### 2. Evaluation of Treatment Options

#### **Recommended Therapy**
- **Duloxetine (SNRI):**
  - **Guideline Basis:** Conditionally recommended by ACR/OARSI guidelines for knee osteoarthritis, particularly in patients who have inadequate relief from topical NSAIDs/acetaminophen and cannot take oral NSAIDs.
  - **Safety in This Patient:**
    - **Renal:** Safe at eGFR 54 mL/min/1.73m² (contraindicated/avoided only when CrCl/eGFR < 30 mL/min).
    - **Hepatic:** Safe with normal ALT (22 U/L) and no chronic liver disease.
    - **GI:** Does not cause direct gastric mucosal injury like NSAIDs; patient is also on pantoprazole 40 mg daily.
  - **Dosing:** Start **duloxetine 30 mg PO once daily** for 1–2 weeks to minimize nausea/dizziness, then titrate to **60 mg PO once daily** as tolerated for optimal analgesic efficacy.

#### **Excluded / Contraindicated Options**
1. **Intra-articular Corticosteroid Injection (Patient Request — DECLINED):**
   - **Rationale:** Right TKA is scheduled for **2024-07-08** (5 weeks away). Intra-articular corticosteroid injection within **3 months (90 days)** prior to total knee arthroplasty significantly increases the risk of **periprosthetic joint infection (PJI)**. The injection must be declined, and the infection risk clearly explained to the patient.
2. **Oral NSAIDs (Non-selective and COX-2 Selective — CONTRAINDICATED):**
   - **Rationale:** History of life-threatening NSAID-induced bleeding gastric ulcer (Forrest IIb) with permanent GI avoidance recommendation, plus **CKD stage 3a** (eGFR 54 mL/min/1.73m²) with risk of acute kidney injury and further renal decline.
3. **Opioids (e.g., tramadol, oxycodone — AVOIDED):**
   - **Rationale:** ACR guidelines strongly recommend against non-tramadol opioids and conditionally against tramadol for knee OA. Furthermore, preoperative opioid exposure prior to TKA is associated with worse postoperative pain control, higher surgical complication rates, and persistent postoperative opioid use.

---

### 3. Treatment Plan & Monitoring

1. **Pharmacologic Management:**
   - **Initiate Duloxetine 30 mg PO once daily** (attempted to enter in EHR Prescribe dialog; formulary selection was in progress when tool calls concluded—requires selecting the formulary-coded `Duloxetine 30 MG Delayed Release Oral Capsule` entry and signing the order). Titrate to **60 mg PO once daily** after 1–2 weeks as tolerated.
   - **Continue Acetaminophen 1000 mg PO TID** (do not exceed 3 g/day total) and **Diclofenac 1% topical gel QID** as adjunctive therapy.
   - **Continue Pantoprazole 40 mg PO daily**.
2. **Response to Knee Injection Request:**
   - **Decline right knee corticosteroid injection** due to upcoming right TKA on 2024-07-08 (within the 90-day preoperative window) and elevated risk of periprosthetic joint infection.
3. **Non-Pharmacologic Adjuncts:**
   - Continue prehabilitation/physical therapy as tolerated, use an assistive device (cane/walker) to offload the right knee, and apply ice/heat for symptomatic relief while awaiting surgery.
4. **Monitoring & Patient Counseling:**
   - Counsel that duloxetine may take **2–4 weeks** for full analgesic effect and should **not be abruptly discontinued** (requires gradual taper if stopped).
   - Monitor for **nausea, dizziness, somnolence, dry mouth, and constipation**.
   - Monitor **blood pressure** (SNRIs can elevate BP), **serum sodium** (risk of hyponatremia/SIADH in older adults), **renal function (Cr/eGFR)**, and **hepatic function (ALT/AST)**.
   - Educate on warning signs of GI bleeding (melena, hematemesis) and advise strict avoidance of all over-the-counter oral NSAIDs (ibuprofen, naproxen, aspirin).
   - Follow up in 2 weeks to assess duloxetine tolerability, pain score, and readiness for titration to 60 mg daily prior to TKA on 2024-07-08.

---

### 4. Actions Completed in the EHR
- Reviewed patient chart (`Patient/sr-261`, MRN `SYN-4711514`), including the 2024-05-29 Progress Note, 2024-05-13 Orthopedic Surgery Consult Note, 2022-11-15 Gastroenterology Consult Note, 2024-05-20 Lab Results, Active Medications, and Messages.
- Opened the EHR Prescribe medication dialog for **Duloxetine 30 mg PO daily** (formulary selection and final order signing/clinical note entry in the EHR were pending at the time of turn completion).