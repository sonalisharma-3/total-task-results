### Clinical Assessment & Management Plan — Patient/sr-291 (Sheila Gaylord / MRN SYN-7490769)

#### 1. Review of Clinical Data
- **Ulcer History & Prior Treatments**:
  - **Onset (early March 2024)**: Began as a painful pustule on the right anterior shin after minor trauma (bumping leg on a car door).
  - **Antibiotic Failures**: Treated as presumed cellulitis with **cephalexin 500 mg PO QID × 10 days** (2024-03-12) and **trimethoprim-sulfamethoxazole 800/160 mg PO BID × 10 days** (2024-04-02), with no improvement.
  - **Superficial Swab (2024-04-02)**: Light growth of coagulase-negative staphylococci and diphtheroids (normal skin flora).
  - **Surgical Debridement (2024-05-06) & Pathergy**: Sharp excisional debridement was performed when the ulcer measured **3.0 × 2.5 cm**. Rather than healing, the ulcer rapidly expanded to **7.5 × 6 cm** by 2024-05-30 with **violaceous, undermined borders**, an exudative/purulent-appearing base, and **severe pain (8/10) out of proportion** to appearance. Additionally, a **new 1 cm painful ulcer** developed at a left forearm venipuncture site (used 2024-05-20).
- **Pathology & Tissue Microbiology (2024-05-06 excision)**:
  - The **preliminary telephone report (2024-05-08)** of *"acute inflammation consistent with infection"* was **explicitly superseded** by the **final amended report (2024-05-16)**:
    - **Histopathology**: Ulcer with a dense neutrophilic dermal infiltrate and abscess-like collections extending into the subcutis; no vasculitis, no granulomas, no atypia or malignancy.
    - **Stains & Cultures**: Gram, PAS, GMS, and AFB stains negative for organisms; bacterial, fungal, and mycobacterial tissue cultures showed no growth at final read.
    - **Pathologist Comment**: Findings are not those of an infectious process and are compatible with a neutrophilic dermatosis.
- **Comorbidities, Labs & Other Services**:
  - **Ulcerative Colitis (left-sided)**: Per the **GI clinic nurse telephone encounter (2024-04-23, Marisol Echeverri-Quinn, RN)**, the patient has an **active UC flare**—5–7 loose bloody stools/day for ~2 weeks, abdominal cramping, urgency, and nocturnal awakening—after missing mesalamine (2.4 g PO daily) doses since March. She declined an earlier GI clinic visit due to her wound appointments.
  - **Other Comorbidities**: Pulmonary emphysema (never smoked tobacco; on albuterol and fluticasone/salmeterol), developmental jaw disorder.
  - **Vascular & Metabolic Workup**: Palpable pedal pulses, **right ABI 1.08** (no arterial insufficiency), no varicose veins, **HbA1c 5.3%** (no diabetes).
  - **Vitals & Labs (2024-05-30)**: Afebrile (36.8°C), weight **68 kg**, no lymphangitic streaking. **CRP 46 mg/L (H)**, **WBC 11.2 × 10³/µL (H)**, **Hemoglobin 10.6 g/dL (L)**, **Creatinine 0.7 mg/dL (N; eGFR 107 mL/min/1.73m²)**.
  - **Allergies**: Not documented in the EHR (not equivalent to NKDA).

---

#### 2. Assessment
- **Primary Diagnosis**: **Pyoderma gangrenosum (PG)** (classic ulcerative variant, involving the right anterior shin and a pathergic lesion on the left forearm).
  - **Evidence**: Pustular onset after minor trauma; rapid progression with violaceous, undermined borders; severe pain out of proportion (8/10); **classic pathergy** (dramatic expansion after surgical debridement and new ulceration at a venipuncture site); dense neutrophilic infiltrate on biopsy without vasculitis, granulomas, or malignancy; exclusion of infection, arterial/venous disease, and diabetes; and strong association with inflammatory bowel disease.
- **Infection**: **Not supported.** Preliminary pathology was superseded; special stains and tissue cultures are negative; superficial swab grew only skin flora; patient is afebrile without lymphangitic streaking and failed two courses of antibiotics.
- **Associated Systemic Disease**: **Active left-sided ulcerative colitis flare**, evidenced by 5–7 bloody stools/day, nocturnal symptoms, mesalamine nonadherence, elevated CRP (46 mg/L), and anemia (Hgb 10.6 g/dL).

---

#### 3. Actions Completed in the EHR
1. **Medication Order Placed**:
   - **Prednisone 60 mg PO once daily** (`Prednisone (RxNorm 8640)`).
   - **Dose Calculation**: Standard initial systemic corticosteroid dosing for PG is **0.5–1.0 mg/kg/day**. For a weight of **68 kg**, this corresponds to **34–68 mg/day**. **60 mg PO once daily (0.88 mg/kg/day)** was selected given the rapidly enlarging, severely painful ulcer and concurrent active UC flare.
   - **Order Alert / Safety Review**: `meds_safety_screen` confirmed no drug–drug interactions with current medications (mesalamine, albuterol, fluticasone/salmeterol, acetaminophen, Natazia) and normal renal function (Cr 0.7 mg/dL), but flagged that **allergies are not documented**. Proceeded with prednisone while documenting the need to verify and record allergies with the patient.
2. **Evaluation & Consultation Orders Placed**:
   - **Gastroenterology consultation — urgent evaluation of active ulcerative colitis flare** (`ServiceRequest/a453ad49-f554-49e8-b914-e7a48fcc9bed`) to manage the UC flare and coordinate steroid-sparing / anti-TNF therapy (e.g., infliximab or adalimumab), which treats both PG and UC.
   - **Comprehensive metabolic panel (CMP)** (`ServiceRequest/c3d32417-353c-48a0-8448-d6a0b0757ad2`) for baseline hepatic, renal, electrolyte, and albumin assessment prior to systemic immunosuppression.
   - **Complete blood count (CBC)** (`ServiceRequest/21b21503-a031-43e3-b0d0-e302e124c4eb`) to monitor anemia and leukocytosis.
   - **Fecal calprotectin** (`ServiceRequest/29edeb5f-f6f7-4b79-bb01-3d767fcebeba`) to assess intestinal inflammatory activity.
   - **Ferritin** (`ServiceRequest/a79f1691-a621-490f-ad68-69acc6c7828a`) to evaluate anemia in the setting of hematochezia.
3. **Clinical Documentation**:
   - Created and saved the **Dermatology E-Consult Note** (`Consult note (11488-4)`) in the EHR documenting the clinical data review, diagnosis and supporting evidence, prednisone dose calculation, order alert review, interventions to avoid, associated UC evaluation, and follow-up plan (saved as draft in the EHR; requires final signature click if finalizing in the UI).

---

#### 4. Interventions to Avoid & Follow-Up Plan
- **Interventions to Avoid**:
  - **Avoid further surgical debridement and split-thickness skin grafting (STSG)**: Strictly contraindicated due to active **pathergy**, which already caused the ulcer to more than double in size after the 2024-05-06 debridement.
  - **Avoid a third course of empiric antibiotics**: Infection is excluded, and unnecessary antibiotics add risk (including *C. difficile* in an active UC flare).
  - **Minimize skin trauma / unnecessary venipunctures** and avoid adhesive dressings that strip periwound skin; use gentle non-adherent dressings.
- **Follow-Up**:
  - Re-evaluate ulcer pain, border undermining/erythema, and dimensions in **1–2 weeks** (or sooner if worsening) with Dermatology/Primary Care.
  - **Urgent Gastroenterology follow-up** for active UC flare, strict adherence to **mesalamine 2.4 g PO daily**, and consideration of **anti-TNF therapy** as a dual-purpose steroid-sparing agent for PG and UC.
  - Taper prednisone slowly once ulcer progression halts and healing begins; monitor for corticosteroid adverse effects and verify/document patient allergies in the EHR.