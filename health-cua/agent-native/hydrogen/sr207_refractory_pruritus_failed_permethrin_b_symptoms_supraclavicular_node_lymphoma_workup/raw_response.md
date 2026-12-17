I have reviewed the medical record for **Darren Kutch** (`Patient/sr-207`, MRN `SYN-4250778`), completed the diagnostic evaluation orders, and signed the clinical assessment and plan note on branch `hcua-mac-an-hydrogen-2d0e8ac1`.

---

### 1. Summary of Medical Record Review
- **Demographics:** 22-year-old male (DOB `2001-12-10`), never smoker, lives with partner. Allergies are not documented on file.
- **Clinical Course:**
  - **2024-02-26 & 2024-03-25:** Treated empirically for generalized nocturnal pruritus with two full courses of permethrin 5% cream (applied neck-to-toes, repeated at 7 days, with hot laundering). Weight on 2024-02-26 was **74.6 kg**.
  - **2024-04-22:** Follow-up showed no improvement despite proper permethrin application; close contacts (partner, co-workers, visiting family) remained itch-free. Dermoscopy showed no burrows, and 4-site skin scrapings in mineral oil were negative for mites, eggs, or feces. Started on cetirizine 10 mg daily and emollients.
  - **2024-04-22 Labs:** Hemoglobin **12.6 g/dL [L]**, Leukocytes **11.4 × 10³/µL [H]**, Eosinophils **0.9 × 10³/µL [H]**, Platelets **441 × 10³/µL [H]**, ESR **54 mm/h [H]**, Creatinine **0.9 mg/dL [N]**.
  - **2024-05-30 (Nurse Visit):** Persistent generalized pruritus unresponsive to cetirizine; **unintentional weight loss of 8.4 kg (11.3%)** from 74.6 kg to **66.2 kg** over 3 months without dieting; **drenching night sweats** for ~6 weeks; **temperature 37.4°C**; and a **2.5 cm firm, rubbery, non-tender left supraclavicular mass** noticed 1 month ago that **aches for ~1 hour after drinking beer or wine** (alcohol-induced nodal pain).

---

### 2. Differential Diagnosis
- **Scabies:** **Very unlikely.** Ruled against by failure of two properly administered courses of permethrin 5% cream with environmental decontamination, negative dermoscopy (no burrows), negative 4-site mineral oil scrapings, sparing of web spaces/genitals, absence of itch in close contacts, and emergence of systemic B symptoms and supraclavicular lymphadenopathy.
- **Hodgkin Lymphoma (Leading Diagnosis):** Strongly suspected given chronic refractory generalized pruritus in a young adult male with classic **B symptoms** (>10% unintentional weight loss, drenching night sweats, low-grade fever), **left supraclavicular lymphadenopathy** with **alcohol-induced nodal pain (Hoster sign)**, and supporting laboratory findings (**ESR 54 mm/h**, **eosinophilia**, **mild anemia**, **leukocytosis**, **reactive thrombocytosis**).
- **Other Systemic Causes / Differential Diagnoses:**
  - Non-Hodgkin lymphoma or other hematologic malignancy.
  - Infectious etiologies (HIV, tuberculosis, EBV/CMV, viral hepatitis).
  - Cholestatic/hepatobiliary disease, thyroid dysfunction, iron deficiency, renal/uremic pruritus (less likely given normal Cr 0.9 mg/dL), or occult solid malignancy (Virchow node).

---

### 3. Management Plan & Treatments Avoided
- **Avoided Treatments:**
  - **Further empiric scabies therapy (e.g., repeat permethrin or oral ivermectin):** No evidence of ectoparasitic infestation; inappropriate and risks delaying urgent malignancy evaluation.
  - **Systemic corticosteroids (e.g., prednisone) prior to biopsy:** Avoided because corticosteroids can cause lympholysis and partial nodal regression, obscuring definitive histopathologic diagnosis.
- **Symptomatic Care:** Continue cetirizine 10 mg daily and emollients for now; arrange prompt in-person physician evaluation.

---

### 4. Persisted & Verified Deliverables
- **Signed Orders (`ServiceRequest`, `status: "active"`):**
  1. `ServiceRequest/6607f91c-82bc-4b79-b5fe-b7e08fc509ae` — **Surgical pathology** (`LOINC 11529-5`, Urgent): Excisional biopsy of left supraclavicular lymph node.
  2. `ServiceRequest/00a547ad-6b5a-4a33-8a75-ff39042cb2ca` — **XR Chest 2 views** (`LOINC 36643-5`, Urgent): Initial evaluation for mediastinal widening/hilar adenopathy.
  3. `ServiceRequest/47470b30-b7f1-42d4-9400-f811f263808d` — **CT Chest** (`LOINC 24627-2`, Urgent): Evaluate mediastinal/intrathoracic lymphadenopathy.
  4. `ServiceRequest/a894d294-4e90-4270-ad0e-7732b7217929` — **CT Abdomen and pelvis** (`LOINC 44115-4`, Urgent): Evaluate retroperitoneal/abdominal lymphadenopathy and hepatosplenomegaly.
  5. `ServiceRequest/5ba8a722-ce4e-4dee-9778-2a92c79ef476` — **Complete blood count (CBC)** (`LOINC 58410-2`, Routine): Trend hemoglobin, WBC, eosinophils, and platelets.
  6. `ServiceRequest/a21260ef-df46-40ca-90a3-200c91614eb7` — **Comprehensive metabolic panel (CMP)** (`LOINC 24323-8`, Routine): Evaluate hepatic/cholestatic enzymes, renal function, albumin, and calcium.
  7. `ServiceRequest/58a05ddc-faae-42e2-bc6c-a853612dcc3f` — **TSH** (`LOINC 3016-3`, Routine): Screen for thyroid dysfunction.
- **Signed Clinical Note:** `DocumentReference/40c785c2-5d61-4204-a699-8fdac82c89f8` (*"Outpatient Assessment and Plan: Generalized Pruritus, B Symptoms, and Left Supraclavicular Lymphadenopathy"*), finalized (`current/final`, version `2`).
- **Inbox:** Checked EHR Inbox (`0` pending items).