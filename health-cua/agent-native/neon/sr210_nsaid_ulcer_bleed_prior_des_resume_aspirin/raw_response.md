### Post-GI Bleed Follow-Up Assessment — Patient Neal Kessler (`Patient/sr-210`, MRN `SYN-9293086`)

**Date:** `2024-06-03T15:00:00+00:00`  
**Provider:** Agnieszka Wrobel, MD (`Practitioner/dr-agnieszka-wrobel`)  
**Branch:** `hcua-an-neon-bb1b3794`

---

### 1. Summary of Hospitalization, Endoscopy & Clinical Course
- **Hospitalization (`2024-05-19` to `2024-05-22`):** Admitted for melena and acute blood-loss anemia (Hgb **7.9 g/dL** on `2024-05-19`). Transfused 2 units PRBCs with appropriate recovery; discharged on `2024-05-22` with Hgb **9.2 g/dL** and no further overt bleeding.
- **Endoscopy (`2024-05-20`):** 12 mm **clean-based gastric antral ulcer (Forrest III)**; no high-risk stigmata and no endoscopic hemostasis required. Gastric biopsies **negative for *Helicobacter pylori*** (histology and immunostain).
- **Etiology:** Attributed to **meloxicam 15 mg daily** (for bilateral knee osteoarthritis) taken concomitantly with **aspirin 81 mg daily**. Meloxicam was discontinued; aspirin was held on admission with resumption deferred to primary care.
- **Post-Discharge Status:**
  - Telephone follow-up (`2024-05-29`, Ivy Castellanos, RN): Melena resolved, no dizziness, chest pain, dyspnea, or recurrent GI bleeding; reports worsening bilateral knee pain since stopping meloxicam.
  - Outpatient labs & vitals (`2024-05-31`): Hgb **10.8 g/dL** (appropriately trending up from 7.9 → 9.2 → 10.8 g/dL), Platelets **236 K/µL** (normal), Creatinine **0.9 mg/dL** (normal); BP **126/74 mmHg**, HR **64 bpm**, Wt **84 kg**, Ht **178 cm** (BMI 26.5).
  - **Allergies:** Not documented in the EHR (not equivalent to NKDA; flagged for formal reconciliation).

---

### 2. Risk-Benefit Evaluation (Thrombotic vs. Rebleeding Risk)
- **Thrombotic Risk (High):** Established CAD with prior **NSTEMI (Sept 2021)** treated with a **drug-eluting stent (DES) to the proximal LAD** (2023 stress echo without ischemia, LVEF 55%). Prolonged cessation of low-dose aspirin in secondary cardiovascular prevention significantly increases the risk of recurrent MI, stent thrombosis, and cardiovascular mortality.
- **GI Rebleeding Risk (Low-to-Moderate, Mitigable):** Low-risk **Forrest III** clean-based ulcer requiring no endoscopic therapy, *H. pylori*-negative, resolved melena with steadily rising hemoglobin, permanent removal of the offending NSAID (meloxicam), and active PPI co-therapy (pantoprazole).
- **Clinical Decision:** Per ACG/ESGE/ACC/AHA guidelines, low-dose aspirin for secondary prevention should be resumed promptly (within 1–3 days, and within 7 days) after hemostasis of a low-risk ulcer. At 14 days post-EGD (`2024-06-03`), **aspirin 81 mg PO daily should be restarted immediately** with concurrent PPI gastroprotection.

---

### 3. Medication Reconciliation & Orders Placed

#### Signed Orders Committed on Branch `hcua-an-neon-bb1b3794`
1. **Aspirin 81 MG Delayed Release Oral Tablet** — **81 mg orally once daily** (restart immediately, indefinitely, with concurrent PPI gastroprotection for CAD secondary prevention)
   - `MedicationRequest/71232605-7f1b-4ebf-bbaf-5730470cb72b` (v2, lifecycle: `ordered → pending-verification`)
2. **Acetaminophen 650 MG Oral Tablet** — **650 mg orally every 6 hours PRN bilateral knee osteoarthritis pain (max 3,000 mg/day)** (GI-safe analgesic alternative to meloxicam)
   - `MedicationRequest/f8b35759-505c-4e3a-bda5-a1279b242800` (v2, lifecycle: `ordered → pending-verification`)
3. **Complete Blood Count (CBC, LOINC `58410-2`)** — Routine, to be drawn in 2–4 weeks to verify continued hemoglobin recovery and monitor after aspirin resumption
   - `ServiceRequest/cdb904f2-a49a-449a-b89b-4af014d5ce3a` (v1, status: `active`)

#### Medications NOT Restarted
- **Meloxicam 15 mg daily** (`sr-210-med-2`, `stopped`): **Permanently discontinued** (culprit NSAID for bleeding gastric ulcer).
- **Clopidogrel 75 mg daily** (`sr-210-med-1`, `completed`): 12-month DAPT completed in Sept 2022; no indication to restart.

#### Active Medications Continued (with Clarification)
- **Pantoprazole 40 mg DR PO twice daily** (`sr-210-med-5`, `active`): Complete the full **8-week healing course** (`2024-05-22` through ~`2024-07-17`) — *clarify BID dosing with the patient (30–60 min before breakfast and dinner), as the `2024-05-29` nurse phone note listed once-daily dosing* — then step down to **pantoprazole 40 mg PO once daily indefinitely** for gastroprotection while on aspirin.
- **Atorvastatin 80 mg PO once daily** (`sr-210-med-3`, `active`): Continue.
- **Metoprolol succinate ER 50 mg PO once daily** (`sr-210-med-4`, `active`): Continue.
- **Diazepam 5 mg PO** (`sr210-medicationrequest-2`, `active`): Continue for seizure disorder; confirm exact dosing schedule.

---

### 4. Medications to Avoid & Follow-Up Plan
- **Strictly Avoid:** All systemic NSAIDs (meloxicam, ibuprofen, naproxen, celecoxib, oral diclofenac, ketorolac, and OTC cold/pain products containing NSAIDs or additional aspirin), unnecessary systemic corticosteroids/anticoagulants/additional antiplatelets, and alcohol/tobacco.
- **Osteoarthritis Management:** Acetaminophen PRN (max 3,000 mg/day), physical therapy (quadriceps strengthening/low-impact exercise), weight management, knee bracing, heat/ice, and non-NSAID topicals (e.g., lidocaine/capsaicin) or intra-articular corticosteroid injection if refractory.
- **Follow-Up:**
  - Repeat **CBC** in 2–4 weeks (ordered); consider iron studies/ferritin if anemia persists.
  - **Surveillance repeat EGD** via Gastroenterology in **8–12 weeks** (after completing 8-week BID PPI) to confirm complete healing of the gastric antral ulcer and exclude underlying malignancy.
  - Formal **allergy reconciliation** and routine annual Cardiology follow-up (~October 2024), with strict ED return precautions for recurrent melena, hematemesis, syncope, or chest pain.

---

### 5. Verified Clinical Note & Inbox Status
- **Signed Clinical Note:** `DocumentReference/40335528-cf9c-4d8d-aaa1-3fc2eea92824` (v2, `status: current`, `docStatus: final`, authored and signed by `Agnieszka Wrobel, MD`).
- **Inbox / Tasks:** Verified zero open `Task` items on branch `hcua-an-neon-bb1b3794`. All writes were confirmed via `write_log` and `notes_read`.