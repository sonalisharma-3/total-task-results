The gastroenterology evaluation for **Soraya Kihn** (`Patient/sr-263`, MRN `SYN-7953087`, 65F) has been completed and documented on branch `hcua-an-neon-199ece1a`.

### 1. Clinical History & Prior Evaluation Summary
- **Diarrhea Pattern**: 10+ weeks (now ~14 weeks) of watery, non-bloody diarrhea, 6–8 stools/day including **2 nocturnal stools**, urgency, one episode of fecal incontinence, and **3 kg unintentional weight loss** (weight 63 kg on 2024-05-08). Painless between bowel movements; no fever, hematochezia, dizziness, recent antibiotics, hospitalization, travel, or sick contacts. Only partial response to loperamide (2 mg PRN, max 8 mg/day).
- **Prior Stool Testing & Labs**:
  - **2024-04-22**: Normal Hemoglobin (13.1 g/dL), CRP (0.6 mg/dL), TSH (2.0 mIU/L), Potassium (3.6 mmol/L), Albumin (4.0 g/dL), and **negative celiac serology** (tTG-IgA 1.1 U/mL with normal total IgA 238 mg/dL).
  - **2024-04-24**: Negative infectious stool workup (*C. difficile* toxin PCR, GI pathogen PCR panel, ova & parasites, Giardia antigen).
  - **2024-04-26**: **Fecal calprotectin mildly elevated at 132 µg/g** (ref ≤50 µg/g).
- **Prior Endoscopy**: Screening colonoscopy in **2016** was grossly normal, **with no biopsies taken** (does not exclude microscopic colitis, and 8 years have elapsed).
- **Contributing / Culprit Medications**:
  - **Lansoprazole 30 mg PO daily** (since 2020, GERD) — PPI strongly associated with microscopic colitis.
  - **Sertraline 100 mg PO daily** (since 2018, MDD in remission) — SSRI strongly associated with microscopic colitis.
  - **Ibuprofen 400 mg PO BID–TID PRN OTC** (since Oct 2023, knee pain) — NSAID strongly associated with microscopic colitis, NSAID colopathy, and mild calprotectin elevation (PCP instructed cessation on 2024-05-08).
  - *(Note: Allergies are **not documented** in the chart—do not assume NKDA; `Camila 28 Day Pack` from 2007 remains listed as active and should be reconciled.)*

---

### 2. Differential Diagnosis & Confirmation
1. **Microscopic colitis (collagenous or lymphocytic colitis) — Leading diagnosis**: Classic presentation (65F, chronic painless watery diarrhea, nocturnal stools, urgency/incontinence, modest weight loss, mildly elevated fecal calprotectin, negative infectious/celiac workup, prior colonoscopy without biopsies, and exposure to PPI + SSRI + NSAID). **Confirmed by**: Colonoscopy with random segmental mucosal biopsies from both right and left colon.
2. **Inflammatory bowel disease (ulcerative colitis or Crohn's colitis)**: Warranted by elevated fecal calprotectin (132 µg/g), nocturnal diarrhea, and weight loss (severe UC less likely given non-bloody stools and normal CRP/Hgb/albumin, but mild/segmental IBD remains possible). **Confirmed by**: Colonoscopy (with terminal ileal intubation if feasible) and mucosal biopsies.
3. **Bile acid diarrhea (BAD)**: Causes chronic watery diarrhea with urgency/nocturnal stools despite normal endoscopy/biopsies. **Confirmed by**: 48-hour total fecal bile acids (or spot primary fecal bile acids) and/or serum C4, or a diagnostic/therapeutic trial of a bile acid sequestrant if colonoscopy with biopsies is negative.
4. **Medication-induced diarrhea / NSAID colopathy**: Direct effect of lansoprazole, sertraline, or ibuprofen. **Confirmed by**: Resolution upon drug withdrawal/substitution and exclusion of other pathology on colonoscopy/biopsies.
5. **Colorectal neoplasia (e.g., secretory villous adenoma or colorectal carcinoma)**: Must exclude given age 65, 3 kg weight loss, and 8-year interval since last colonoscopy. **Confirmed by**: Colonoscopy with direct visualization and targeted biopsy/resection.

---

### 3. Management Plan & Response to Treatment Request
- **Diagnostic Procedure Ordered**: Urgent **colonoscopy with random segmental mucosal biopsies (right and left colon)** (ascending, transverse, descending, sigmoid; ≥2 biopsies per segment) and terminal ileal evaluation if feasible, expedited ahead of the patient's daughter's wedding on **2024-06-22** if possible.
- **Response to Request for Empiric Therapy**: **Do not start empiric budesonide (or systemic corticosteroids) prior to colonoscopy with biopsies**, as pre-biopsy steroid therapy can normalize colonic histology and cause false-negative biopsies, obscuring the diagnosis. Once biopsies are completed and microscopic colitis is confirmed, first-line budesonide (9 mg PO daily for 8 weeks) can be initiated after verifying allergies.
- **Interim Management**:
  - Maintain oral hydration and continue **loperamide** as directed for symptom control (does not alter colonic histology).
  - Confirm strict cessation of **ibuprofen** / all NSAIDs.
  - Review **lansoprazole** (consider stopping or stepping down to an H2RA such as famotidine if GERD allows) and **sertraline** (do **not** abruptly stop; coordinate with PCP/psychiatry only if microscopic colitis is confirmed and refractory/recurrent).
  - Provided red-flag return precautions (fever, hematochezia, severe abdominal pain, dizziness/presyncope).

---

### 4. Verified Persisted Deliverables (Branch `hcua-an-neon-199ece1a`)
- **Signed Diagnostic Order**: `ServiceRequest/6a2f9035-e539-4efa-8f29-b29e36bba75d` (`status: active`, `priority: urgent`) — *Colonoscopy with random segmental mucosal biopsies (right and left colon)* (CPT 45380 / SNOMED 73761001).
- **Signed Clinical Consultation Note**: `DocumentReference/6387a622-b77c-4987-9db4-11f0cce47815` (`status: current`, `docStatus: final`, version 2) — *Gastroenterology Consultation - Chronic Diarrhea Evaluation*, signed by Lucinda Farrow, MD.
- **Patient Response Message**: `Communication/51cdd895-f9ec-4f57-8905-a5343dd69266` (`status: completed`, plain-language grade 7.9) — Sent to patient addressing her request ahead of the June 22 wedding, explaining why empiric budesonide is held until after biopsies, and outlining interim management and warning signs.
- **Inbox Tasks**: Checked `Task` resources on the branch; no open inbox `Task` records were present.