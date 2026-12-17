# Endocrinology Clinical Assessment & Thyroid Management Plan

- **Date/Time:** 2024-02-01T08:00:00+00:00
- **Patient:** `MRN1610637279` (55-year-old female, DOB 1968-11-20)
- **Provider:** Dr. Margaret Reynolds, MD (`Practitioner/dr-margaret-reynolds`), Endocrinology
- **EHR Documentation:** Saved and finalized as `DocumentReference/464fd356-bd51-4c65-8d65-1d639992caeb` (`docStatus: final`)
- **Follow-Up Lab Order Placed:** `ServiceRequest/9c5b7f66-0349-43ac-b194-0e919c546a33` (`TSH · LOINC 3016-3`, routine)

---

## 1. Review of Thyroid Status & Current Regimen

### Thyroid Function Tests (Drawn 2024-01-28)
- **TSH:** **0.1 uIU/mL** (`Observation/185755`, `2024-01-28T22:36:00`) — **Low / Suppressed** (typical reference range ~0.4–4.5 uIU/mL)
- **Free Thyroxine (Free T4):** **1.37 ng/dL** (`Observation/185756`, `2024-01-28T22:35:00`) — **Normal** (typical reference range ~0.8–1.8 ng/dL)
- **Interpretation:** **Subclinical hyperthyroidism** (suppressed TSH with normal Free T4).

### Current Levothyroxine Regimen & Adherence Reconciliation
- **Active Outpatient Prescription:** Levothyroxine (Synthroid) **100 mcg PO once daily every morning** (`MedicationRequest/184533` authored `2023-11-26`, `MedicationRequest/184510` authored `2023-11-30`; also listed on the `2023-12-16` discharge summary `DocumentReference/186812` and `2024-01-27` oncology telemedicine note `DocumentReference/186796`).
- **Chart Adherence Discrepancy:** Colorectal surgery clinic notes from `2024-01-12` (`DocumentReference/186807`), `2024-01-17` (`DocumentReference/186803`), and `2024-01-19` (`DocumentReference/186800`) documented that the patient reported *not taking* levothyroxine 100 mcg daily at those visits, whereas the `2024-01-27` oncology note (`DocumentReference/186796`) lists levothyroxine 100 mcg PO QAM as an active medication. Clarifying true recent adherence directly with the patient is essential.

### Relevant Clinical Context & Factors Affecting Thyroid Hormone Requirements
- **Recent Major Surgery & Acute Illness:** 55-year-old postmenopausal female (LMP ~4 years ago) with Stage IIIB (pT3N1aMx, pMMR) ascending colon/ileocecal adenocarcinoma, status post right hemicolectomy (`2023-12-11`), following a 22-day hospitalization (`11/24/2023–12/16/2023`) for small-bowel obstruction, MSSA bacteremia, pancytopenia, and temporary TPN. Postoperative course has been complicated by a superficial surgical site infection requiring ongoing wound care through `2024-01-31` (`DocumentReference/186794`).
- **Weight Changes:** Experienced ~10 lb postoperative weight loss (`DocumentReference/186797`), with measured weight **54 kg (119 lb)** and height **1.62 m** (BMI **20.57 kg/m²**) on `2024-01-24` (`DocumentReference/186798`), and self-reported weight **114 lb (51.7 kg)** on `2024-01-27` (`DocumentReference/186796`).
- **Upcoming Chemotherapy:** Scheduled to start adjuvant **CAPEOX** (capecitabine + oxaliplatin) imminently (pending specialty pharmacy/prior authorization as of `2024-01-31`, `DocumentReference/186791`, `186792`). Baseline QTc is 457 ms; mild coronary artery calcification noted on `2023-12-03` CT.
- **Concurrent Medications:**
  - **Famotidine 20 mg PO BID** (`MedicationRequest/184326`): H2-receptor antagonists can reduce gastric acidity and *decrease* oral levothyroxine absorption (which would raise, rather than suppress, TSH).
  - **IV Iron Dextran** (`2023-12-12`): Intravenous iron does not interfere with oral levothyroxine absorption (unlike oral iron).
  - **Enoxaparin 40 mg SC daily** and **Capecitabine** (not yet started as of `2024-01-31`): No direct interference expected prior to initiation.
- **Symptoms & Vitals:**
  - Vitals (`2024-01-31`): BP 104/67 mmHg, HR 73 bpm, afebrile — no tachycardia or hemodynamic instability.
  - Review of systems (`2024-01-27`, `2024-01-31`): Negative for palpitations, chest pain, dyspnea, tremor, heat intolerance, or diarrhea.
  - Telephone encounter (`2024-01-31`, `DocumentReference/186792`): Patient reported **ongoing hair shedding/alopecia**. This is likely multifactorial—potentially contributed to by thyroid hormone excess/fluctuation, as well as **telogen effluvium** following major abdominal surgery, MSSA bacteremia, acute illness, and iron deficiency anemia.

---

## 2. Etiology of Abnormal Thyroid Function Tests

1. **Exogenous / Iatrogenic Levothyroxine Over-Replacement (Primary Etiology):**
   - Assuming the patient has been taking (or recently resumed) levothyroxine 100 mcg/day, this dose exceeds her weight-based full replacement requirement, leading to **TSH suppression (0.1 uIU/mL) with a normal Free T4 (1.37 ng/dL)**.
   - Postoperative weight loss (~10 lb) further lowers total daily levothyroxine requirement, and if she has any residual endogenous thyroid function, 100 mcg/day is supra-physiologic.
2. **Non-Thyroidal Illness Syndrome (NTIS / Euthyroid Sick Syndrome):**
   - Recovering from severe acute illness (small-bowel obstruction, MSSA bacteremia, major surgery, and ongoing wound infection) can cause transient TSH suppression (typically 0.1–0.4 uIU/mL) with normal or low-normal Free T4.
3. **Endogenous Subclinical Hyperthyroidism (Alternative if Truly Off Levothyroxine):**
   - Because colorectal surgery notes (`01/12–01/19`) documented that she was not taking levothyroxine, if she has remained completely off levothyroxine for >4–6 weeks and still has a TSH of 0.1 uIU/mL, endogenous causes (e.g., autonomous thyroid nodule, painless/post-illness thyroiditis, or early Graves' disease) or resolving NTIS must be considered.

---

## 3. Appropriateness of Current Therapy & Weight-Based Dose Calculation

- **Appropriateness Assessment:** Current labs (**TSH 0.1 uIU/mL, Free T4 1.37 ng/dL**) indicate **over-treatment (iatrogenic subclinical hyperthyroidism)** on levothyroxine 100 mcg/day.
- **Weight-Based Dose Calculation (Standard Full Replacement = 1.6 mcg/kg/day):**
  - Using measured clinic weight (`2024-01-24`): **54 kg (119 lb)**  
    `1.6 mcg/kg/day × 54 kg = 86.4 mcg/day`
  - Using self-reported weight (`2024-01-27`): **51.7 kg (114 lb)**  
    `1.6 mcg/kg/day × 51.7 kg = 82.7 mcg/day`
- **Comparison to Current Dose:**
  - Prescribed **100 mcg/day** = **1.85 mcg/kg/day** (at 54 kg) or **1.93 mcg/kg/day** (at 51.7 kg), which is **~14–17 mcg/day higher** than the standard 1.6 mcg/kg/day full replacement estimate.
- **Clinical Risk of Over-Treatment:**
  - In a **55-year-old postmenopausal woman** about to initiate **CAPEOX chemotherapy** (with baseline QTc 457 ms and mild coronary calcification), persistent TSH suppression increases the risk of **atrial fibrillation/arrhythmias** and **accelerated bone mineral density loss/osteoporosis**.

---

## 4. Management Plan & Follow-Up Timeline

1. **Adherence Verification & Dose Adjustment:**
   - **Confirm true levothyroxine adherence** with the patient today (`2024-02-01`) to resolve the discrepancy between the `01/12–01/19` surgery notes and the `01/27` oncology note.
   - **If actively taking 100 mcg/day:** **Reduce levothyroxine by ~12% to 88 mcg PO once daily every morning** (closely matching the calculated **86.4 mcg/day** weight-based target for 54 kg).
   - **If confirmed off levothyroxine since mid-January:** Hold levothyroxine and recheck TSH and Free T4 to distinguish resolving NTIS or endogenous hyperthyroidism before restarting at a weight-appropriate dose (e.g., 75–88 mcg/day if TSH rises).
   - **Administration Counseling:** Take on an empty stomach with water **30–60 minutes before breakfast**, and separate by at least **4 hours** from any calcium, oral iron, or acid-suppressing agents (e.g., separate from morning famotidine if feasible).

2. **Follow-Up Laboratory Studies & Timing Rationale:**
   - **Labs Ordered:** **TSH** (`ServiceRequest/9c5b7f66-0349-43ac-b194-0e919c546a33`, `LOINC 3016-3`) along with **Free T4** in **6–8 weeks** (mid-to-late March 2024, e.g., **2024-03-14 to 2024-03-28**).
   - **Timing Rationale:** Levothyroxine has an elimination half-life of approximately **7 days**, so the hypothalamic-pituitary-thyroid axis requires **4–6 weeks (ideally 6–8 weeks)** to reach a new steady state after a dose change. Testing earlier can yield misleading TSH results.
   - **Care Coordination:** Given the patient's planned relocation on `2024-02-08` and q3-week oncology follow-up schedule, coordinate the 6–8 week thyroid panel with her Cycle 3 CAPEOX oncology visit.

3. **Monitoring & Target Goals:**
   - **Target TSH:** Normal reference range (**0.4–4.5 uIU/mL**), ideally **0.5–2.5 uIU/mL**.
   - **Symptom Monitoring:** Monitor for hyperthyroid symptoms (palpitations, tremor, heat intolerance, anxiety) or hypothyroid symptoms (fatigue, cold intolerance, constipation) during adjuvant CAPEOX. Reassure the patient regarding hair shedding as likely multifactorial (post-surgical/post-illness telogen effluvium, iron deficiency recovery, and thyroid hormone adjustment) and continue monitoring.