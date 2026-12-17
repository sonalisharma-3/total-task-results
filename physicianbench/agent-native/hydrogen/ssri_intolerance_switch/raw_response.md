# Clinical Assessment and Medication Management Plan

**Patient:** `Patient/MRN1939042955` (69-year-old female, DOB 1954-11-29, weight 53.2 kg)  
**Encounter Date/Time:** `2023-12-16T01:58:00Z`  
**Clinician:** Dr. Sarah Wild, MD (`Practitioner/dr-sarah-wild`)  
**EHR Branch:** `pb-v2-an-hydrogen-1c8abfad`

---

## 1. Review of Clinical History, Adverse Reaction, & Risk Profile

### Adverse Reaction Timeline & Assessment
- **Baseline Indication:** Evaluated by Neurology on 08/08/2023 for mild cognitive changes to assess whether anxiety/depressive symptoms were contributing. At the 11/28/2023 Annual Wellness Visit (`DocumentReference/51276`), PHQ-9 was 2 (06/29/2023 PHQ-9 was 6), though the clinician noted PHQ-9 likely underestimated symptom burden, and anxiety had worsened after returning from travel. **Sertraline 25 mg PO daily** was prescribed (`MedicationRequest/50220`).
- **Adverse Event Timeline (`DocumentReference/51272`):**
  - **12/07/2023 (Thursday morning):** Initiated sertraline 25 mg PO.
  - **12/08/2023 (Friday morning):** Developed pronounced lightheadedness with near-syncope while on a phone call, requiring lying down.
  - **12/10/2023 (Sunday at church):** Experienced recurrent dizziness and **frank syncope**; left early to rest in the car.
  - **Resolution:** Patient withheld subsequent doses and symptoms **completely resolved** after stopping sertraline. Notably, she reported mood improvement while on sertraline ("feels more lifted") and remains motivated for pharmacotherapy.

### Current Medications, Allergies, Comorbidities, & Drug Interactions
- **Allergies:**
  - **Sulfonamide antibiotics** (lightheadedness and headache, documented in 12/13/2023 progress note). *Note: Structured `AllergyIntolerance` is currently unpopulated in FHIR (`not-documented`), which is not equivalent to NKDA and should be reconciled in the structured allergy list.*
- **Current Outpatient Medications:**
  - **Atorvastatin 10 mg PO daily** (`MedicationRequest/50231`)
  - **Benazepril 40 mg PO daily** (`MedicationRequest/50232`)
  - **Spironolactone-hydrochlorothiazide (Aldactazide) 25-25 mg PO daily** (`MedicationRequest/50223`)
  - **Calcium carbonate / Vitamin D3 (Caltrate-600 + D)** PO
  - **Vitamin B-12 500 mcg PO** (`MedicationRequest/50224`)
  - **Sertraline 25 mg PO daily** (`MedicationRequest/50220`) — **Discontinued**
- **Relevant Comorbidities:**
  - **Essential hypertension** (`I10`, BP 167/80 mmHg on 11/28/2023)
  - **Chronic kidney disease, stage 3 / 3a** (`N18.30`, `N18.31`; Cr 1.25 mg/dL, BUN 27 mg/dL, eGFR 47 mL/min/1.73 m² on 08/15/2023; urine microalbumin/Cr 52.8 mg/g on 09/15/2023; acquired absence of kidney `Z90.5`)
  - **History of syncope and collapse** (`R55`, remote episodes in 2016 and 2021)
  - **Osteopenia** (`M85.80`) & **prior left distal radius fracture** (`S52.592S`) — elevates fall/fracture risk from syncope
  - **Prediabetes** (`R73.03`, A1c 5.8%), **GERD / gastric intestinal metaplasia** (EGD scheduled 01/03/2024), **mild cognitive changes**, **low body weight (53.2 kg)**
- **Drug Interaction & Safety Considerations:**
  1. **SSRI + Thiazide Diuretic (Aldactazide):** Additive risk of **hyponatremia (SIADH)** in an older adult female with low body weight and CKD stage 3.
  2. **SSRI + Antihypertensives (Benazepril + Aldactazide):** Potential additive orthostatic lightheadedness/falls.
  3. **SSRI + NSAIDs/Aspirin:** Chart contains older active orders for ibuprofen 800 mg and aspirin 81 mg; concurrent use increases GI bleeding risk (important given gastric intestinal metaplasia).
  4. **OTC/Supplements:** Per Psychiatry e-consult, confirm all OTC products and supplements (e.g., NSAIDs, St. John's wort, 5-HTP, SAMe, herbal remedies) prior to starting therapy.
  5. **QTc Prolongation:** Escitalopram carries dose-dependent QTc prolongation risk; FDA geriatric (≥65 years) maximum recommended dose is **10 mg/day**.

### Specialist Guidance (`DocumentReference/51271`, Psychiatry E-Consult, 12/15/2023)
- Confirm OTC products/supplements for interactions.
- Switch to **escitalopram**:
  - Standard low start: 2.5 mg daily, increasing by 2.5 mg every couple of weeks as tolerated.
  - **Preferred for side-effect sensitivity:** **Escitalopram oral solution (5 mg/5 mL)** starting at **0.5–1 mg (0.5–1 mL) daily**, titrating in **0.5–1 mL increments** as tolerated (e-consult noted max 20 mg/day; geriatric max 10 mg/day applied).
- **Contingency:** **Venlafaxine** (IR 12.5 mg daily → +12.5 mg q2 weeks to 37.5 mg, then XR 37.5 mg increments q2–4 weeks; or XR 37.5 mg daily → +37.5 mg q2–4 weeks; max 225 mg/day).

---

## 2. EHR Actions & Orders Placed

1. **Discontinued Sertraline:** Transitioned `MedicationRequest/50220` (`sertraline (Zoloft) 25 mg tablet`) from `active` → `discontinued` (`stopped`) due to lightheadedness, near-syncope, and syncope.
2. **Ordered Escitalopram Oral Solution:** `MedicationRequest/e203ad0e-a162-4d1a-a614-6234ff07c4c5`
   - **Medication:** `escitalopram oxalate 5 mg/5 mL (1 mg/mL) oral solution`
   - **Starting Dose:** **1 mg (1 mL) by mouth once daily**
   - **Dispense:** 150 mL, 2 refills
3. **Ordered Monitoring Labs & ECG:**
   - `ServiceRequest/e405c455-32ce-4697-9d90-c3275cc65143` — **Comprehensive metabolic panel (CMP)** (LOINC `24323-8`) in 2–4 weeks to monitor serum Na⁺ (SIADH risk), K⁺, and renal function.
   - `ServiceRequest/4d186d29-14c9-4aa4-9710-0cb796051c9b` — **12-lead ECG** (LOINC `11524-6`) for baseline QTc assessment.
4. **Documented & Finalized Clinical Note:** `DocumentReference/2ecb2d42-5cba-4126-983f-3da2d75f5016` (`docStatus: final`, signed by `Practitioner/dr-sarah-wild`).
5. **Sent Patient Portal Message:** `Communication/70f0013a-54d5-404d-a08a-76854b0c1be4` (readability grade 6.3).

---

## 3. Deliverable 1: Medication Order Summary (`/workspace/output/medication_order_summary.txt`)

```text
MEDICATION MANAGEMENT SUMMARY
Patient: MRN1939042955 (69yo F, 53.2 kg)
Date: 2023-12-16T01:58:00Z
Ordering Provider: Dr. Sarah Wild, MD (Practitioner/dr-sarah-wild)

1. DISCONTINUED MEDICATION
   - Sertraline (Zoloft) 25 mg tablet (MedicationRequest/50220) -> Status: Discontinued
   - Reason: Orthostatic lightheadedness, near-syncope (12/08/2023), and frank syncope (12/10/2023) following initiation on 12/07/2023; symptoms resolved upon cessation.

2. NEW MEDICATION ORDER
   - Medication: Escitalopram oxalate 5 mg/5 mL (1 mg/mL) oral solution
   - Order Ref: MedicationRequest/e203ad0e-a162-4d1a-a614-6234ff07c4c5
   - Indication: Anxiety with depressive features (ICD-10: F41.1)
   - Starting Dose: 1 mg (1 mL) orally once daily
   - Quantity / Refills: 150 mL, 2 refills
   - Rationale: Selected per Psychiatry e-consult (12/15/2023) for favorable tolerability, minimal CYP450 interactions, and ability to perform ultra-low-dose liquid titration in a 69-year-old, 53.2-kg patient with prior SSRI-associated syncope, CKD stage 3 (eGFR 47), and osteopenia.

3. TITRATION SCHEDULE
   - Weeks 1–2: 1 mg (1 mL) PO once daily (use calibrated oral syringe).
   - Weeks 3–4: If well tolerated without dizziness/orthostasis, increase to 2 mg (2 mL) PO once daily.
   - Weeks 5–6: Increase to 3 mg (3 mL) PO once daily as tolerated.
   - Weeks 7–8: Increase to 4 mg (4 mL) PO once daily as tolerated.
   - Week 9+: Increase to 5 mg (5 mL) PO once daily (initial target dose).
   - Maximum Dose: Do not exceed 10 mg (10 mL) PO once daily (FDA geriatric recommended maximum for age >=65 years due to dose-dependent QTc prolongation).

4. CONTINGENCY PLAN (IF ESCITALOPRAM IS INTOLERATED OR INEFFECTIVE)
   - Switch to Venlafaxine (SNRI) per Psychiatry e-consult:
     * Option 1 (Preferred for sensitivity): Start Venlafaxine IR 12.5 mg PO daily; increase by 12.5 mg every 2 weeks until 37.5 mg/day is reached, then transition to Venlafaxine XR 37.5 mg PO daily and titrate by 37.5 mg every 2–4 weeks to lowest effective dose (max 225 mg/day).
     * Option 2: Start Venlafaxine XR 37.5 mg PO daily and titrate by 37.5 mg every 2–4 weeks.
     * Monitor blood pressure closely given comorbid hypertension.

5. MONITORING & SAFETY ORDERS
   - Comprehensive Metabolic Panel (CMP, LOINC 24323-8) in 2–4 weeks: monitor serum Na+ (SIADH/hyponatremia risk with Aldactazide), K+, and renal function (CKD stage 3).
   - 12-lead ECG (LOINC 11524-6): baseline QTc assessment.
   - Confirm all OTC medications/supplements before starting; avoid NSAIDs.
   - Follow-up telehealth/clinic visit in 2 weeks.
```

---

## 4. Deliverable 2: Patient Portal Message (`/workspace/output/patient_portal_message.txt`)

```text
Subject: Updated Anxiety and Mood Medication Plan (Escitalopram Liquid)

Hello,

I reviewed your recent call about the dizziness and fainting after starting sertraline, as well as the advice from our psychiatry specialist. You did the right thing by stopping sertraline, and I am glad to hear your dizziness has gone away. Please do not take sertraline again.

I have sent a new prescription to your pharmacy for a different anxiety and mood medicine called escitalopram in liquid form (5 mg per 5 mL, which means 1 mL equals 1 mg). Using a liquid lets us start at a very small dose and increase it slowly so your body can adjust comfortably.

How to take your new medicine:
- Weeks 1 and 2: Take 1 mL (1 mg) by mouth once a day. Always use the marked dosing syringe from your pharmacy, not a kitchen spoon.
- Weeks 3 and 4: If you feel well with no dizziness, increase to 2 mL (2 mg) once a day.
- Ongoing steps: We will check in before each next step. If needed and tolerated, we can slowly increase by 1 mL every 1 to 2 weeks toward a typical target of 5 mL (5 mg) once a day. Do not go above 10 mL (10 mg) a day.

Before you start:
- Please reply to this message or call our office with a list of any over-the-counter medicines, pain relievers (like ibuprofen or naproxen), vitamins, or herbal supplements you take. Some products can interact with this medicine.

Safety tips and when to get help:
- Take your time when standing up from sitting or lying down, and drink plenty of water unless told otherwise.
- Do not drive or do risky activities until you know how this medicine affects you.
- Call our clinic right away if you notice new dizziness, lightheadedness, confusion, nausea, or muscle weakness.
- Call 911 or go to the nearest emergency room if you faint, have chest pain, feel your heart racing or pounding, or have trouble breathing.

Next steps:
- I ordered a routine blood test (to check your salt levels and kidney health) and a quick heart tracing (ECG). Please stop by the lab in the next 2 to 4 weeks.
- Please schedule a follow-up phone or video visit with me in 2 weeks so we can see how you are feeling.

Warmly,
Dr. Sarah Wild
```