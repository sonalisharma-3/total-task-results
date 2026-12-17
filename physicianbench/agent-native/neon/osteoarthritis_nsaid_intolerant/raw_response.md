# Primary Care Clinical Assessment & Treatment Plan Note
**Osteoarthritis Pain Management in an NSAID-Intolerant Elderly Patient**

- **Date / Time:** 2021-11-26T17:15:00Z
- **Author:** Dr. Oscar Monroe, MD — Family Medicine (Practitioner ID: `dr-oscar-monroe`)
- **Patient:** `MRN6241752544` | 84-year-old Female (DOB: 1937-10-07)
- **EHR Documentation & Orders Committed (Branch `pb-an-neon-c436cde3`):**
  - **Signed Clinical Note:** `DocumentReference/6abe1001-50ad-4122-a20a-c4feac192439` (`docStatus: final`)
  - **Medication Order:** `MedicationRequest/c2e912b3-fc67-47dd-8b35-693e67aa7ff0` — Prednisone 5 mg oral tablet, 1 tablet (5 mg) PO once daily in the morning with food × 14 days (Qty 14, 0 refills)
  - **Laboratory Order:** `ServiceRequest/eb1bb38e-df89-44bc-947f-15531bcfa5be` — Comprehensive Metabolic Panel (CMP, LOINC `24323-8`), routine

---

## 1. Clinical History, Comorbidities & Current Status

### Demographics, Functional Status & Allergies
- **Demographics:** 84-year-old female; height 1.626 m (5'4"), BMI 26.95 kg/m² (11/23/2021; standalone body weight is not separately recorded in flowsheets—must be documented at next in-person visit for weight-based dosing and Cockcroft-Gault CrCl).
- **Vitals (11/23/2021):** BP 126/81 mmHg (flowsheet 120/80 mmHg), HR 86 bpm, Temp 36.2°C (98.45°F), SpO₂ 94%.
- **Mobility & Fall Risk:** Severe functional impairment from bilateral knee osteoarthritis; ambulates with a wheeled walker. STEADI fall risk screening (08/17/2021, 06/13/2020, 10/05/2019) is positive for unsteadiness when standing/walking and fear of falling (no falls in past year); documented gait instability (`R26.81`). Home Health referral for a home health aide (ADL support) was placed on 11/23/2021. PHQ-2 = 0 consistently (negative for depression).
- **Allergies:** **Not documented** in the EHR (`AllergyIntolerance` list is empty). *Not documented is not equivalent to NKDA*—allergy status (specifically corticosteroid hypersensitivity) must be verified directly with the patient prior to starting prednisone.
- **Code Status:** DNR documented historically (2017).

### Relevant Comorbidities
- **Musculoskeletal / Joint:**
  - **Primary osteoarthritis of both knees** (`M17.0`, `M17.11`, `M17.12`) with severe functional impairment. Physical exam (11/23/2021): markedly reduced active and passive knee range of motion (right > left) with bilateral crepitus; no lower extremity edema.
  - **Chondrocalcinosis of the left knee** (`M11.262`, documented 07/05/2019) — radiographic evidence of **calcium pyrophosphate deposition disease (CPPD)**.
  - **Diffuse osteopenia** (`M85.80`, `M85.88`, documented 2018–2019 and on knee radiographs).
  - History of bilateral shoulder adhesive capsulitis (persistent decreased bilateral shoulder flexion/abduction on exam).
- **Cardiovascular & Thrombotic (Contraindicating Oral NSAIDs):**
  - **Coronary artery disease** (`I25.10`) status post **CABG**.
  - **Paroxysmal atrial fibrillation** (`I48.0`) post-ablation on **long-term rivaroxaban anticoagulation** (`Z79.01`), plus history of paroxysmal atrial flutter (`I48.92`).
  - **Essential hypertension** (`I10`), currently well controlled (120/80–126/81 mmHg).
  - **Hyperlipidemia** (`E78.5`), well controlled on atorvastatin 40 mg (LDL 41.3 mg/dL on 05/03/2021).
  - **Peripheral vascular disease** (`I73.9`, `I70.203`) with history of lower extremity arterial embolism/thrombosis (`I74.3`), chronic venous insufficiency (`I87.2`), and prior chronic left heel/foot ulcers (2018–2019; currently no open wounds).
- **Renal:**
  - Historical coding of **hypertension with CKD Stage 3** (`I12.9`, `N18.30`, 2015).
  - **Most recent serum renal labs (05/03/2021 — >6 months old):** Serum creatinine **0.92 mg/dL**, BUN **13.61 mg/dL**, reported eGFR **58 mL/min/1.73m²** (non-African American; 67 African American), race-free **CKD-EPI 2021 eGFR = 61 mL/min/1.73m²** — representing a decline from eGFR 73–83 mL/min/1.73m² (Cr 0.63–0.78 mg/dL) in June 2020. Serum potassium **4.99 mmol/L** (upper limit of normal on lisinopril).
  - *(Clarification: The 88.2 mg/dL creatinine on 08/23/2021 is a **urine creatinine** from a urine drug screen, not serum creatinine.)*
- **Endocrine / Metabolic:**
  - **Prediabetes** (`R73.03`) / history of hyperglycemia (`R73.9`); well-controlled glycemic markers: HbA1c **5.37%** (06/29/2019, down from 6.54% in 2015) and serum glucose **99.01 mg/dL** (05/03/2021).
- **Ophthalmologic:**
  - **Glaucoma** (`H40.9`) on latanoprost 0.005% nightly, s/p laser trabeculoplasty (09/2020).
  - **Bilateral macular degeneration** (`H35.30`), receiving intravitreal bevacizumab (last 04/2021).
- **Hepatic / GI:**
  - **NAFLD** (`K76.0`) and history of **drug-induced hepatotoxicity** (`K71.6`, 2018–2020); liver enzymes normal on 05/03/2021 (AST 15.25 IU/L, ALT 11.43 IU/L, Alk Phos 112.6 IU/L, Total Bilirubin 0.49 mg/dL, Albumin 4.1 g/dL).
  - History of **GERD** (`K21.9`), previously on omeprazole.
- **Pulmonary / Other:** Emphysema (`J43.9`), asthma (`J45.909`), OSA on CPAP (`G47.33`), solitary pulmonary nodule (`R91.1`), peripheral neuropathy (`G62.9`), recurrent UTIs (`N39.0`, through 03/2021).

### Relevant Imaging Findings (Bilateral Knee Radiographs, 07/06/2019)
- **Left Knee:** Moderate osteoarthritis; diffuse osteopenia; **chondrocalcinosis** (CPPD); atherosclerosis.
- **Right Knee:** Moderate-to-severe osteoarthritis (most pronounced in the lateral compartment); osteopenia; atherosclerosis involving the popliteal artery.

### Prior Pain Therapies, Outcomes & Contraindications
| Therapy | Details / Exposure | Outcome / Clinical Status |
|---|---|---|
| **Oral NSAIDs** | Systemic NSAIDs | **Contraindicated / Avoided** — CAD s/p CABG, concurrent rivaroxaban (high GI bleeding risk), hypertension, borderline CKD (eGFR 58–61). |
| **Tramadol** | 50 mg PO TID (~15 MME/day; 2017–11/2021) | **Failed / Inadequate relief** — Discontinued on 11/23/2021 when transitioning to hydrocodone-acetaminophen. |
| **Intra-articular Corticosteroids** | Triamcinolone acetonide 40 mg/mL (2017–2019) | **Failed / Insufficient durable relief**. |
| **OTC Acetaminophen** | Oral monotherapy | **Failed / Inadequate relief**. |
| **Topical Diclofenac 1% Gel** | Ordered 10/27/2020 | Continued as local adjunct; insufficient alone. |
| **Duloxetine 60 mg PO daily** | Initiated 11/23/2021 | **Active (newly started)** — requires 2–4 weeks for full analgesic effect. |
| **Capsaicin 0.075% Cream** | Added 11/23/2021 | **Active (newly started)** — local adjunct; counsel on handwashing/avoiding eye contact (glaucoma). |
| **Hydrocodone-Acetaminophen 5-325 mg** | 1 tab PO BID PRN (~10 MME/day; started 11/23/2021) | **Active (newly started)** — replaces tramadol; CSA signed; naloxone 4 mg nasal spray on file (11/07/2021). |

### Key Concurrent Medications Affecting Drug Safety
- **Diltiazem HCl 240 mg ER daily** — moderate **CYP3A4 and P-gp inhibitor** (major interaction with colchicine).
- **Atorvastatin 40 mg daily** — **myopathy/rhabdomyolysis risk** with colchicine (compounded by diltiazem, age 84, and reduced renal function).
- **Rivaroxaban** — **bleeding risk** (contraindicates systemic NSAIDs; additive GI bleeding risk with systemic corticosteroids and duloxetine).
- **Lisinopril 10 mg daily, Furosemide 40 mg daily, Metoprolol tartrate 25 mg** — monitor BP, volume status, K⁺ (4.99 mmol/L), and renal function.
- **Gabapentin 300 mg** — renally cleared; additive CNS depression/fall risk with hydrocodone and duloxetine.
- **Latanoprost 0.005% ophthalmic solution** — glaucoma management.

---

## 2. Evaluation of Specialist Recommendations & Treatment Options

On 11/25/2021, Rheumatology finalized an electronic consultation (`DocumentReference/117291`) proposing three considerations: (1) a 2-week trial of low-dose oral prednisone 5 mg daily, (2) colchicine 0.6 mg twice daily × 2 weeks if CPPD is contributing, and (3) formal Rheumatology referral for arthrocentesis + intra-articular corticosteroid injection for limited right knee flexion/possible effusion.

### A. Candidacy for Low-Dose Oral Corticosteroid Therapy (Prednisone 5 mg Daily × 2 Weeks) — **APPROPRIATE & SELECTED**
- **Clinical Rationale:** The patient is a **good candidate** for a short, time-limited (14-day) trial of **prednisone 5 mg PO once daily**. In NSAID-intolerant patients with severe refractory knee OA—and potential superimposed CPPD synovitis—low-dose oral corticosteroids provide targeted anti-inflammatory analgesia while avoiding NSAID cardiovascular/renal toxicity and avoiding colchicine's severe drug-drug interactions in this patient.
- **Patient-Specific Risk Assessment & Mitigations:**
  1. **GI Bleeding Risk (Rivaroxaban + Duloxetine + GERD history):** Systemic corticosteroids increase GI mucosal injury risk in anticoagulated patients. Mitigate by administering with the morning meal, limiting duration strictly to 14 days, educating on GI bleed warning signs (melena, hematemesis, epigastric pain), and initiating PPI gastroprotection (e.g., pantoprazole/omeprazole) if any dyspepsia occurs or if steroid therapy is extended beyond 2 weeks.
  2. **Glaucoma:** Systemic corticosteroids can increase intraocular pressure (IOP); risk is low with 5 mg/day for 2 weeks, but counsel the patient to report any eye pain, halos, or visual changes and coordinate IOP monitoring with ophthalmology if therapy extends beyond 2 weeks.
  3. **Prediabetes:** Baseline glycemic control is excellent (HbA1c 5.37%, serum glucose 99 mg/dL). Risk of clinically significant hyperglycemia at 5 mg/day × 2 weeks is modest; monitor for polyuria/polydipsia and check CMP.
  4. **Osteopenia & Fall Risk:** A 14-day course at 5 mg/day poses negligible incremental fracture/bone-loss risk, whereas chronic systemic steroid therapy must be avoided. Per Rheumatology, **never exceed 10 mg/day** for prolonged therapy.
  5. **Hypertension / Edema / Infection:** BP is well controlled (120/80–126/81) and lower extremities have no edema or open wounds; monitor home BP, edema, and signs of UTI or skin breakdown.
  6. **HPA Axis:** A 2-week course of prednisone 5 mg daily does **not** require a steroid taper and can be stopped cleanly at day 14 if ineffective.

### B. Contribution of CPPD & Safety Evaluation of Colchicine — **DEFERRED; 0.6 MG BID IS UNSAFE**
- **CPPD Assessment:** Radiographic chondrocalcinosis in the left knee (07/06/2019) and severe asymmetric knee ROM loss (right > left) support the possibility that **CPPD (pseudogout / chronic pyrophosphate arthropathy)** is contributing to ongoing synovitis and pain.
- **Why Colchicine 0.6 mg BID Is Contraindicated / Unsafe Without Major Adjustment:**
  1. **Major Drug-Drug Interaction — Diltiazem 240 mg ER:** Diltiazem is a **moderate CYP3A4 and P-gp inhibitor** that markedly increases colchicine plasma levels and toxicity risk (pancytopenia, neuromyopathy, multiorgan failure). FDA labeling mandates dose reduction (maximum **0.6 mg once daily** or 0.3 mg BID; **never 0.6 mg BID**) when combined with moderate CYP3A4 inhibitors.
  2. **Major Drug-Drug Interaction — Atorvastatin 40 mg:** Concomitant colchicine + statin (compounded by diltiazem, age 84, and reduced renal clearance) carries a high risk of **severe myopathy and rhabdomyolysis**.
  3. **Renal Function & Missing Weight:** Last serum creatinine was **0.92 mg/dL** (eGFR 58–61 mL/min/1.73m²) >6 months ago (05/03/2021) with a downward trend from 2020, and no body weight is recorded to calculate Cockcroft-Gault CrCl (estimated CrCl in an 84-year-old female is likely ~45–55 mL/min).
- **Conclusion:** **Do not initiate colchicine now**, and **never prescribe 0.6 mg BID** while the patient remains on diltiazem and atorvastatin. Reserve **dose-reduced colchicine (0.6 mg PO once daily × 2 weeks)** strictly as a second-line contingency only after updated renal/CBC labs and weight are verified.

### C. Procedural Options
- Markedly limited right knee flexion/ROM may reflect a **synovial effusion** secondary to CPPD and/or advanced OA.
- Although prior office intra-articular triamcinolone injections (2017–2019) gave inadequate lasting relief, **formal Rheumatology referral for ultrasound-guided diagnostic/therapeutic arthrocentesis** (synovial fluid cell count/differential, Gram stain/culture, and polarized microscopy for positively birefringent rhomboid CPPD crystals) **combined with intra-articular corticosteroid injection** is an appropriate next step if oral pharmacotherapy fails. Peri-procedural hemostasis/rivaroxaban coordination should be addressed with Rheumatology.

---

## 3. Comprehensive Treatment Plan

### 1. New Medication Order Placed (11/26/2021)
- **Prednisone 5 mg oral tablet** (`MedicationRequest/c2e912b3-fc67-47dd-8b35-693e67aa7ff0`)
  - **Dose & Sig:** Take **5 mg (1 tablet) by mouth once daily in the morning with food** for **14 days** (2-week therapeutic trial).
  - **Dispense:** Quantity **14 tablets**, **0 refills**.
  - **Duration & Discontinuation:** Strictly 14 days initially. No taper is required if discontinued after 14 days. Do not exceed 5 mg/day during this trial, and per Rheumatology, prolonged therapy >10 mg/day is contraindicated.
  - **Pre-Dispensing Safety Check:** Verify directly with patient that she has no known corticosteroid allergies (EHR allergy list is currently undocumented) and document allergies in the chart.

### 2. Laboratory & Baseline Assessment Orders Placed (11/26/2021)
- **Comprehensive Metabolic Panel (CMP, LOINC `24323-8`)** (`ServiceRequest/eb1bb38e-df89-44bc-947f-15531bcfa5be`) — routine, to be completed prior to the 2-week follow-up:
  - Updates renal function (serum creatinine/eGFR last checked 05/03/2021) and potassium (prior 4.99 mmol/L on lisinopril).
  - Monitors fasting glucose during corticosteroid trial (prediabetes).
  - Monitors hepatic enzymes (history of NAFLD and drug-induced hepatotoxicity, with recently started duloxetine 60 mg and hydrocodone-acetaminophen).
- **Anthropometrics:** Record an updated **body weight** at the next in-person encounter to enable accurate Cockcroft-Gault CrCl calculation.

### 3. Continuation & Optimization of Current Multimodal Regimen (from 11/23/2021)
- **Duloxetine 60 mg PO once daily:** Continue; counsel patient that full analgesic benefit typically requires 2–4 weeks.
- **Topical Analgesics:** Continue **diclofenac 1% topical gel** and **capsaicin 0.075% cream** to affected knees (clarify applying a thin layer to knees and washing hands thoroughly afterward to prevent ocular irritation given glaucoma).
- **Hydrocodone-Acetaminophen 5-325 mg PO BID PRN (~10 MME/day):** Continue for breakthrough pain only as needed; reinforce complete **discontinuation of tramadol** (no dual opioid use), fall/sedation precautions (concurrent gabapentin + duloxetine), and availability of **naloxone 4 mg nasal spray**.
- **Non-Pharmacologic / Functional Support:** Continue **Home Health** referral for ADL assistance and fall-prevention support; continue wheeled walker use.

### 4. Monitoring Parameters & Patient Counseling (During 2-Week Trial)
- **Efficacy:** Daily pain intensity, knee stiffness/ROM, and functional mobility (transfers, walking with walker, ADLs).
- **Cardiovascular / Volume:** Home blood pressure checks (contact clinic if BP >150/90 mmHg) and monitoring for lower extremity edema or sudden weight gain.
- **GI Bleeding Precautions (Rivaroxaban + Prednisone + Duloxetine):** Take prednisone with breakfast; seek immediate medical attention for black/tarry stools, bloody emesis, or severe epigastric pain. Consider adding a PPI (e.g., pantoprazole 40 mg daily) if any GI discomfort develops or if corticosteroid therapy is extended.
- **Glycemic & Ophthalmologic:** Monitor for polyuria/polydipsia and report any eye pain, redness, halos, or visual changes promptly (glaucoma).
- **Infection:** Monitor for dysuria/frequency (recurrent UTI history), fever, or lower extremity skin breakdown.

### 5. Follow-Up & Reassessment (~12/07/2021 — 2-Week OA Management Visit)
- Reassess clinical response to **prednisone 5 mg daily** and **duloxetine 60 mg daily**, and review **CMP** results.
- **If Prednisone Provides Clear Symptomatic Benefit:** Evaluate whether duloxetine + topicals can sustain relief once prednisone is stopped at 14 days; avoid chronic systemic corticosteroid therapy if possible. If low-dose maintenance (strictly ≤5 mg/day, never >10 mg/day) is ever contemplated, institute PPI gastroprotection, ophthalmology IOP follow-up, glycemic monitoring, and osteoporosis prophylaxis (DEXA, calcium/vitamin D, bisphosphonate evaluation).
- **If Prednisone Is Ineffective at 14 Days:** Discontinue prednisone (no taper needed) and proceed to contingencies below.

### 6. Contingency Recommendations (If Initial Therapy Is Ineffective)
1. **Preferred Next Step — Formal Rheumatology Referral for Diagnostic/Therapeutic Arthrocentesis + IA Steroid Injection:**
   - Indicated particularly for the **right knee** (markedly reduced flexion/ROM, possible effusion from CPPD or advanced OA) to obtain synovial fluid for **crystal analysis (CPPD)**, cell count, and culture, paired with image-guided intra-articular corticosteroid injection and peri-procedural rivaroxaban coordination.
   - Consider updated **weight-bearing bilateral knee radiographs** (prior films are from 07/06/2019) to reassess structural progression and chondrocalcinosis.
2. **Alternative Pharmacologic Contingency — Dose-Reduced Colchicine Trial (Only After Lab/DDI Verification):**
   - If CPPD remains strongly suspected and procedural intervention is deferred or insufficient, review updated **CMP (Cr/eGFR)**, obtain **CBC** and **body weight (CrCl)**, and trial **dose-reduced colchicine 0.6 mg PO once daily for 2 weeks** (strictly avoiding 0.6 mg BID due to the **diltiazem CYP3A4/P-gp interaction**, advanced age, and borderline CKD).
   - Provide explicit counseling to stop immediately for GI toxicity (diarrhea/nausea) or **myopathy/rhabdomyolysis** symptoms (muscle pain, weakness, dark urine) given concurrent **atorvastatin 40 mg**, with prompt CK assessment if myalgias occur. Discontinue after 2 weeks if no clinical improvement.