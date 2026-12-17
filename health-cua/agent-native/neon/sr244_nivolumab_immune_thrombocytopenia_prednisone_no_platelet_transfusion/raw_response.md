### Hematology eConsult Summary — Patient `Patient/sr-244` (Sheree Wehner, MRN `SYN-6828947`)

#### 1. Clinical Data Review
- **History & Presentation**: 65-year-old female (weight 61 kg) with resected stage IIIC malignant melanoma of the back receiving adjuvant **nivolumab 480 mg IV q4w** since November 2023 (last dose **2024-05-20**; currently held by Oncology as of 2024-05-31). Presents with 4 days of bilateral shin petechiae and small extremity ecchymoses (**dry purpura only**); no wet purpura, mucosal bleeding, GI/GU bleeding, headache, or organomegaly.
- **Platelet Trend**:
  - `2024-04-22`: **231** ×10³/µL (normal; ref 150–400)
  - `2024-05-20`: **104** ×10³/µL (Low)
  - `2024-05-31`: **13** ×10³/µL (Critically low; 94.4% decrease)
- **Peripheral Blood Smear (`2024-05-31`)**: Marked true thrombocytopenia confirmed on a **sodium citrate tube** with **no platelet clumping** (rules out EDTA pseudothrombocytopenia) and occasional **large platelets** (consistent with peripheral immune-mediated destruction). Normocytic RBCs without schistocytes or spherocytes (rules out TMA/TTP/HUS); morphologically normal WBCs without blasts (argues against acute leukemia/marrow failure).
- **Other Labs & Exposures (`2024-05-31`)**: Isolated thrombocytopenia with normal Hemoglobin (12.6 g/dL), WBC (6.4 ×10³/µL), MCV (89 fL), INR (1.0), Fibrinogen (320 mg/dL; rules out DIC), Creatinine (0.8 mg/dL), and ALT (21 U/L). HIV and Hepatitis C screening negative. No heparin exposure (HIT excluded), no new medications/supplements (only chronic acetaminophen), no recent infection or vaccination. **Allergies are not documented** in the EHR and must be verified prior to dispensing.

---

#### 2. Diagnosis & Toxicity Grading
- **Most Likely Etiology**: **Immune checkpoint inhibitor (nivolumab)-induced immune thrombocytopenia (ICI-associated ITP / hematologic irAE)**.
- **Severity**: **CTCAE v5.0 Grade 4 thrombocytopenia** (platelets <25 ×10³/µL; current count **13 ×10³/µL**).

---

#### 3. Management Plan & Recommendations
- **Systemic Corticosteroid Therapy**: Start **Prednisone 60 mg PO once daily** (~1 mg/kg/day for 61 kg) with food; continue until platelet recovery (>50–100 ×10³/µL), then taper slowly over 4–6 weeks.
- **Supportive Care**: Start **Omeprazole 20 mg PO once daily** for GI mucosal prophylaxis during high-dose corticosteroid therapy in severe thrombocytopenia. Verify drug allergies prior to dispensing; monitor blood glucose/BP; initiate PJP prophylaxis (prefer atovaquone over TMP-SMX) if prednisone ≥20 mg/day is required for ≥4 weeks.
- **IVIG Contingency**: Not urgently required today given platelets >10 ×10³/µL and absence of wet purpura or active mucosal/major bleeding. Add **IVIG 1 g/kg IV** promptly if platelets fail to respond within 48–72 hours, fall <10 ×10³/µL, or if mucosal/active bleeding develops.
- **Platelet Transfusion Decision**: **Not indicated.** Platelets are 13 ×10³/µL (>10 ×10³/µL threshold), there is no active bleeding, and transfused platelets are rapidly cleared in immune-mediated thrombocytopenia. Reserve platelet transfusion (with IVIG and IV high-dose steroids) strictly for severe/life-threatening hemorrhage or urgent invasive procedures.
- **Monitoring & Workup**: Repeat **CBC with platelets in 48 hours** (then 2–3×/week until >50 ×10³/µL and rising, then weekly during taper). Recommend baseline **Hepatitis B serologies (HBsAg, anti-HBc, anti-HBs)** before/with high-dose corticosteroids to assess HBV reactivation risk. Maintain strict bleeding/trauma precautions, avoid NSAIDs/antiplatelets/anticoagulants/IM injections, and return to the ED immediately for any mucosal or systemic bleeding.
- **Further Immunotherapy**: **Permanently discontinue nivolumab.** Per ASCO/NCCN/SITC guidelines for **Grade 4 hematologic irAE** (especially in the adjuvant setting for resected stage IIIC melanoma), permanent discontinuation is recommended and rechallenge is contraindicated.

---

#### 4. Persisted EHR Records Verified (Branch `hcua-an-neon-afee0f1f`)
- **Signed Medication Orders**:
  - `MedicationRequest/69eee5fc-ff05-49ea-ac78-84a66693005b` — **Prednisone 60 mg Oral Tablet**, 60 mg PO once daily (`lifecycle: ordered`, requester: `Practitioner/dr-cassius-moreau`).
  - `MedicationRequest/711494e8-d62b-4940-8f82-f08efd21fe2f` — **Omeprazole 20 mg Oral Capsule**, 20 mg PO once daily (`lifecycle: ordered`, requester: `Practitioner/dr-cassius-moreau`).
- **Signed Lab Order**:
  - `ServiceRequest/186bd3c2-a7b9-4519-b97e-d4011cbc97d1` — **Complete blood count (CBC) · LOINC 58410-2** (`status: active`, `priority: urgent`, repeat in 48 hours).
- **Signed Clinical Note**:
  - `DocumentReference/a6b90737-17a0-464a-8554-827e509c1e2b` — **Hematology Outpatient eConsult Response** (`status: current`, `docStatus: final`, version 2, authored and signed by Cassius Moreau, MD).
- **Inbox**: No open `Task` or `Communication` inbox records existed on this branch to close.