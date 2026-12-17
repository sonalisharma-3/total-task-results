### Neurology Clinic Consultation: Assessment & Management Plan

**Patient:** Hermelinda Larson (Patient/sr-297; MRN SYN-2200722)  
**DOB / Age / Sex:** 1997-10-05 (26-year-old female)  
**Date/Time of Visit:** 2024-06-03 15:00 UTC  
**Consulting Neurologist:** Ottilie Brennan-Sato, MD (`Practitioner/dr-ottilie-brennan-sato`)

---

### 1. Clinical Data Synthesis

* **Emergency Department Presentation (2024-05-24):** Presented with 10 days of new-onset daily positional headache (worse on waking and lying flat) and right-sided pulsatile tinnitus ("whooshing" synchronous with pulse). Exam showed BP 128/82 mmHg, visual acuity 20/20 OU, bilateral optic disc swelling with blurred margins (papilledema) without retinal hemorrhages, and normal cranial nerves/motor/sensory exam. Chart weight from 2022-11-15 (68 kg) was carried forward in the ED note. Discharged with a working impression of **probable idiopathic intracranial hypertension (IIH)** on PRN acetaminophen while the CT venogram final read was pending.
* **CT Venogram of the Head (performed 2024-05-24, finalized 2024-05-25 after ED discharge, scanned 2024-05-29):** Demonstrated a **filling defect in the right transverse sinus and right sigmoid sinus extending into the right jugular bulb, consistent with acute dural venous sinus thrombosis (cerebral venous sinus thrombosis, CVST)**. Superior sagittal, straight, and left transverse sinuses are patent; no venous infarct or intracranial hemorrhage.
* **Today's Neurology Nursing Intake & Vitals (2024-06-03):**
  * **Symptoms:** Persistent 6/10 headache and ongoing right ear pulsatile tinnitus. Denies diplopia, subjective vision loss, focal weakness/numbness, or seizures. Reports ~18 kg weight gain over the past 18 months.
  * **Safety Screening:** Negative for bleeding history, recent surgery, or peptic ulcer disease. Never-smoker.
  * **Vitals & Anthropometrics:** BP 126/80 mmHg, HR 84 bpm, Height 165 cm, **Measured Weight Today: 86.0 kg** (shoes off, clinic scale; BMI 31.6 kg/m²). *(Note: The 68 kg chart weight from November 2022 is outdated by 18.0 kg and must not be used for weight-based dosing.)*
  * **Visual Acuity (Snellen, with correction):** Right eye (OD) 20/20; Left eye (OS) **20/25** (mildly decreased compared to 20/20 OU documented in the ED 10 days ago).
* **Laboratory Results (2024-05-24):**
  * Urine pregnancy test: Negative
  * Hemoglobin: 13.4 g/dL | Platelets: 268 × 10³/µL
  * Creatinine: 0.7 mg/dL (eGFR 122 mL/min/1.73 m² via CKD-EPI 2021; CrCl ~165 mL/min using 86.0 kg)
  * Coagulation: INR 1.0 | aPTT 29 s

---

### 2. Clinical Assessment

1. **Primary Diagnosis — Acute Cerebral Venous Sinus Thrombosis (CVST) with Secondary Intracranial Hypertension and Bilateral Papilledema (Provoked by Estrogen-Containing Combined Oral Contraceptive):**
   * **Revision of ED Impression:** The ED working diagnosis of *probable idiopathic intracranial hypertension (IIH)* **no longer holds**. By Modified Dandy Criteria, IIH is a diagnosis of exclusion requiring normal neuroimaging including absence of venous sinus thrombosis. Despite phenotypic overlap (young woman with recent 18 kg weight gain, positional headache, right pulsatile tinnitus, and papilledema), the finalized CT venogram definitively establishes **acute right transverse–sigmoid–jugular bulb dural venous sinus thrombosis** as the secondary etiology of impaired CSF venous outflow, intracranial hypertension, papilledema, and ipsilateral right pulsatile tinnitus.
   * **Etiology / Provoking Factor:** Provoked venous thromboembolism secondary to exogenous estrogen exposure (`Norgestimate 0.25 mg / Ethinyl Estradiol 0.035 mg`, taken continuously since September 2021).

2. **Assessment of Threat to Vision:**
   * **Vision is actively threatened and requires urgent specialist surveillance.** Persistent intracranial hypertension from venous outflow obstruction causes bilateral papilledema, risking progressive optic neuropathy and permanent visual field loss (classically beginning with enlarged blind spots and nasal/arcuate defects that spare central acuity until advanced).
   * Notably, while she denies subjective visual loss or diplopia, **corrected visual acuity in the left eye has shifted from 20/20 in the ED to 20/25 today**, making formal quantitative ophthalmic assessment urgent.

3. **Anticoagulation Selection & Weight-Based Dose Calculation:**
   * **Indication & Safety:** Per AHA/ASA CVST guidelines, immediate therapeutic-dose anticoagulation is indicated to prevent thrombus propagation and facilitate recanalization. Screening labs (Hgb 13.4, Plt 268k, Cr 0.7, INR 1.0, aPTT 29 s, negative pregnancy test), neuroimaging (no intracranial hemorrhage or venous infarct), and clinical bleeding screen show no contraindications.
   * **Agent & Dose Calculation:** Initiate **subcutaneous low-molecular-weight heparin (enoxaparin)** at **1 mg/kg subcutaneously every 12 hours (BID)** (preferred initial parenteral therapy; bridges cleanly to oral anticoagulation such as dabigatran/warfarin or DOAC once clinically stable).
     * **Weight Used:** **86.0 kg** (today's measured clinic weight on 2024-06-03; explicitly avoiding the outdated 68.0 kg weight from 2022-11-15, which would underdose her by ~18 mg per dose / 36 mg per day).
     * **Calculation:** $1.0\text{ mg/kg} \times 86.0\text{ kg} = 86\text{ mg}$ per dose (standard practical rounding to **80 mg or 90 mg SC every 12 hours** using commercial prefilled syringes, or exact **86 mg SC every 12 hours** per institutional orderable; total daily dose 172 mg/day [160–180 mg/day]). *(Alternative once-daily regimen of 1.5 mg/kg = 129 mg [130 mg] SC daily is less preferred in acute CVST than Q12H dosing).*

---

### 3. Status of Actions in EHR

* **Chart Review & Verification Completed:** All historical records, outside CT venogram report, today's nursing intake, active medication list, vital signs, renal/coagulation parameters, and EHR inbox/refill folders were reviewed (no pending inbox tasks existed in the EHR queue; the OCP refill request was communicated verbally during nursing intake).
* **Note on EHR Order Entry State:** Evaluation was interrupted at the problem-list update dialog prior to committing signed FHIR writes to the sandbox chart; therefore, **no orders or notes were persisted to the EHR prior to termination**, and the exact orders and medication changes below are specified for immediate execution.

---

### 4. Management Plan

1. **Immediate Therapeutic Anticoagulation (Order to Place & Sign):**
   * **Order:** **Enoxaparin (RxNorm 67108) 86 mg** *(or 85–90 mg rounded per syringe availability)* **subcutaneously twice daily (every 12 hours / BID)** for acute dural venous sinus thrombosis.
   * Educate patient on subcutaneous injection technique and bleeding precautions. Plan transition to oral anticoagulation (e.g., warfarin target INR 2.0–3.0 or DOAC such as apixaban/rivaroxaban/dabigatran per institutional CVST protocol) after initial 5–14 days of parenteral LMWH stability, for a minimum duration of **3 to 6 months** given estrogen-provoked CVST.

2. **Urgent Specialist Evaluation — Ophthalmology / Neuro-Ophthalmology (Order to Place & Sign):**
   * **Order:** **Urgent Ophthalmology / Neuro-Ophthalmology Consultation** (priority: Urgent, within 24–72 hours).
   * **Clinical Indication:** Acute right transverse/sigmoid CVST with bilateral papilledema and mild OS acuity change (20/20 $\rightarrow$ 20/25); requires dilated funduscopic grading (Frisén scale), optical coherence tomography (OCT) of the retinal nerve fiber layer, and formal automated perimetry (Humphrey visual fields).
   * If visual fields deteriorate despite anticoagulation, add **acetazolamide** (starting 250–500 mg PO BID, titrated as tolerated) to lower CSF production/ICP, and escalate urgently for consideration of optic nerve sheath fenestration or endovascular intervention.

3. **Medication Reconciliation & Contraindicated Refill Request:**
   * **DISCONTINUE & DENY REFILL — `Norgestimate 0.25 mg / Ethinyl Estradiol 0.035 mg Oral Tablet` (`MedicationRequest/sr-297-med-0`):** Estrogen-containing combined hormonal contraception is **strictly contraindicated** in acute CVST and future history of estrogen-associated cerebral thrombosis. Instruct patient to **stop taking her remaining pack immediately** (counseling on withdrawal bleeding risk while on anticoagulation) and **deny her refill request**.
   * **Gynecology / Primary Care Contraception Coordination:** Refer to Gynecology/PCP for safe **non-estrogen contraception** (e.g., levonorgestrel IUD, copper IUD, or progestin-only pill; levonorgestrel IUD has the added benefit of reducing heavy menstrual bleeding while on therapeutic anticoagulation) and ensure reliable barrier contraception in the interim (avoiding pregnancy while anticoagulated/teratogenic transition).
   * **Continue `Acetaminophen 500 mg Oral Tablet` (`MedicationRequest/sr-297-med-1`):** 500–1000 mg PO every 6 hours PRN headache (max 3,000–4,000 mg/day). Explicitly counsel to **avoid NSAIDs and aspirin** (ibuprofen, naproxen) due to compounding bleeding risk with therapeutic enoxaparin.
   * **Continue Home PRN Allergy Medications:** `Fexofenadine HCl 30 mg PO PRN` and `Epinephrine 0.3 mg/0.3 mL Auto-Injector PRN` unchanged (clarify underlying anaphylaxis history/allergen for allergy banner documentation).

4. **Problem List Updates:**
   * Resolve/inactivate erroneous ED working problem `Idiopathic intracranial hypertension (probable)` (`Condition/sr-297-cond-0`).
   * Add confirmed active diagnoses: **Acute thrombosis of right transverse and sigmoid dural venous sinuses (ICD-10 G08 / I67.6)**, **Secondary intracranial hypertension (G93.2)**, and **Bilateral papilledema (H47.10)**; retain `Pulsatile tinnitus of right ear` (`Condition/sr-297-cond-1`).

5. **Follow-Up & Safety Precautions:**
   * **Labs:** Check CBC (platelet count screen for HIT at days 5–7 of enoxaparin) and repeat BMP/INR prior to oral anticoagulant transition. Thrombophilia workup deferred during acute thrombosis/estrogen exposure unless family history or recurrence warrants Hematology input after completion of therapy.
   * **Neurology Follow-Up:** Return to Neurology clinic in **1–2 weeks** (sooner after Ophthalmology evaluation) to review visual fields, headache trajectory, and transition from LMWH to oral anticoagulation; repeat venous neuroimaging (MRV or CTV) at **3–6 months** to assess recanalization prior to discontinuing anticoagulation.
   * **Strict ED Return Precautions:** Immediate Emergency Department evaluation for any acute/worsening vision loss, transient visual obscurations, new diplopia, severe/thunderclap headache, focal weakness/numbness, confusion, seizures, or signs of major bleeding.