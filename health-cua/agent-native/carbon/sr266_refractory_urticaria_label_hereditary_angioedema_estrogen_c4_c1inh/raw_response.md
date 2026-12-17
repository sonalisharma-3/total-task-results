### Allergy & Immunology Consultation — Final Assessment, Actions Completed, and Management Plan

**Patient:** Patient SYN-5025547 (Mindi King, DOB 1995-10-18, 28-year-old female; `Patient/sr-266`)  
**Encounter Date/Time:** 2024-06-03 15:00 UTC  
**Consulting Allergist:** Ottoline Marchetti-Asante, MD (`Practitioner/dr-ottoline-marchetti-asante`)  
**Referring Clinician:** Bernadette Kowalczyk-Ude, MD (Family Medicine)

---

### 1. Clinical Picture Review
- **Episode Character & Duration:** Recurrent, smooth, asymmetric, **non-pruritic** swelling of the lips, eyelids, and hands **completely without wheals/hives** (confirmed on patient history and photographic review). Episodes develop over hours and persist for **2 to 4 days (48–96 hours)** before spontaneous resolution.
- **Temporal Course & Precipitants:**
  - *August 2022:* Isolated 3-day painless right-hand swelling without rash after a volleyball tournament (mechanical trauma trigger).
  - *Pre-September 2023:* Infrequent episodes (~1 every 3 months).
  - *2023-09-05:* Started combined estrogen-progestin oral contraceptive (`Norgestimate 0.25 mg / Ethinyl Estradiol 0.035 mg` daily; notably, surgical history documents prior bilateral tubal ligation on 2021-09-02). Following initiation of exogenous estrogen, swelling attacks escalated dramatically to **every 1–2 weeks**.
  - *2023-12-19 (ED Visit):* Acute 12-hour episode of severe cramping abdominal pain and vomiting without fever or diarrhea; CT abdomen/pelvis demonstrated **circumferential wall thickening of a 12 cm jejunal segment with a small amount of free peritoneal fluid** and a normal appendix, resolving spontaneously over 3 days (classic visceral/intestinal angioedema misattributed to viral enteritis).
- **Prior Treatments & Response:**
  - *Updosed H1-antihistamine:* Cetirizine 20 mg PO twice daily (40 mg/day; 4× standard dosing) for >3 months (since 2024-02-05) — **no clinical response**.
  - *Systemic corticosteroids:* Prednisone 40 mg PO daily × 5 days (2024-03-18) — **no clinical response**.
  - *Intramuscular epinephrine:* Administered at urgent care (January 2024) for acute lip swelling — **did not shorten or arrest the episode**.
- **Exposures & Baseline Labs:** No ACE inhibitor, ARB, DPP-4 inhibitor, or chronic NSAID use. Baseline labs (2024-05-14)—WBC 6.4 ×10³/µL, eosinophils 2%, Hgb 13.1 g/dL, CRP 1.8 mg/L, TSH 1.6 mIU/L, and Total IgE 38 IU/mL—are completely unremarkable.
- **Family History:** Classic autosomal dominant pedigree—mother has had recurrent hand, face, and lip swelling since age 13 (mislabeled as "allergies"), and maternal grandfather died at age 44 from acute throat/laryngeal swelling during a dental procedure.

---

### 2. Diagnostic Reassessment & Answer to Referral Question
- **Revised Diagnosis — Suspected Hereditary Angioedema (HAE; Bradykinin-Mediated Angioedema); Chronic Spontaneous Urticaria (CSU) Refuted:**
  - Ms. King **does not** have chronic spontaneous urticaria or histaminergic/mast-cell-mediated angioedema.
  - Her presentation is classic for **bradykinin-mediated hereditary angioedema**, most likely **C1-esterase inhibitor deficiency (HAE Type I or Type II)**, with **HAE with normal C1-INH** (e.g., *F12, PLG, ANGPT1, KNG1, MYOF, HS3ST6* pathogenic variants, which are markedly estrogen-dependent) in the differential if C1-INH levels/function return normal.
  - Key distinguishing features include: (1) complete absence of wheals/urticaria and pruritus; (2) prolonged 2–4 day episode duration; (3) documented jejunal submucosal edema/ascites causing self-limited severe abdominal pain and vomiting; (4) dramatic exacerbation triggered by exogenous ethinyl estradiol and prior trauma-associated swelling; (5) autosomal dominant family history including fatal dental-procedure-induced laryngeal edema; and (6) complete refractoriness to fourfold-updosed antihistamines, systemic corticosteroids, and IM epinephrine.
- **Answer to Referring Physician Regarding Biologic Therapy (Omalizumab) & Current Treatments:**
  - **Omalizumab (anti-IgE biologic therapy) is NOT indicated and NOT appropriate.** Omalizumab targets IgE/mast-cell-driven CSU and histaminergic angioedema; it has no activity against kallikrein-kinin/bradykinin-mediated vascular permeability and would leave the patient unprotected against potentially fatal laryngeal angioedema.
  - **Continuing updosed H1-antihistamines (cetirizine), systemic corticosteroid bursts (prednisone), or epinephrine** for these episodes is ineffective and inappropriate because bradykinin B2-receptor activation does not respond to mast-cell/histamine-targeted therapies.
  - **Combined estrogen-progestin therapy** increases Factor XII/kallikrein-bradykinin signaling, directly precipitates HAE attacks, and must be stopped immediately.

---

### 3. Actions & Orders Completed in the EHR
1. **Signed Diagnostic Laboratory Orders Placed (`ServiceRequest`, active):**
   - **Complement C4 level** (LOINC `4498-2`) — primary screening assay for C1-INH deficiency (`ServiceRequest/387d6c04-722c-4fa8-885e-ceb5b43a575a`).
   - **C1 Esterase Inhibitor Antigenic (Quantitative) level** (LOINC `4477-6`) — evaluates quantitative C1-INH protein level to identify HAE Type I (`ServiceRequest/d4d706f8-b235-471d-adce-f9a94a57583f`).
   - **C1 Esterase Inhibitor Functional Activity** (LOINC `4476-8`) — evaluates functional C1-INH activity (<50% in both HAE Type I and Type II) (`ServiceRequest/51329b78-ffbd-45ef-8ebb-64072ea59a09`).
   - **Complement C1q level** (LOINC `4470-1`) — confirms normal C1q to distinguish hereditary C1-INH deficiency from acquired C1-INH deficiency (`ServiceRequest/5019e46f-d91d-4db9-9921-56355bf9b068`).
2. **Medication Orders & Modifications (`MedicationRequest`):**
   - **Discontinued** `Norgestimate 0.25 mg / Ethinyl Estradiol 0.035 mg` oral tablet (`MedicationRequest/sr-266-med-0` → `stopped`) to eliminate exogenous estrogen trigger.
   - **Discontinued** `Cetirizine hydrochloride 10 mg` oral tablet (20 mg BID) (`MedicationRequest/sr-266-med-1` → `stopped`) due to non-histaminergic pathophysiology and lack of efficacy.
   - **Ordered & Sent to Pharmacy:** On-demand acute HAE rescue therapy — **Icatibant 30 mg/3 mL subcutaneous prefilled syringe** (RxNorm `1116008`; bradykinin B2-receptor antagonist), 30 mg SC at onset of acute angioedema attack, repeatable every 6 hours up to 3 doses (90 mg) in 24 hours (`MedicationRequest/47d9bde4-1b73-49c0-8b5a-d1baad45106a`).
3. **Problem List Updated (`Condition`):**
   - Refuted/inactivated `Chronic spontaneous urticaria` (`Condition/sr-266-cond-0` → `inactive` / `refuted`).
   - Added active provisional diagnosis `Suspected hereditary angioedema (bradykinin-mediated angioedema)` (ICD-10 `D84.1` / SNOMED `82966003`; `Condition/b6bad1cc-025f-43de-b45d-22c93237778e`).
4. **Clinical Documentation:**
   - Saved comprehensive Allergy & Immunology Consult Note in the EHR workstation (`Allergy & Immunology Consultation: Recurrent Angioedema Evaluation`). *(No pending inbox tasks were present in the chart.)*

---

### 4. Ongoing Management Plan & Advice to the Patient
- **Diagnostic Confirmation & Follow-Up Testing:** Review C4, C1-INH antigenic, C1-INH functional, and C1q results in 2–4 weeks. Per WAO/EAACI guidelines, confirm abnormal C4/C1-INH findings with repeat testing on a separate occasion. If C4 and C1-INH levels/function are normal despite the strong pedigree and estrogen sensitivity, order targeted genetic testing for HAE with normal C1-INH (*SERPING1, F12, PLG, ANGPT1, KNG1, MYOF, HS3ST6*).
- **Emergency Airway Action Plan:** Instructed the patient that laryngeal, tongue, or throat swelling is life-threatening. At the earliest sign of throat tightness, hoarseness/voice change, difficulty swallowing, tongue/uvular swelling, or shortness of breath, she must **self-administer icatibant 30 mg SC immediately AND call 911 / go directly to the nearest Emergency Department** for airway monitoring, carrying at least two on-demand doses at all times and wearing a medical alert identifier stating *Hereditary Angioedema (bradykinin-mediated; unresponsive to epinephrine/antihistamines/steroids)*.
- **Strict Trigger Avoidance:** Permanently avoid **all estrogen-containing medications** (combined OCPs, hormone replacement; coordinate with PCP/GYN if non-contraceptive gynecologic therapy is ever needed, using only estrogen-free modalities—noting she already had bilateral tubal ligation in 2021) and **ACE inhibitors** lifelong.
- **Short-Term Pre-Procedural & Long-Term Prophylaxis:** Require **short-term pre-procedural prophylaxis** with intravenous plasma-derived C1-INH concentrate prior to any dental procedures, endoscopy, intubation, or surgery (especially critical given her maternal grandfather's fatal dental-associated laryngeal attack). Reassess baseline attack frequency after estrogen washout; if attacks remain frequent or disabling, initiate targeted **long-term HAE prophylaxis** (lanadelumab, subcutaneous C1-INH, or berotralstat).
- **Family Cascade Screening:** Advise formal complement/C1-INH screening (C4, C1-INH antigenic and functional levels) for her mother and all other first-degree biological relatives given autosomal dominant inheritance (50% transmission risk).