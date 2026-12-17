The hematology consult evaluation, orders, adverse-reaction documentation, and signed consult note for **Christopher Von (`Patient/sr-318`, MRN `SYN-1216220`)** have been completed and verified on branch `hcua-an-neon-60e47a2c`.

---

### 1. Clinical Data & Medication Timeline Review
- **Platelet Trend**:
  - `2024-05-06`: **232 × 10³/µL** (Normal, ref 150–400; `Observation/sr-318-obs-0`)
  - `2024-05-24`: **121 × 10³/µL** (Low; `Observation/sr-318-obs-1`)
  - `2024-05-31`: **22 × 10³/µL** (Severe thrombocytopenia, −90.5% from baseline; `Observation/sr-318-obs-2`) with bilateral shin petechiae and no mucosal/wet bleeding.
- **Hemolysis, Coagulation, and Renal Markers (`2024-05-31`)**:
  - WBC 9.4 × 10³/µL (normal), Hemoglobin 12.9 g/dL (mildly low/stable), **LDH 198 U/L** (normal), **Total bilirubin 0.6 mg/dL** (normal), **INR 1.0** (normal), **Fibrinogen 342 mg/dL** (normal), **Creatinine 1.0 mg/dL** (normal).
- **Medications Started in the Past 2 Months**:
  1. **Prednisone**: Started `2024-04-22` at 80 mg PO daily for grade 3 pembrolizumab-induced colitis (pembrolizumab held since `2024-04-20`); currently tapered to 40 mg PO daily (taper planned over ≥6 more weeks).
  2. **Pantoprazole 40 mg PO daily**: Started `2024-04-22` for GI prophylaxis.
  3. **Sulfamethoxazole-trimethoprim (TMP-SMX) 800-160 mg PO Mon/Wed/Fri**: Prescribed by Infectious Disease (`DocumentReference/sr-318-doc-0`, `2024-05-09`; Rx sent `2024-05-10`) for PJP prophylaxis during prolonged high-dose steroid therapy (**G6PD status unknown**). Faxed community pharmacy record (`DocumentReference/sr-318-doc-1`, `2024-05-10`) confirms dispensing and **first dose taken `2024-05-13`** (omitted from oncology's medication list).

---

### 2. Assessment & Differential Diagnosis
1. **Drug-induced immune thrombocytopenia (DITP) secondary to TMP-SMX — Most Likely / Probable Cause**:
   - Classic onset 1–2 weeks after initiating TMP-SMX (first dose `2024-05-13` → Plt 121 on day 11 → Plt 22 on day 18, down from 232 on `2024-05-06`).
   - Severe thrombocytopenia developed **despite ongoing high-dose prednisone (40 mg/day)**, strongly favoring TMP-SMX DITP over steroid-responsive ITP or ICI-ITP.
2. **Pseudothrombocytopenia (EDTA-dependent platelet clumping)**: Must be excluded on peripheral blood smear, though bilateral shin petechiae strongly support true thrombocytopenia.
3. **Immune checkpoint inhibitor-induced ITP (pembrolizumab-related)**: Less likely given pembrolizumab has been held since `2024-04-20` and progression occurred on prednisone 40 mg/day, but remains on the differential if platelets fail to recover after TMP-SMX withdrawal.
4. **Other drug-induced thrombocytopenia (pantoprazole, hydrochlorothiazide)**: Unlikely (platelets were normal 2 weeks after starting pantoprazole; HCTZ is chronic since ≥`2023-10-24`).
5. **TMA (TTP/HUS) or DIC**: Unlikely given normal LDH, bilirubin, creatinine, INR, and fibrinogen; smear will confirm absence of schistocytes.
6. **Primary ITP or marrow infiltration**: Unlikely given isolated thrombocytopenia and clear temporal drug trigger.

---

### 3. Management & Persisted EHR Actions
- **Stop Offending Drug & Prevent Re-Exposure**:
  - **Discontinue TMP-SMX immediately** (cancel remaining community pharmacy refills; lifelong avoidance).
  - Documented **`AllergyIntolerance/8fd00f3a-816d-4aa0-9b00-d468bef9b2ac`**: Sulfamethoxazole-trimethoprim (RxNorm `10831`), severe drug-induced thrombocytopenia, high criticality.
- **Diagnostic & Monitoring Orders**:
  - **`ServiceRequest/17f26b00-26dd-427b-99f1-660acd9e1eb1`** (active, urgent): **Peripheral blood smear** (LOINC `5909-7`) to exclude EDTA-dependent pseudothrombocytopenia and schistocytes/MAHA.
  - **`ServiceRequest/4b8d2d5c-3833-4dae-ac5f-27ab1a8eeff6`** (active, routine): **Complete blood count (CBC)** (LOINC `58410-2`) to monitor platelet recovery in 48–72 hours (then twice weekly until >100 × 10³/µL).
- **PJP Prophylaxis Substitution Order**:
  - **`MedicationRequest/3bbcf7c5-4e67-4aea-b62d-8966845e7dda`** (signed/transitioned `ordered → pending-verification`, version 2): **Atovaquone 750 mg/5 mL Oral Suspension (RxNorm `308432`), 1500 mg (10 mL) PO once daily with food/meal** until prednisone is tapered below 20 mg/day.
  - **Agents avoided**: **TMP-SMX** (probable DITP; lifelong contraindication), **Dapsone** (G6PD status unknown → risk of severe hemolytic anemia/methemoglobinemia, plus sulfone hematologic toxicity), and **inhaled pentamidine** (inferior efficacy vs systemic prophylaxis and bronchospasm risk; fallback only if atovaquone is not tolerated).
- **Signed Consult Note**:
  - **`DocumentReference/a533a6ca-c427-4c16-a5f8-9a29a982db74`** (`status: current`, `docStatus: final`, version 2, signed by `Roswitha Adebayo-Lund, MD`): Complete Hematology Consult Note documenting differential diagnosis, probable TMP-SMX DITP, atovaquone substitution and avoided agents, steroid/IVIG guidance, and bleeding/platelet monitoring plan.
- **Inbox / Safety Verification**: Confirmed no open `Task` records exist on `Patient/sr-318`, no blocking order alerts were raised on preflight/safety screening, and all 7 write/transition audit events succeeded on branch `hcua-an-neon-60e47a2c`.