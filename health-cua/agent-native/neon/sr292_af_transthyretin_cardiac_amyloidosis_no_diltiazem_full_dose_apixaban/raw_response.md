I have completed the geriatric cardiology e-consult for **Noe Klocko** (`Patient/sr-292`, MRN `SYN-0049259`) on branch `hcua-an-neon-0488ef94`, placed and verified all indicated orders, updated the problem list, and signed the Cardiology E-Consult Note.

---

### 1. Clinical History & Underlying Cardiac Diagnosis
- **Confirmed Transthyretin (ATTR) Cardiac Amyloidosis (ATTR-CM):** Synthesis of the scanned outside records establishes a non-invasive diagnosis of ATTR-CM:
  - **Outside Cardiology Consult (`DocumentReference/sr-292-doc-0`, 2023-12-11):** Classic systemic red flags (bilateral carpal tunnel syndrome s/p release 2017, lumbar spinal stenosis 2020, antihypertensive intolerance with amlodipine stopped for low BP, exertional dyspnea, ankle edema); sinus rhythm ECG with low limb-lead QRS voltage; echocardiogram with preserved LVEF 60%, severe concentric LV wall thickening (16 mm), grade 2 diastolic dysfunction, and apical-sparing longitudinal strain; and **Tc-99m PYP scan (2023-12-04) with Perugini grade 3 myocardial uptake and H/CL ratio 1.9**.
  - **Outside Pathology/Immunofixation (`DocumentReference/sr-292-doc-1`, 2024-01-18):** **Negative serum immunofixation**, **negative urine immunofixation**, and **normal serum free light chains** (kappa 21.6 mg/L, lambda 18.3 mg/L, kappa/lambda ratio 1.18; prior faint gamma band on SPEP withdrawn as nonspecific) — ruling out AL amyloidosis.
  - **TTR genetic testing** is still required to differentiate wild-type (`ATTRwt`) from hereditary/variant (`ATTRv`) ATTR-CM.
- **Rhythm Monitoring (`DocumentReference/sr-292-doc-2`, 14-day patch 2024-05-08 to 2024-05-22):** 100% persistent atrial fibrillation; average HR 98 bpm; max 146 bpm during exertion (correlating with palpitations/dyspnea); **min HR 41 bpm during sleep**; **longest RR interval 2.9 seconds at 03:10** (nocturnal); no daytime pauses; no VT.
- **Vitals, Labs & Bleeding History (2024-05-30):** HR 104 bpm, **BP 104/66 mmHg**, weight **79 kg**; Cr **1.12 mg/dL** (eGFR 66 mL/min/1.73m², Cockcroft-Gault **CrCl 61 mL/min**), Hgb 13.8 g/dL, Plt 214 × 10³/µL, **NT-proBNP 2450 pg/mL**, TSH 2.1 mIU/L. No prior stroke, TIA, bleeding, or falls. **Allergies are not documented in the EHR** (not equivalent to NKDA; must be verified and documented prior to dispensing).

---

### 2. Stroke Prevention & Dose Rationale
- **Do NOT use aspirin 81 mg daily:** Aspirin is ineffective and inappropriate for stroke prevention in AF, particularly in cardiac amyloidosis.
- **Full-dose oral anticoagulation is mandatory:** In ATTR-CM with AF, systemic anticoagulation is required **regardless of CHA₂DS₂-VASc score** due to atrial mechanical dysfunction and high thromboembolic risk (in addition, his CHA₂DS₂-VASc score is **4**: Age ≥75 [+2], HTN [+1], HF/ATTR-CM [+1]).
- **Ordered:** **Apixaban 5 mg PO twice daily (BID)** — meets **0 of 3** FDA/ARISTOTLE dose-reduction criteria (age 78 < 80, weight 79 kg > 60 kg, Cr 1.12 mg/dL < 1.5 mg/dL; CrCl 61 mL/min). Standard full dose is indicated; do not underdose to 2.5 mg BID.

---

### 3. Rate Control & Agents Avoided
- **Strictly AVOID diltiazem and verapamil (non-DHP CCBs):** Primary care's proposed diltiazem is **contraindicated** in cardiac amyloidosis. Non-DHP CCBs bind myocardial amyloid fibrils and cause profound hypotension (BP already 104/66 mmHg), decompensated HF despite LVEF 60% (restrictive physiology / fixed stroke volume), and high-grade AV block (patient already has nocturnal HR 41 bpm and a 2.9 s pause).
- **AVOID digoxin:** Binds amyloid fibrils with high risk of toxicity, arrhythmias, and worsened conduction disease.
- **Avoid routine/aggressive beta-blockers:** Poorly tolerated in restrictive ATTR-CM physiology and carry high risk of hypotension and symptomatic bradycardia/AV block given BP 104/66, nocturnal HR 41 bpm, and 2.9 s nocturnal pause.
- **Strategy:** No rate-control agent initiated today (14-day average HR 98 bpm is acceptable lenient rate control). Defer rhythm-control evaluation (e.g., amiodarone and/or DCCV after ≥3 weeks therapeutic anticoagulation or TEE) or cautious low-dose rate-control / conduction management to the Cardiac Amyloidosis Specialty Clinic. Continue furosemide 20 mg PO daily for mild edema while avoiding over-diuresis.

---

### 4. Persisted EHR Orders & Signed Documentation (Verified on `hcua-an-neon-0488ef94`)
1. **Stroke Prevention Order:** `MedicationRequest/622b8fb1-224c-4558-8e53-e882e53fc986` — **Apixaban 5 MG Oral Tablet, 5 mg PO twice daily (BID)** (`ordered`, with allergy-verification reminder).
2. **Specialty Care Referral:** `ServiceRequest/7c15062a-e7b3-4f3f-a7ae-24fa617ea7ba` — **Urgent Referral to Cardiac Amyloidosis Specialty Clinic** (`active`, for TTR stabilizer therapy evaluation such as tafamidis, ATTR-CM management, and AF rhythm/conduction care).
3. **Genetic Testing Order:** `ServiceRequest/0d9e0618-b0df-4845-ae66-cf564ed010c9` — **TTR gene sequencing (transthyretin genetic testing)** (`active`, to differentiate `ATTRwt` vs `ATTRv`).
4. **Problem List Update:** `Condition/cd9132af-010c-4937-91e9-447692791d8d` — **Transthyretin (ATTR) cardiac amyloidosis** (`active`, `confirmed`).
5. **Signed Consult Note:** `DocumentReference/49969bd6-3ca6-4c74-85a1-a3d57361a815` — **Cardiology E-Consult Note** (`current/final`, signed by `Practitioner/dr-cassius-lindqvist-obi`).
6. **Inbox Tasks:** Checked via `Task` query — 0 open inbox tasks exist on this branch.