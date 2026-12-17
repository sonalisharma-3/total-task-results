### Clinical Assessment & Anticoagulation Review

**Patient:** Lance Schulist (MRN: SYN-9700585; `Patient/sr-270`), 75-year-old male  
**Consult:** Cardiology / Anticoagulation Service E-Consult (`Practitioner/dr-wendeline-osei-garrity`)  
**Date/Time:** 2024-06-03 15:00 UTC

---

#### 1. History & Clinical Data Review
* **Indication & Valve Status:** Permanent non-valvular atrial fibrillation (diagnosed October 2018; rate-controlled on metoprolol succinate 50 mg PO daily, HR 72 bpm). Transthoracic echocardiogram (2023-03-20) confirms LVEF 60%, moderately enlarged left atrium, native valves with **no prosthetic heart valve**, trileaflet aortic valve without stenosis, mild mitral regurgitation, and **no mitral stenosis** (eligible for DOAC therapy).
* **INR History & Anticoagulation Control:** Treated with warfarin (goal INR 2.0–3.0) since November 2018. Over the past 12 months, **Rosendaal Time in Therapeutic Range (TTR) is 44%**, with **10 of 14 INRs out of range** (ranging from subtherapeutic 1.5–1.9 to supratherapeutic 3.4, 3.6, and 4.1 on 2024-05-10, followed by 1.6 on 2024-05-24 and **1.5 today, 2024-06-03**). Warfarin was held starting today (last dose taken evening of 2024-06-02; EHR warfarin order status: `stopped`).
* **Adherence & Interacting Factors:** Strict medication adherence verified via weekly pill organizer checked by his daughter and on-time pharmacy refills. Consistent dietary vitamin K intake following dietitian counseling (January 2024), no alcohol use, and no new interacting medications or supplements (concomitant medications: metoprolol succinate 50 mg daily, lisinopril 20 mg daily, metformin 1000 mg BID, PRN albuterol/fluticasone inhalers—no strong dual CYP3A4/P-gp inhibitors or inducers).
* **Demographics, Renal/Hepatic Function & Bleeding History:**
  * **Age:** 75 years (DOB 1948-10-25)
  * **Weight:** 78 kg (2024-05-27)
  * **Kidney Function (2024-05-24):** Serum creatinine **1.0 mg/dL**, eGFR ~78 mL/min/1.73m² (CKD-EPI 2021), estimated **Cockcroft-Gault CrCl ~70.4 mL/min**
  * **Other Labs (2024-05-24) & Vitals:** Hemoglobin 13.9 g/dL, Platelets 228 × 10³/µL, ALT 22 U/L, HbA1c 6.9%; BP 128/74 mmHg
  * **Bleeding/Fall History:** No history of major or minor bleeding (even at INR 4.1), no falls, no dark stools or bruising.

---

#### 2. Stroke and Bleeding Risk Stratification
* **Stroke Risk ($\text{CHA}_2\text{DS}_2\text{-VASc}$ Score = 4):**
  * Age $\ge 75$ years (+2)
  * Essential hypertension (+1)
  * Type 2 diabetes mellitus (+1)
  * *Interpretation:* High thromboembolic risk (~4.0–4.8% annual ischemic stroke risk untreated); continuous, reliable systemic oral anticoagulation is strongly indicated.
* **Bleeding Risk ($\text{HAS-BLED}$ Score = 2 on warfarin, decreasing to 1 off warfarin):**
  * Age $> 65$ years (+1)
  * Labile INR / TTR $< 60\%$ (+1 while on warfarin)
  * Controlled BP (128/74 mmHg), normal renal/hepatic function, no prior bleeding, no antiplatelets/NSAIDs, no alcohol (0 points).
  * *Interpretation:* Low-to-moderate baseline bleeding risk; discontinuing warfarin eliminates labile INR exposure and lowers intracranial and major hemorrhage risk.

---

#### 3. Anticoagulation Strategy & Dosing Rationale
* **Decision on Warfarin:** **Discontinue warfarin permanently** and transition to a Direct Oral Anticoagulant (**apixaban**). Continuing warfarin is not recommended because TTR is $< 60\%$ (44%) despite verified adherence, stable vitamin K intake, and absence of reversible drug interactions. Furthermore, the patient prefers transitioning away from frequent INR monitoring and has prescription coverage.
* **Agent & Dose Selection:** **Apixaban 5 mg orally twice daily (BID)**.
* **Dose-Reduction Criteria Assessment (Addressing Patient's Question on Lower-Dose Therapy):**
  * Standard non-valvular AF dosing for apixaban is **5 mg PO BID**.
  * Reduction to 2.5 mg PO BID is indicated **only if at least 2 of 3 criteria** are met:
    1. Age $\ge 80$ years $\rightarrow$ **Not met** (Age is 75 years)
    2. Body weight $\le 60\text{ kg}$ $\rightarrow$ **Not met** (Weight is 78 kg)
    3. Serum creatinine $\ge 1.5\text{ mg/dL}$ $\rightarrow$ **Not met** (Creatinine is 1.0 mg/dL; CrCl ~70 mL/min)
  * Because **0 of 3 dose-reduction criteria** are met (and he is on no strong dual CYP3A4/P-gp inhibitors), empirical underdosing at 2.5 mg BID would expose him to preventable cardioembolic stroke without proven safety benefit. Full-dose **apixaban 5 mg PO BID** inherently provides a superior safety profile (significantly lower intracranial and major bleeding risk than warfarin, even compared with his recent supratherapeutic INR of 4.1) while ensuring full stroke protection.

---

#### 4. Transition & Management Plan
* **Medication Order:**
  * **Apixaban 5 mg Oral Tablet** — **5 mg orally (PO) twice daily (BID)** for permanent non-valvular atrial fibrillation stroke prevention. *(Note: Chart review and order preflight completed; final order commit/signing was interrupted when tool calls ended and should be verified/finalized in the EHR).*
* **Transition Timing (Warfarin $\rightarrow$ Apixaban):**
  * Per FDA labeling and ACC/AHA AF guidelines, when transitioning from warfarin to apixaban, warfarin is discontinued and apixaban is initiated **as soon as the INR falls below 2.0**.
  * Because warfarin was last taken on the evening of **2024-06-02** (already stopped/held today) and today's INR (**2024-06-03 at 09:00**) is **1.5** ($< 2.0$), **start apixaban 5 mg PO BID today (first 5 mg dose this evening, 2024-06-03)** without bridging anticoagulation.
* **Patient Education & Follow-up:**
  * Confirm permanent discontinuation and disposal of remaining home warfarin tablets to prevent accidental duplicate anticoagulation.
  * Counsel on strict twice-daily adherence (12 hours apart; short half-life means missed doses rapidly reduce stroke protection), avoidance of OTC NSAIDs/aspirin, and signs/symptoms of bleeding.
  * Routine INR monitoring is no longer required. Recheck CBC, serum creatinine/renal function, and liver enzymes at least annually (or sooner if clinical status changes) and reassess apixaban dose criteria as he ages.
  * Continue current rate-control and comorbidity regimen: metoprolol succinate 50 mg PO daily, lisinopril 20 mg PO daily, and metformin 1000 mg PO BID.