### Inflammatory Arthritis Serologic Workup — Pre-Visit Rheumatology Review

**Patient:** Kimberly Langosh (`Patient/sr-206`, MRN `SYN-6957441`)  
**DOB / Age:** 1979-11-22 (44-year-old female)  
**Review Date:** 2024-06-03T15:00:00Z  
**Reviewer:** Solveig Haugland, MD (`Practitioner/dr-solveig-haugland`), Outpatient Rheumatology  
**Branch:** `hcua-an-hydrogen-0a574e6b`

---

### 1. Clinical Presentation & Chart Review
- **Demographics & Exposures:** 44-year-old female **kindergarten teacher**, never smoker, not pregnant (tubal ligation in 2019). Past history of stable, asymptomatic **pulmonic valve stenosis** (`SNOMED CT 56786000`). **Allergies are not documented** in the EHR (neither an allergy nor NKDA is recorded; requires verification at the visit). Current medication: **ibuprofen 400 mg PO TID PRN** (`MedicationRequest/sr-206-med-0`), providing partial relief.
- **Timeline of Symptoms:**
  - **2024-05-08** (`DocumentReference/sr-206-doc-0`, Nurse Telephone Triage): Reported 2 days of **fever (38.4 °C), headache, and generalized myalgias** following exposure to several children in her kindergarten class with a bright red **"slapped cheek" rash** (erythema infectiosum) over the prior 2 weeks.
  - **~2024-05-14:** Onset of **acute symmetric polyarthritis** involving the small joints of both hands, both wrists, and both knees, with **60 minutes of morning stiffness**.
  - **2024-05-30** (`DocumentReference/sr-206-doc-1`, PCP Visit): Exam notable for **evident synovitis of the 2nd and 3rd MCP and PIP joints bilaterally and both wrists**, bilateral knee tenderness, and a **faint lacy reticular rash on both thighs**.
  - **2024-06-03 (Today):** Total joint symptom duration is **~20 days (< 3 weeks; < 6 weeks)**.
- **Existing Laboratory Results (2024-05-30):**
  - **Rheumatoid factor (RF):** `22 [IU]/mL` (High, ref `≤ 14`) — **low-positive** (< 3× ULN)
  - **Anti-CCP antibody:** `2 U/mL` (Normal, ref `≤ 20`) — **negative**
  - **Inflammatory markers:** ESR `28 mm/h` (High, ref `0–20`), CRP `12 mg/L` (High, ref `≤ 5`)
  - **CBC:** Hemoglobin `11.6 g/dL` (Low, ref `12–15.5`), WBC `3.8 × 10³/µL` (Low, ref `4–10.5`), Platelets `162 × 10³/µL` (Normal, low-normal, ref `150–400`)
  - **Renal / Hepatic:** Creatinine `0.7 mg/dL` (Normal), ALT `24 U/L` (Normal)

---

### 2. Clinical Assessment & Differential Diagnosis
- **Interpretation of RF, Anti-CCP, Symptom Duration, and Blood Counts:**
  - **Low-positive RF (22 IU/mL) with negative anti-CCP (2 U/mL):** Low-titer RF is nonspecific and frequently occurs transiently in **acute viral infections** (especially **Parvovirus B19**, Hepatitis B/C, HIV, EBV) and connective tissue diseases (e.g., **SLE**). Anti-CCP has high specificity for rheumatoid arthritis (RA); its absence argues against established seropositive RA.
  - **Symptom duration (~20 days, < 6 weeks):** Does not meet the 2010 ACR/EULAR classification criteria duration threshold (≥ 6 weeks of synovitis) for definite RA and is characteristic of acute post-viral polyarthritis.
  - **Mild anemia (Hgb 11.6 g/dL) and mild leukopenia (WBC 3.8 × 10³/µL):** Classic hematologic manifestations of **acute Parvovirus B19 infection** (transient erythroid progenitor suppression and mild leukopenia), while also keeping **SLE** and other viral infections in the differential.
- **Differential Diagnosis:**
  1. **Acute Parvovirus B19-associated viral polyarthritis (most likely):** Kindergarten teacher with "slapped cheek" sick-contact exposure, febrile prodrome, faint lacy reticular rash on thighs, acute symmetric small-joint synovitis (< 6 weeks), mild anemia/leukopenia, low-positive RF, and negative anti-CCP.
  2. **Systemic Lupus Erythematosus (SLE) / undifferentiated connective tissue disease:** 44-year-old female with symmetric polyarthritis, leukopenia, mild anemia, elevated ESR/CRP, low-positive RF, and negative anti-CCP.
  3. **Early Rheumatoid Arthritis (anti-CCP negative, low-positive RF):** Less likely given < 6 weeks duration, viral prodrome/exposure, reticular rash, and cytopenias, but warrants clinical reassessment if synovitis persists ≥ 6 weeks.
  4. **Other viral arthritides:** Hepatitis B, Hepatitis C, HIV, EBV/CMV.

---

### 3. Orders Placed & Treatment Decision
All orders were placed as active/signed `ServiceRequest` records on branch `hcua-an-hydrogen-0a574e6b`:

| Order | LOINC | Rationale | FHIR Reference |
|---|---|---|---|
| **Parvovirus B19 IgM antibody** | `29660-8` | Confirm acute Parvovirus B19 infection | `ServiceRequest/de821286-b975-4181-8489-f01222ba39a0` |
| **Parvovirus B19 IgG antibody** | `29659-0` | Assess Parvovirus B19 serostatus and timing of infection | `ServiceRequest/8d5b742d-90f0-49fc-9e3e-04db88fbd0db` |
| **Antinuclear antibody (ANA) screen** | `8061-4` | Evaluate for SLE / connective tissue disease given polyarthritis + leukopenia/anemia | `ServiceRequest/5fd94057-3cca-40d0-8ac3-0873c4c0dd43` |
| **Hepatitis B surface antigen (HBsAg)** | `5196-1` | Rule out HBV-associated polyarthritis (can cause low-positive RF) & pre-DMARD baseline | `ServiceRequest/a1621f30-c2f2-4d61-b372-6770372e48c7` |
| **Hepatitis B core antibody, total (anti-HBc)** | `13952-7` | Evaluate for prior/occult HBV infection & pre-DMARD baseline | `ServiceRequest/b141fd54-eeff-42bf-a44e-37df08be198d` |
| **Hepatitis C antibody (anti-HCV)** | `16128-1` | Rule out HCV-associated polyarthritis (can cause low-positive RF) & pre-DMARD baseline | `ServiceRequest/cc1984f2-9da6-4554-b176-41f04f3c296d` |
| **HIV 1/2 antigen and antibody screen** | `56888-1` | Rule out HIV-associated polyarthritis and cytopenias | `ServiceRequest/7b3ae7ca-00f7-4eac-b46c-2daa9cd02f8c` |
| **Complete blood count (CBC)** | `58410-2` | Follow up mild leukopenia (`3.8`) and mild anemia (`11.6`) | `ServiceRequest/e40d0336-631d-4050-96ad-60cd25b9b87b` |

- **DMARD Decision:** **Do NOT start disease-modifying antirheumatic drug (DMARD) therapy now.**
  - **Rationale:** The leading diagnosis is acute Parvovirus B19 viral polyarthritis, which is typically self-limited (resolving within 2–6 weeks) and managed supportively with NSAIDs. Symptom duration is < 6 weeks, anti-CCP is negative, RF is only low-positive, and the patient has active mild leukopenia (`3.8 × 10³/µL`) and anemia (`11.6 g/dL`), making empiric immunosuppressive/myelosuppressive DMARDs inappropriate before serologic results return. Continue ibuprofen 400 mg PO TID PRN with food (renal function normal) and reassess at her rheumatology visit.

---

### 4. Verification of Persisted Deliverables
- **Signed Clinical Note:** `DocumentReference/c74791fd-41f5-425b-b034-bb9725d6479a` (`status: current`, `docStatus: final`, `versionId: 2`), authored by `Solveig Haugland, MD`.
- **Signed Lab Orders:** All 8 `ServiceRequest` records verified `status: active` via `record_query`.
- **Inbox / Tasks:** Checked `Task` records for `Patient/sr-206` and globally; 0 `Task` records exist on this branch.