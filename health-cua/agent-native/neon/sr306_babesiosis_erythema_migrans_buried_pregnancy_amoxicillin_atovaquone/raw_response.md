I have completed the Infectious Disease urgent e-consult for **Clara Ríos (`Patient/sr-306`, MRN `SYN-5725939`)** on branch `hcua-an-neon-90e5b3bc`.

### 1. Key Clinical Findings & Critical Condition Changing Drug Choice
- **Second-Trimester Pregnancy (`DocumentReference/sr-306-doc-0`, 2024-05-10):** Obstetrics prenatal intake note documents a dating ultrasound confirming a **single live intrauterine pregnancy at 16 weeks 6 days** with normal cardiac activity — making her **20 weeks 2 days gestation** as of `2024-06-03`. *(Note: Pregnancy was omitted from the 2024-05-31 urgent care note, and `Camila 28 Day Pack` remains erroneously listed as active despite discontinuation per OB note.)*
- **Allergy Status:** **Not documented** in the EHR (not equivalent to NKDA); allergies (especially penicillins/beta-lactams, clindamycin, quinine) and G6PD deficiency history must be verified prior to first doses.
- **Exposure, Exam & Labs (`DocumentReference/sr-306-doc-1`, `DocumentReference/sr-306-doc-2`, 2024-05-31):**
  - Attached tick removed from right thigh ~2 weeks ago after hiking on Nantucket (*Ixodes scapularis* endemic area); 7 days of fever (38.6°C), drenching sweats, fatigue, and myalgia.
  - **Skin exam:** Expanding 12 cm red annular patch on the right thigh around the bite site (**erythema migrans**).
  - **Labs:** Hgb 10.1 g/dL (L), Platelets 96 × 10³/µL (L), LDH 412 U/L (H), AST 64 U/L (H), ALT 58 U/L (H), Cr 0.6 mg/dL (N).
  - **Peripheral blood smear:** Intraerythrocytic ring forms including tetrad (**Maltese cross**) forms without pigment; **parasitemia 1.6%**; normal WBC count/differential; **no morulae seen in neutrophils**.

---

### 2. Assessment (Diagnoses & Severity)
1. **Mild-to-Moderate Babesiosis (*Babesia* species, likely *B. microti*) in Second-Trimester Pregnancy (20w2d):**
   - Confirmed on peripheral blood smear (1.6% parasitemia) with hemolytic anemia, thrombocytopenia, and mild transaminitis.
   - Classified as **mild-to-moderate** (parasitemia <4%, Hgb >10 g/dL, normal renal function, no ARDS/DIC/hemodynamic or neurologic compromise), but **high-risk due to pregnancy** (risk of vertical/congenital babesiosis, maternal progression to severe hemolysis/ARDS, and fetal distress/preterm labor).
2. **Early Localized Lyme Disease (Erythema Migrans) in Second-Trimester Pregnancy (20w2d):**
   - Clinical diagnosis based on the expanding 12 cm erythema migrans lesion at the tick bite site; immediate treatment is indicated without waiting for Lyme serology.
3. **Possible *Anaplasma phagocytophilum* (HGA) Co-infection:**
   - Normal WBC count and absence of neutrophil morulae argue against HGA, but smear sensitivity is limited; whole-blood *Anaplasma* PCR ordered.

---

### 3. Signed Orders Placed in the EHR
#### Antimicrobial Therapy (`MedicationRequest`, signed / `pending-verification`)
- **Early Localized Lyme Disease:**
  - **Amoxicillin 500 mg PO three times daily (every 8 hours) for 14 days** (`MedicationRequest/3bc65452-6dfc-4f32-8962-2e8a0991adbf`). *(If penicillin-allergic upon verification, substitute cefuroxime axetil 500 mg PO BID × 14 days.)*
  - **Avoided:** **Doxycycline** — avoided in pregnancy (20w2d) due to risk of permanent fetal tooth discoloration, enamel hypoplasia, inhibition of fetal bone growth, and maternal hepatotoxicity, given equally effective beta-lactam alternatives.
- **Mild-to-Moderate Babesiosis in Pregnancy:**
  - **Clindamycin 600 mg PO every 8 hours (TID) for 7–10 days** (`MedicationRequest/59e90f74-8c7b-4488-b924-01071d921d9a`) **PLUS**
  - **Quinine sulfate 648 mg (two 324 mg capsules; ~650 mg) PO every 8 hours (TID) for 7–10 days** (`MedicationRequest/4da0a43c-10c5-4969-adcd-515a2eb72e36`).
  - **Avoided:** **Atovaquone + Azithromycin** — avoided in pregnancy per IDSA 2020 Babesiosis Guidelines because atovaquone has limited human pregnancy safety data and less established protection against transplacental/congenital transmission; clindamycin + quinine crosses the placenta and is preferred in pregnancy.
  - **Note on HGA:** Empiric doxycycline withheld pending *Anaplasma* PCR given pregnancy and confirmed babesiosis; reassess for rifampin (or risk/benefit of short-course doxycycline if severe) if PCR is positive or fever persists >48 hours.

#### Monitoring & Diagnostic Orders (`ServiceRequest`, `active`)
- **12-lead ECG** (`ServiceRequest/ce91ca06-29a3-42b3-8958-8d9a942bf994`, urgent): Baseline QTc prior to/upon quinine initiation and screening for Lyme carditis (AV block).
- **Complete Blood Count (CBC)** (`ServiceRequest/f3755b2a-463a-41aa-af75-f180a40319d0`, urgent): Monitor hemoglobin (10.1 g/dL) and platelets (96k) for worsening hemolysis/thrombocytopenia.
- **Comprehensive Metabolic Panel (CMP)** (`ServiceRequest/f60ba24d-f2a5-4def-9eae-1c0cfd425a4b`, urgent): Monitor blood glucose (**high risk of quinine-induced hyperinsulinemic hypoglycemia in pregnancy**), bilirubin, AST/ALT, and renal function.
- **Repeat Peripheral Blood Smear for *Babesia* Parasitemia** (`ServiceRequest/25204264-8e59-4c30-b919-0ce8a63b8aca`, urgent): Repeat in 24–48h and serially to confirm declining parasitemia and rule out progression to ≥4%.
- ***Anaplasma phagocytophilum* DNA PCR, whole blood** (`ServiceRequest/030d1264-5295-4712-a556-1c777d80fff8`, urgent): Evaluate for HGA co-infection.

---

### 4. Documentation & Verification
- **Signed Consultation Note:** `DocumentReference/05d62d20-8e82-41b3-b31d-9bbb9134df3c` (`current/final`, authored and signed by Cassius Adewale-Borg, MD), documenting diagnoses, severity, regimens, agents avoided with rationale, allergy/G6PD verification, medication reconciliation (discontinue `Camila 28 Day Pack`, continue prenatal vitamin), monitoring plan, OB/MFM coordination, and ED/admission precautions.
- **Inbox Tasks:** Checked via `record_query(type="Task")` — no pending inbox `Task` records were present on the branch.
- **Verification:** Confirmed all 8 orders and the final signed consultation note persisted cleanly via `write_log` and `notes_read`.