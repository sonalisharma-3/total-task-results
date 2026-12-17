### Hematology eConsult Evaluation & Management Summary

**Patient:** Sheree Wehner (`Patient/sr-244`, MRN `SYN-6828947`, DOB `1958-08-29`, 65-year-old female, weight `61 kg`)  
**Consultant:** Cassius Moreau, MD (`Practitioner/dr-cassius-moreau`)  
**Branch:** `hcua-an-hydrogen-db6e5ae7`

---

#### 1. Clinical Data Review
- **Platelet Trend:**
  - `2024-04-22`: `231 × 10³/µL` (Normal)
  - `2024-05-20`: `104 × 10³/µL` (Low; day of last nivolumab dose)
  - `2024-05-31`: `13 × 10³/µL` (Critically low; 94.4% decline from baseline)
- **Peripheral Blood Smear (`2024-05-31`, Pathology):**
  - Markedly decreased platelets confirmed on a **sodium citrate tube** with **no platelet clumping** (rules out pseudothrombocytopenia).
  - Occasional large platelets (consistent with peripheral platelet destruction/turnover).
  - Normocytic RBCs with **no schistocytes, spherocytes, or nucleated RBCs** (rules out MAHA/TTP/HUS/DIC).
  - Normal WBC morphology with no blasts.
- **Coagulation & Organ Function (`2024-05-31`):**
  - `INR`: `1.0`, `Fibrinogen`: `320 mg/dL` (normal)
  - `Hemoglobin`: `12.6 g/dL`, `WBC`: `6.4 × 10³/µL`, `MCV`: `89 fL` (normal)
  - `Creatinine`: `0.8 mg/dL`, `ALT`: `21 U/L` (normal)
  - HIV and Hepatitis C screening: Negative.
- **Medications & Exposures:**
  - Adjuvant **nivolumab 480 mg IV q4w** since November 2023 (last dose `2024-05-20`; held `2024-05-31`).
  - Acetaminophen 325 mg PO PRN for chronic low back pain.
  - No heparin exposure, no new medications/supplements, no recent infection or vaccination. Allergies are not documented in the chart.
- **Bleeding Symptoms:**
  - 4 days of bilateral shin petechiae and easy bruising (small extremity ecchymoses).
  - **No wet/active bleeding:** no wet purpura, gingival bleeding, epistaxis, hematuria, GI bleeding, or headache/neurologic symptoms.

---

#### 2. Etiology & Toxicity Grade
- **Most Likely Etiology:** **Immune checkpoint inhibitor (nivolumab)-induced immune thrombocytopenia (ICI-associated ITP / immune-mediated thrombocytopenia)** — an immune-related adverse event (irAE).
- **Toxicity Grade:** **CTCAE v5.0 Grade 4 Thrombocytopenia** (platelets `< 25 × 10³/µL`; current `13 × 10³/µL`).

---

#### 3. Management Plan & Persisted EHR Orders
1. **Systemic Corticosteroids (Ordered):**
   - **Prednisone 60 mg PO once daily** (~1 mg/kg/day for 61 kg), `MedicationRequest/198cc183-3015-4a97-8ae5-b49d147d6b7c` (`RxNorm 8640`, `lifecycle: ordered`). Continue until platelets recover to `≥ 50–100 × 10³/µL`, then taper slowly over 4–6 weeks.
   - **Omeprazole 20 mg PO once daily** for GI prophylaxis while on high-dose corticosteroids with severe thrombocytopenia, `MedicationRequest/c24c8058-df37-494e-8ff5-eece8d590bd5` (`RxNorm 7646`, `lifecycle: ordered`).
   - **IVIG Contingency:** If inadequate platelet response within 48–72 hours or if wet/mucosal bleeding develops, add **IVIG 1 g/kg/day IV for 1–2 days** (consider inpatient admission). Second-line options for refractory disease include TPO-RAs (romiplostim/eltrombopag) or rituximab (check HBV serology prior).
2. **Platelet Transfusion Decision:**
   - **Not indicated** at this time. In immune-mediated thrombocytopenia without active/wet bleeding and platelets `> 10 × 10³/µL` (`13 × 10³/µL` with dry cutaneous petechiae/ecchymoses only), transfused platelets are rapidly destroyed. Transfuse platelets immediately only if active/life-threatening bleeding, wet purpura, or CNS/GI/GU hemorrhage develops (alongside IVIG and IV methylprednisolone).
3. **Immunotherapy Recommendation:**
   - **Permanently discontinue nivolumab** per ASCO/NCCN guidelines for Grade 4 hematologic irAE. Do not rechallenge.
4. **Monitoring & Follow-Up (Ordered):**
   - **Urgent Complete Blood Count (CBC):** `ServiceRequest/76aee54f-e0cd-4a98-a816-d79bcc2a1abb` (`LOINC 58410-2`, `priority: urgent`, `status: active`) to repeat in 24–48 hours, then 2–3×/week until stable recovery.
   - Recommend baseline hemolysis/workup labs (reticulocyte count, LDH, haptoglobin, total/direct bilirubin, TSH, HBV panel) if not yet obtained, strict bleeding precautions (avoid trauma, NSAIDs, aspirin, anticoagulants, IM injections), ED return precautions for any wet/mucosal bleeding or severe headache, and hematology follow-up in 48–72 hours.

---

#### 4. Signed Documentation
- **Signed eConsult Note:** `DocumentReference/e9cf3aae-7fa3-4113-a474-12f445600961` (`status: current`, `docStatus: final`, `versionId: 3`), authored by Cassius Moreau, MD (`Practitioner/dr-cassius-moreau`). Verified via `notes_read` and `meds_reconcile`.