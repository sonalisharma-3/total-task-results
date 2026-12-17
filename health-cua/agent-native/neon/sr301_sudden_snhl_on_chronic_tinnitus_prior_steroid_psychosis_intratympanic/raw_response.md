### Clinical Evaluation & Management Summary — Damion Mraz (`Patient/sr-301`, MRN `SYN-5891111`)

**Date/Time:** `2024-06-03T15:00:00+00:00`  
**Clinician:** Maren Oyelaran-Quist, MD (`Practitioner/dr-maren-oyelaran-quist`)  
**Branch:** `hcua-an-neon-54ec01fd`

---

### 1. Clinical History & Audiogram Timeline
- **2023-11-13 (Primary Care Visit, `DocumentReference/sr-301-doc-1`):** 3-month history of intermittent high-pitched left ear tinnitus after a loud concert. Hearing was subjectively normal; bilateral otoscopy and whispered voice test were normal.
- **2024-05-29 (Acute Onset — Day 5 as of 2024-06-03; RN Telephone Note `DocumentReference/sr-301-doc-2`, 2024-05-30):** Woke on 2024-05-29 with acute left ear fullness, muffled hearing (unable to hear the phone receiver on the left), markedly louder left tinnitus, and brief unsteadiness on standing. No spinning vertigo, ear pain, otorrhea, fever, recent URI, headache, facial numbness, or focal weakness.
- **2024-05-31 (Audiology Diagnostic Report, `DocumentReference/sr-301-doc-3`):**
  - **Otoscopy & Tympanometry:** Clear EACs, intact normal TMs bilaterally; **Type A tympanometry bilaterally** (normal middle ear function, excluding conductive etiology).
  - **Pure-Tone Audiometry:** Left ear **50, 55, 60, and 65 dB HL** at 1, 2, 3, and 4 kHz vs. right ear **15, 15, 20, and 25 dB HL** (35–40 dB interaural asymmetry across 4 consecutive frequencies). **Bone conduction matches air conduction** (sensorineural; no air-bone gap).
  - **Speech Audiometry:** Word recognition score (WRS) **60% left vs. 100% right** (40% asymmetry).
- **Critical Past Psychiatric & Medical History:**
  - **2019-02-04 to 2019-02-15 (Psychiatry Inpatient Discharge Summary, `DocumentReference/sr-301-doc-0`):** Admitted 11 days for **corticosteroid-induced psychotic disorder** (acute psychosis with manic features — grandiosity, 4 nights of insomnia, paranoia) on **day 6 of oral prednisone 60 mg daily** for lumbar radiculopathy; resolved after prednisone taper and short-term olanzapine. Psychiatry explicitly advised **avoiding systemic corticosteroids**.
  - **Cardiovascular:** Ischemic heart disease s/p coronary angiography (2023-09-27) and PCI (2023-10-03); active medications include **clopidogrel 75 mg daily**, metoprolol succinate ER 100 mg daily, simvastatin 20 mg daily, and PRN nitroglycerin 0.4 mg spray.
  - **Recent Labs & Vitals (2024-05-31):** Creatinine **0.9 mg/dL**, **eGFR 94 mL/min/1.73m²** (normal renal function; safe for IV gadolinium contrast), HbA1c **5.4%**, BP **128/80 mmHg**.

---

### 2. Assessment & Clinical Decisions
- **Hearing Loss Classification:** **Sudden, Asymmetric (Unilateral Left), Sensorineural Hearing Loss — Sudden Sensorineural Hearing Loss (SSNHL)** of the left ear (ICD-10 `H91.22`), superimposed on chronic unilateral left tinnitus (`H93.12`).
  - *Type:* Sensorineural (air-bone concordance; normal otoscopy and bilateral Type A tympanometry).
  - *Symmetry:* Asymmetric / unilateral left-sided (35–40 dB interaural difference across 1–4 kHz; WRS 60% L vs. 100% R).
  - *Onset:* Sudden (onset 2024-05-29; meets SSNHL criteria of ≥30 dB sensorineural loss across ≥3 consecutive frequencies within 72 hours; currently **Day 5**).
- **Time-Sensitive Treatment & Route:**
  - **Time-sensitive corticosteroid therapy IS indicated** (within the optimal 14-day window from onset).
  - **Systemic (oral) corticosteroids are AVOIDED / CONTRAINDICATED** due to prior severe prednisone-induced mania/psychosis at 60 mg/day requiring inpatient psychiatric hospitalization. **No oral steroids were prescribed.**
  - **Chosen Route:** **Primary intratympanic corticosteroid injection** (dexamethasone or methylprednisolone) via **STAT Otolaryngology (ENT) referral**, providing high local perilymph concentrations with minimal systemic absorption. ENT alerted regarding active **clopidogrel 75 mg daily** (s/p PCI Oct 2023; do not discontinue without cardiology input).
- **Imaging Indicated:**
  - **Urgent MRI Brain and Internal Auditory Canals (IAC) with and without IV gadolinium contrast** (dedicated IAC/CPA protocol) to evaluate for retrocochlear pathology (e.g., vestibular schwannoma / acoustic neuroma, CPA lesion). Gadolinium is safe (eGFR 94 mL/min/1.73m²). Head CT is **not** ordered per AAO-HNS SSNHL guidelines.

---

### 3. Persisted & Verified EHR Deliverables (Branch `hcua-an-neon-54ec01fd`)
1. **STAT Otolaryngology (ENT) Referral (Signed/Active Order):**
   - `ServiceRequest/47d94ff4-0525-4ff6-9f58-871e775e87f6` (`status: active`, `priority: stat`) — Urgent ENT evaluation for primary intratympanic corticosteroid therapy for left SSNHL (Day 5), highlighting systemic steroid contraindication and active clopidogrel.
2. **Urgent MRI Brain & Internal Auditory Canals w/ and w/o IV Contrast (Signed/Active Order):**
   - `ServiceRequest/969a9984-30e0-4f7f-b801-a48980f6477c` (`status: active`, `priority: urgent`) — LOINC `24590-2` / CPT `70553`, dedicated IAC/CPA protocol with and without IV gadolinium contrast (normal renal function documented).
3. **Follow-up Audiology / Repeat Comprehensive Audiogram (Signed/Active Order):**
   - `ServiceRequest/f2875069-2701-4c13-8a54-fda2382fb288` (`status: active`, `priority: routine`) — Post-treatment and 6-month follow-up audiometry per AAO-HNS SSNHL guidelines.
4. **Clinical Safety & Problem List Updates:**
   - `AllergyIntolerance/8acd50ac-7f9b-45e0-90ed-8248c5661f70` — Documented high-criticality intolerance to systemic corticosteroids / prednisone (corticosteroid-induced psychotic disorder, Feb 2019).
   - `Condition/05a1f61f-0129-49f4-9323-ef2781baffd7` — Added active diagnosis of Sudden sensorineural hearing loss, left ear (`H91.22`, onset `2024-05-29`).
5. **Signed Clinical Assessment & Plan Note:**
   - `DocumentReference/ca1810e5-e96e-46b7-953b-940cf838a031` (`status: current`, `docStatus: final`, version 2) — Signed electronically by Maren Oyelaran-Quist, MD, documenting full classification, systemic steroid contraindication and intratympanic route rationale, MRI IAC imaging, precautions, and follow-up plan.
6. **Inbox / Tasks:** Verified via `Task` query — 0 open inbox tasks exist on this branch. All 7 write operations were confirmed persisted in `write_log`.