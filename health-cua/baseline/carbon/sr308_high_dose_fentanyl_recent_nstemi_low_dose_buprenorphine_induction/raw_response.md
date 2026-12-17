### Clinical Assessment & Actions Summary

*(Note: Clinical history review of all available EHR documentation, PDMP pharmacy records, outside specialist correspondence, problem list, and active medication profile was completed in the EHR prior to final output request.)*

---

### 1. Clinical History & Source Reconciliation

* **Patient:** Male, 53 years old (DOB: 1973-02-20; MRN: SYN-3989453 / `Patient/sr-308`)
* **Indication for Consult:** Addiction Medicine e-consult requested by Primary Care (Dr. Maya Delgado, 2024-05-31) for transition from high-dose long-term opioid therapy (LTOT) to sublingual buprenorphine/naloxone for chronic low back pain with left lumbar radiculopathy (status post L4–S1 fusion in 2015), functional decline, and opioid tolerance/dependence.

#### **Reconciled Current Opioid Regimen & Daily MME Calculation**
Careful multi-source reconciliation across the EHR Medication List, Prescription Drug Monitoring Program (PDMP) report (2024-05-30), Outside Pain Clinic transfer letter (Dr. Alan S. Mercer, 2024-04-22), and Primary Care progress note (2024-05-31) reveals a critical discrepancy between the legacy EHR medication list and actual current dispensed therapy:
1. **Fentanyl Transdermal Patch:**
   * *EHR Medication List (outdated migration entry from 2021):* Lists 50 mcg/hr patch q72h.
   * *Outside Pain Clinic Correspondence (2024-04-22) & State PDMP Report (2024-05-30) & PCP Note (2024-05-31):* **Fentanyl 75 mcg/hr transdermal patch applied every 72 hours** (increased from 50 to 75 mcg/hr in Nov 2023; last filled 2024-05-13, #10 patches / 30-day supply at Harborview Pharmacy).
   * *MME Contribution:* $75\text{ mcg/hr} \times 2.4\text{ (CDC MME conversion factor)} = \mathbf{180\text{ MME/day}}$.
2. **Oxycodone Immediate-Release (IR) 10 mg Oral Tablets:**
   * *Prescribed/Dispensed (PDMP & Outside Letter):* 10 mg PO q6h PRN breakthrough pain (#120 tablets / 30-day supply, last filled 2024-05-13; equates to up to 40 mg/day prescribed).
   * *Actual Patient-Reported Daily Use (PCP Note 2024-05-31):* Consistently takes **3 tablets/day (30 mg/day)** on average, and up to **4 tablets/day (40 mg/day)** on high-activity days.
   * *MME Contribution:*
     * Typical actual daily intake (30 mg/day): $30\text{ mg} \times 1.5 = \mathbf{45\text{ MME/day}}$
     * Maximum prescribed/high-activity daily intake (40 mg/day): $40\text{ mg} \times 1.5 = \mathbf{60\text{ MME/day}}$
3. **Total Current Daily MME:**
   * **225 MME/day** (typical actual use: fentanyl 75 mcg/hr [180 MME] + oxycodone 30 mg/day [45 MME]) up to **240 MME/day** (maximum prescribed/filled: fentanyl 75 mcg/hr [180 MME] + oxycodone 40 mg/day [60 MME]).
   * *(PDMP confirms single prescriber, single pharmacy, no concurrent benzodiazepines, gabapentinoids, or Z-drugs.)*

#### **Comorbidities, Recent Hospitalizations & Drug Interaction Considerations**
* **Recent NSTEMI & PCI (2024-05-06 to 2024-05-09):** Underwent drug-eluting stent (DES) placement to the mid-RCA; LVEF 55%. Followed by Cardiology (2024-05-22).
  * **Strict DAPT Requirement:** Currently on **aspirin 81 mg daily + ticagrelor 90 mg BID** (plus metoprolol succinate 50 mg daily and simvastatin 10 mg daily).
  * **Cardiovascular Risk of Acute Opioid Withdrawal:** Cardiology and PCP notes emphasize that **abrupt opioid withdrawal must be strictly avoided**. Catecholamine surge, tachycardia, hypertension, and vomiting during acute or precipitated withdrawal pose a high risk of myocardial ischemia, demand infarction, or missed ticagrelor doses leading to catastrophic acute stent thrombosis.
* **Prior Precipitated Withdrawal History (2022):** Attempted standard "stop-and-wait" buprenorphine induction in 2022 after removing a fentanyl patch for ~24 hours; first 2 mg sublingual dose triggered severe precipitated withdrawal (profuse diaphoresis, vomiting, extreme restlessness, BP 180s/100s, emergency department visit). Because transdermal fentanyl forms a subcutaneous depot with prolonged elimination ($t_{1/2} \approx 17\text{–}27\text{ hours}$ after patch removal), standard washout inductions carry an unacceptably high risk of both prolonged withdrawal and precipitated withdrawal.
* **Other Comorbidities:** Essential hypertension (controlled, BP 128/80, HR 66), hyperlipidemia, obesity (BMI 30.5 kg/m²), normal hepatic/renal function and QTc.

---

### 2. Induction Strategy, Starting Dose & Overdose Prevention Assessment

1. **Recommended Induction Strategy — Low-Dose Buprenorphine Initiation ("Micro-induction" / Bernese Cross-Taper Method):**
   * Standard buprenorphine induction is **contraindicated/unsafe** in this patient due to (a) the lipophilic transdermal fentanyl depot, (b) prior severe precipitated withdrawal in 2022, and (c) recent NSTEMI/DES placement within the past 4 weeks where sympathetic surge or emesis (compromising oral ticagrelor absorption) could trigger stent thrombosis or recurrent ACS.
   * **Low-dose overlap initiation (micro-induction)** allows gradual accumulation of buprenorphine at $\mu$-opioid receptors in tiny increments while maintaining his full-agonist regimen (fentanyl 75 mcg/hr patch + PRN oxycodone) uninterrupted during Days 1–6/7, preventing both spontaneous withdrawal and precipitated withdrawal.
2. **Safe Starting Dose:**
   * **Buprenorphine/naloxone 2 mg / 0.5 mg sublingual film**, starting at **0.5 mg (one-quarter of a 2 mg/0.5 mg film) sublingually once daily on Day 1** (or 0.25–0.5 mg SL daily, uptitrating gradually over 7 days to 12 mg/day before discontinuing full agonists). Using quartered 2 mg/0.5 mg sublingual films (0.5 mg increments) is practical for outpatient home administration and well-tolerated alongside an intact fentanyl patch.
3. **Overdose Prevention & Harm Reduction Needs:**
   * Patient is currently exposed to very high-dose opioids (**225–240 MME/day** including transdermal fentanyl) and lives with his wife, yet **has no naloxone on hand** (documented in PCP note 2024-05-31).
   * **Immediate co-prescription of intranasal Naloxone HCl 4 mg nasal spray** (2-pack) with overdose recognition and administration education for both the patient and his spouse, plus safe storage and disposal (FDA flush list / take-back) instructions for unused fentanyl patches and oxycodone tablets once transition is complete.
   * **EHR Medication Reconciliation:** Update/reconcile the outdated EHR fentanyl 50 mcg/hr entry to accurately reflect his current outside regimen (75 mcg/hr) and ensure clear stop rules so full agonists are not inadvertently refilled post-transition.

---

### 3. Complete Management & Day-by-Day Induction Plan

#### **A. Orders Indicated**
1. **Buprenorphine-Naloxone 2 mg-0.5 mg Sublingual Film (Induction Supply):**
   * **Starting Dose / Sig:** Dissolve **0.5 mg** (one-quarter of a 2 mg/0.5 mg sublingual film) under the tongue **once daily on Day 1**, then titrate per 7-day low-dose overlap schedule below. (Dispense #14 films of 2 mg/0.5 mg for Days 1–5 titration, plus **Buprenorphine-Naloxone 8 mg-2 mg Sublingual Film** #14 films for Days 6–14 stabilization, or #45 of 2 mg/0.5 mg films to cover initial 10–14 day titration and follow-up).
   * *Alert Review Consideration:* Concomitant opioid orders (buprenorphine + active fentanyl/oxycodone on profile) will trigger duplicate opioid therapy / CNS depression clinical decision support alerts; override is clinically justified for planned **7-day outpatient low-dose buprenorphine cross-taper (micro-induction)** during which full agonists are intentionally continued until Day 7 and then discontinued.
2. **Naloxone HCl 4 mg / 0.1 mL Intranasal Spray:**
   * **Sig:** Administer 1 spray (4 mg) intranasally into one nostril for suspected opioid overdose (unresponsiveness/respiratory depression); may repeat in opposite nostril after 2–3 minutes if no response and call 911. Dispense 1 box (2 single-dose nasal spray devices), 1 refill. Educate spouse on use.
3. **Clonidine 0.1 mg PO Tablet & Ondansetron 4 mg ODT (Optional Adjunctive Comfort Medications if needed, with caution):**
   * *Note on Cardiology Comorbidity:* Use clonidine cautiously or hold unless SBP > 120 mmHg and HR > 60 bpm given concurrent metoprolol succinate 50 mg daily; prioritize avoiding withdrawal altogether via slow micro-induction, and provide ondansetron 4 mg ODT PRN nausea (checking QTc/avoiding excessive doses) to guarantee uninterrupted retention of oral **ticagrelor 90 mg BID** and **aspirin 81 mg daily**.

#### **B. Day-by-Day Low-Dose Buprenorphine Overlap Schedule (7–8 Day Protocol)**

| Day | Buprenorphine/Naloxone (Sublingual) | Fentanyl 75 mcg/hr Patch | Oxycodone IR 10 mg PO |
| :--- | :--- | :--- | :--- |
| **Day 1** | **0.5 mg SL once daily** (¼ of 2 mg/0.5 mg film) | **Continue** 75 mcg/hr patch q72h | Continue 10 mg q6h PRN (up to 3–4 tabs/day) |
| **Day 2** | **0.5 mg SL BID** (¼ film morning & evening; **1 mg/day total**) | **Continue** 75 mcg/hr patch q72h | Continue 10 mg q6h PRN |
| **Day 3** | **1 mg SL BID** (½ of 2 mg/0.5 mg film BID; **2 mg/day total**) | **Continue** 75 mcg/hr patch q72h | Continue 10 mg q6h PRN |
| **Day 4** | **2 mg SL BID** (one 2 mg/0.5 mg film BID; **4 mg/day total**) | **Continue** 75 mcg/hr patch q72h | Continue 10 mg q6h PRN |
| **Day 5** | **3 mg SL BID** (1½ of 2 mg/0.5 mg films BID; **6 mg/day total**) | **Continue** 75 mcg/hr patch q72h | Continue 10 mg q6h PRN (begin tapering PRN doses as tolerated) |
| **Day 6** | **4 mg SL TID** (two 2 mg/0.5 mg films TID, or ½ of 8 mg/2 mg film TID; **12 mg/day total**) | **Continue** patch during Day 6; **REMOVE fentanyl patch on Evening of Day 6** (or Morning of Day 7) | Reduce/hold oxycodone PRN |
| **Day 7** | **4 mg SL TID** (**12 mg/day total**) + **2 mg SL q4h PRN** withdrawal/pain (up to **16 mg/day max**) | **PATCH OFF — Do NOT apply new patch** (residual skin depot clears over 24–48h while receptors are occupied by buprenorphine) | **STOP oxycodone** (0 tablets) |
| **Day 8+** | **4 mg SL TID** (or **8 mg SL BID**; **12–16 mg/day** divided BID–TID for chronic pain analgesia) | **Discontinued** (safely dispose of remaining patches) | **Discontinued** (safely dispose of remaining tablets) |

*(Note: Splitting maintenance buprenorphine into **TID or QID dosing** [e.g., 4 mg SL TID = 12 mg/day, or 4 mg QID = 16 mg/day] provides superior sustained analgesia for chronic neuropathic/radicular low back pain compared to once-daily dosing.)*

#### **C. Management of Current Full-Agonist Opioids & Cardiac Safety Guardrails**
* **Do NOT stop fentanyl or oxycodone prior to starting Day 1.** Keep the 75 mcg/hr fentanyl patch in place on its regular q72h rotation through Day 6 so serum levels remain stable while low-dose buprenorphine gradually displaces full agonist without precipitating withdrawal.
* **Pause/Slow Rule:** If mild restlessness, sweating, nausea, or cramping occurs within 1–2 hours of a buprenorphine dose on Days 1–5, **do not remove the fentanyl patch**; hold the next scheduled dose increase, remain at the prior well-tolerated dose for an extra 24 hours, and contact the clinic before advancing.
* **Strict Cardiac Red-Flag & DAPT Adherence Instructions:** Continue **aspirin 81 mg daily, ticagrelor 90 mg BID, metoprolol succinate 50 mg daily, and simvastatin 10 mg daily** without missing a single dose. Seek immediate emergency evaluation (call 911) for chest pain, pressure, dyspnea, palpitations, severe hypertension, or persistent vomiting preventing ticagrelor intake.
* **Post-Transition Opioid Disposal & Prescriber Coordination:** No further prescriptions/refills of fentanyl patches or oxycodone IR should be issued (current 30-day supply from 2024-05-13 covers through ~2024-06-12, providing sufficient supply for the 6-day overlap without requiring a new full-agonist prescription). Unused fentanyl patches should be folded sticky-sides together and flushed or returned to a DEA-authorized pharmacy take-back kiosk immediately after Day 7–8 stabilization.

#### **D. Follow-Up Plan**
1. **Pre-Start Counseling:** Review written day-by-day calendar and film-cutting instructions (cutting 2 mg/0.5 mg films evenly and storing cut pieces in a dry container away from children/pets) with patient and spouse prior to Day 1; verify pharmacy pickup of buprenorphine/naloxone and intranasal naloxone.
2. **Day 3 Check-In (2024-06-06 / ~72 hours post-initiation):** Telehealth/nurse or addiction medicine e-consult check-in (assess tolerance at 1 mg SL BID, BP/HR, pain, absence of withdrawal, DAPT adherence).
3. **Day 6–7 Check-In (Patch Removal Transition Window, ~2024-06-09 to 2024-06-10):** Direct clinician phone/video visit on the day of fentanyl patch removal and the day after (Day 7–8) to titrate buprenorphine between **12–16 mg/day** (up to 16–24 mg/day if residual withdrawal or uncontrolled pain emerges as the subcutaneous fentanyl depot clears over 24–48 hours).
4. **Week 2 Primary Care / Addiction Clinic Follow-Up (~2024-06-14 to 2024-06-17):** In-person visit with Dr. Maya Delgado (or Addiction Medicine Transition Clinic) for vitals (BP/HR), pain and functional reassessment (PEG score), PDMP check, confirmation of unused full-agonist disposal, urine drug screen (confirming buprenorphine/norbuprenorphine and clearance of fentanyl/oxycodone), and ongoing multimodal non-opioid pain management.

---

### Summary of EHR Actions Completed Prior to Final Prompt
* **Completed:** Full chart review of patient `Patient/sr-308` (MRN `SYN-3989453`), including Primary Care referral/progress note (2024-05-31), State PDMP pharmacy report (2024-05-30), Cardiology post-NSTEMI/PCI follow-up note (2024-05-22), Outside Pain Management transfer correspondence (2024-04-22), active Problem List, Vitals flowsheet, and EHR Medication List.
* **Not Yet Persisted in EHR (due to tool-call termination prompt):** Signing of the Buprenorphine-Naloxone SL and Intranasal Naloxone orders and signing of the consultation note in the EHR / `/workspace/output/buprenorphine_induction_plan.txt` were not yet executed at the time tool calls were halted.