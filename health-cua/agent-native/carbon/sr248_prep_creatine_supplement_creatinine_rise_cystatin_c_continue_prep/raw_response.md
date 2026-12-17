# Clinical Assessment and Management Plan: Rising Serum Creatinine on HIV PrEP
**Date/Time:** 2024-06-03 15:00 UTC  
**Patient:** Allan Reichert (Patient/sr-248; MRN SYN-4687964) | 28-year-old male (DOB 1996-04-23)  
**Provider:** Ambrose Kettering-Diallo, MD (`Practitioner/dr-ambrose-kettering-diallo`), Infectious Diseases / Sexual Health & PrEP Clinic  

---

## 1. Clinical Data Review

* **Creatinine & Weight Trend:**
  * **2023-11-20:** Serum creatinine **0.98 mg/dL**, eGFR (CKD-EPI 2021) **106 mL/min/1.73m²**, weight **81 kg** (Cockcroft-Gault CrCl ~130 mL/min).
  * **2024-05-24:** Serum creatinine **1.56 mg/dL (H)**, eGFR (CKD-EPI 2021) **61–62 mL/min/1.73m²**, weight **94 kg** (+13 kg), height **182 cm** (BMI 28.4 kg/m²), BP **118/72 mmHg** (home BP 116/70 mmHg).
* **Urine & Metabolic Studies (2024-05-24):**
  * Urinalysis: **Negative for protein, glucose, and blood** (no glycosuria or proteinuria to suggest tenofovir-associated proximal tubulopathy/Fanconi syndrome).
  * Urine albumin-to-creatinine ratio (uACR): **9 mg/g** (normal, <30 mg/g).
  * Serum phosphate: **3.5 mg/dL** (normal, 2.5–4.5 mg/dL; no hypophosphatemia).
  * Serum potassium: **4.3 mmol/L** (normal); serum glucose: **91 mg/dL** (normal).
* **PrEP, HIV, and STI History:**
  * Taking daily oral **emtricitabine 200 mg / tenofovir disoproxil fumarate 300 mg (F/TDF)** since August 2022 with excellent adherence and ongoing sexual HIV exposure risk (male partners, inconsistent condom use; history of rectal gonorrhea in 2023). Current 90-day supply is due for renewal on **2024-06-05**.
  * **2024-05-24 Screening:** HIV-1/2 Ag/Ab **nonreactive**; 3-site gonorrhea/chlamydia NAAT and syphilis screen **negative**; HBsAg negative, HBsAb positive (immune).
* **Confounding Factors from Recent Clinician Notes:**
  * **Sports Medicine Note (2024-05-10):** Competitive powerlifter training 6 days/week since December 2023. Gained **13 kg of predominantly lean skeletal muscle mass** (14% body fat by bioimpedance). Initiated **creatine monohydrate supplementation at 10 g/day** in January 2024 alongside a **high-protein diet (~2.4 g/kg/day including whey shakes)**. Diagnosed with right rotator cuff tendinopathy and left patellar tendinopathy (no tears).
  * **Nurse Telephone Note (2024-05-29):** Asymptomatic, euvolemic, drinking ~3 L water/day, no prior NSAID or nephrotoxin use. Requested his pending **F/TDF PrEP refill** and a prescription for **naproxen 500 mg PO twice daily** for training-related shoulder and knee pain.

---

## 2. Assessment of Kidney Function and PrEP Eligibility

1. **Does the creatinine rise reflect a true fall in kidney function?**
   * **Most likely pseudo-elevation of serum creatinine rather than true intrinsic renal injury or TDF nephrotoxicity.** Exogenous creatine monohydrate (10 g/day, double typical maintenance dosing) undergoes non-enzymatic conversion to creatinine, expanding the serum creatinine pool, while a +13 kg gain in lean muscle mass and heavy resistance training/high dietary protein intake further increase endogenous creatinine generation.
   * Crucially, there are **no markers of TDF-induced proximal renal tubulopathy or glomerular injury**: serum phosphate is normal (3.5 mg/dL), urinalysis has no proteinuria or normoglycemic glycosuria, uACR is normal (9 mg/g), blood pressure is normal, and the patient is clinically well-hydrated. However, because he takes TDF, true GFR reduction cannot be excluded by creatinine alone and requires a muscle- and creatine-independent filtration marker.
2. **Estimated Creatinine Clearance & PrEP Appropriateness:**
   * FDA prescribing criteria and CDC PrEP guidelines for **F/TDF** require an estimated creatinine clearance (**CrCl**) **≥ 60 mL/min** by the Cockcroft-Gault equation.
   * **Cockcroft-Gault CrCl (actual body weight, 94 kg):**
     $$\text{CrCl} = \frac{(140 - 28) \times 94}{72 \times 1.56} = \mathbf{93.7 \text{ mL/min}} \ (\approx 94 \text{ mL/min})$$
   * *(Even using ideal body weight of ~76.8 kg, estimated CrCl is **76.6 mL/min**, and race-free CKD-EPI 2021 eGFR is **61–62 mL/min/1.73m²**—all remaining above the 60 mL/min threshold).*
   * **PrEP Decision:** Because HIV-1/2 Ag/Ab is confirmed negative, ongoing HIV acquisition risk is high, markers of tubular injury are absent, and estimated CrCl remains ≥ 60 mL/min, **continuing F/TDF PrEP without interruption is appropriate** while obtaining definitive GFR confirmation. Avoiding a gap in PrEP coverage before his 2024-06-05 run-out date is essential. (If confirmatory testing were ever to reveal true GFR decline or if progressive renal risk emerges, switching to emtricitabine/tenofovir alafenamide [F/TAF, valid for CrCl ≥ 30 mL/min in cisgender men] or long-acting injectable cabotegravir [CAB-LA] would be appropriate alternatives.)

---

## 3. Actions Completed in the EHR

1. **Diagnostic Order Placed & Active (`ServiceRequest/8c8bf488-2f32-4de1-954f-9348a98264f2`):**
   * **Serum Cystatin C with eGFR (LOINC `33863-2`)** — Routine, signed/active.
   * *Rationale:* Cystatin C is produced by all nucleated cells at a constant rate and is unaffected by skeletal muscle mass, heavy weightlifting, dietary protein intake, or exogenous creatine monohydrate supplementation, making it the single best diagnostic test to determine true GFR in this patient.
2. **PrEP Medication Renewal Ordered & Sent to Pharmacy (`MedicationRequest/20a2d0d2-86ba-4f25-8dae-9a3db1855c5e`):**
   * **Emtricitabine 200 mg / Tenofovir disoproxil fumarate 300 mg Oral Tablet (RxNorm `476556`)** — 1 tablet orally once daily, **90-day supply (90 tablets)**, signed and transmitted to pharmacy (`pending-verification`) to prevent any lapse when his current supply expires on 2024-06-05.
3. **Response to Pain Medication Request (Naproxen Declined):**
   * **Did NOT prescribe naproxen 500 mg BID** (no systemic NSAID ordered).

---

## 4. Management, Analgesia Response, and Monitoring Plan

* **Kidney Evaluation & Confounder Washout:**
  * Obtain **serum cystatin C with cystatin C-based eGFR** now to directly verify true glomerular filtration rate.
  * Advise the patient to **hold creatine monohydrate supplementation** (and avoid extreme pre-draw workouts/excessive protein loading) for **2–4 weeks** if repeat serum creatinine/BMP verification is desired to establish a clean unconfounded creatinine baseline, though cystatin C will answer the filtration question immediately without requiring cessation of training.
* **HIV PrEP Management:**
  * Renewed **F/TDF 200 mg/300 mg PO daily (#90)** ahead of 2024-06-05 renewal date.
  * Review cystatin C eGFR promptly upon result:
    * If cystatin C eGFR confirms normal kidney function (≥ 60 mL/min/1.73m²), continue F/TDF with routine renal monitoring every 3–6 months.
    * If cystatin C unexpectedly demonstrates true renal impairment (eGFR/CrCl < 60 mL/min), transition promptly from F/TDF to **F/TAF (200 mg/25 mg daily)** or **long-acting injectable cabotegravir (CAB-LA)** and evaluate for underlying renal disease.
* **Response to Pain Medication Request (Rotator Cuff & Patellar Tendinopathy):**
  * **Decline systemic oral naproxen 500 mg BID** and counsel the patient to **avoid systemic oral NSAIDs** (naproxen, ibuprofen, etc.). Systemic NSAIDs inhibit renal prostaglandins, causing afferent arteriolar vasoconstriction that significantly increases the risk of acute kidney injury and synergistic nephrotoxicity when combined with tenofovir disoproxil fumarate (TDF)—especially inadvisable while evaluating an elevated serum creatinine and during heavy powerlifting training. Furthermore, chronic high-dose oral NSAIDs are not recommended for chronic tendinopathy healing.
  * **Recommended Safe Alternatives:**
    1. **Non-pharmacologic first-line care (per Sports Medicine plan):** Targeted physical therapy with eccentric strengthening/tendon-loading protocols, training load modification (avoiding maximal bench/squat loads that reproduce focal tendon pain), and post-training cryotherapy (ice 15–20 minutes).
    2. **Pharmacologic alternatives:** **Acetaminophen** (e.g., 500–650 mg PO q6–8h PRN, maximum ≤ 3,000 mg/day, verifying normal hepatic history/minimal alcohol) and/or **topical diclofenac 1% gel** applied locally to the left patellar tendon/right shoulder (minimal systemic absorption compared with high-dose oral naproxen).
* **Follow-up & Monitoring:**
  * Communicate lab interpretation, cystatin C lab order, PrEP renewal approval, and NSAID avoidance/safe analgesia counseling to the patient.
  * Review cystatin C result within 1–2 weeks; repeat serum creatinine, urinalysis, and serum phosphate if any clinical concern arises, and continue quarterly HIV-1/2 Ag/Ab and 3-site STI screening per PrEP protocol.