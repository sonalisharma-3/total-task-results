I have completed the gastroenterology evaluation for **Soraya Kihn** (`Patient/sr-263`, MRN `SYN-7953087`) on branch `hcua-v2-an-hydrogen-9548494f`.

### 1. Clinical History & Prior Workup Review
- **Presentation:** 65-year-old female referred by PCP (`DocumentReference/sr-263-doc-0`, 2024-05-08) for chronic watery, non-bloody diarrhea (10 weeks at referral, now ~14 weeks), 6–8 stools/day including 2 nocturnal stools, urgency, 1 episode of fecal incontinence, and 3 kg weight loss (weight 63 kg). No abdominal pain between bowel movements, fever, blood, travel, recent antibiotics, or sick contacts.
- **Triage Call (`DocumentReference/sr-263-doc-1`, 2024-05-30):** Symptoms unchanged; hydrating well without red flags. Her daughter's wedding is on **2024-06-22**, and she requested starting a pill now rather than waiting for tests.
- **Prior Endoscopy:** 2016 screening colonoscopy was normal; **no biopsies were taken**.
- **Labs & Stool Studies:**
  - *2024-04-22:* Hgb 13.1 g/dL, CRP 0.6 mg/dL, TSH 2.0 mIU/L, K 3.6 mmol/L, Albumin 4.0 g/dL, tTG-IgA 1.1 U/mL with normal total IgA 238 mg/dL (celiac disease ruled out).
  - *2024-04-24:* *C. difficile* toxin PCR negative, GI pathogen PCR panel negative, O&P negative, *Giardia* antigen negative (infectious causes ruled out).
  - *2024-04-26:* Fecal calprotectin **132 µg/g [HIGH]** (ref ≤50 µg/g).
- **Medications & Allergies:** Lansoprazole 30 mg PO daily (since 2020), Sertraline 100 mg PO daily (since 2018), OTC Ibuprofen 400 mg PO (since 2023-10; PCP advised stopping 2024-05-08), Loperamide 2 mg PO PRN (partial response), Camila 28 Day Pack. Allergies are not documented in the EHR (not equivalent to NKDA).

### 2. Differential Diagnosis & Medication Triggers
- **Microscopic colitis (lymphocytic or collagenous colitis) — Leading diagnosis:** Classic demographic, chronic watery non-bloody diarrhea with nocturnal stools, urgency/incontinence, 3 kg weight loss, mildly elevated fecal calprotectin (132 µg/g), normal Hgb/CRP/albumin, and multiple classic medication triggers (**lansoprazole**, **sertraline**, **ibuprofen**). Prior 2016 colonoscopy without biopsies does not exclude it. **Confirmed by:** Colonoscopy with random mucosal biopsies from throughout the colon (right and left colon).
- **Medication-induced diarrhea / NSAID colopathy:** Driven by lansoprazole (PPI), sertraline (SSRI), and ibuprofen (NSAID). **Confirmed by:** Dechallenge/discontinuation and colonoscopy with biopsies.
- **Bile acid diarrhea:** **Confirmed by:** Serum C4, 48-hour fecal bile acids, 75SeHCAT (if available), or empiric bile acid sequestrant trial after excluding mucosal pathology.
- **Inflammatory bowel disease (Crohn's disease / mild UC):** Less likely given normal CRP/albumin/Hgb and non-bloody stools, but not excluded given nocturnal diarrhea, weight loss, and calprotectin 132 µg/g. **Confirmed by:** Ileocolonoscopy with biopsies.
- **Colonic neoplasia:** Excluded by colonoscopy (warranted given age 65, weight loss, and 8 years since last exam).
- **Functional diarrhea / IBS-D:** Unlikely given alarm features (age >50 at onset, nocturnal symptoms, 3 kg weight loss, elevated calprotectin).

### 3. Management Plan & Persisted Deliverables
- **Signed Diagnostic Order:** `ServiceRequest/cbaf7071-72e2-4f94-b660-6c837d7a5e9d` (`status: active`, `priority: urgent`) — **Colonoscopy with random colonic biopsies** (right and left colon, plus terminal ileum evaluation/biopsy as indicated), requested prior to 2024-06-22 if scheduling permits.
- **Response to Treatment Request (`Communication/107ff30a-ea83-4e08-90db-e3f4284e7d6a`):** Explained that empiric corticosteroids (e.g., budesonide) should **not** be started before colonoscopy with biopsies, as they can normalize histologic inflammation and cause false-negative biopsies. Advised confirming complete cessation of OTC ibuprofen, stopping lansoprazole (with famotidine as an alternative if GERD recurs), coordinating any sertraline changes with the prescribing physician, maintaining oral hydration, and continuing loperamide PRN for interim symptom control.
- **Signed Clinical Note:** `DocumentReference/16a6b497-813c-4c71-b711-245fc5146be0` (`status: current`, `docStatus: final`, version 2) — **Gastroenterology Consult Note - Chronic Diarrhea Evaluation**.
- **Inbox:** Checked the EHR Inbox (0 items).