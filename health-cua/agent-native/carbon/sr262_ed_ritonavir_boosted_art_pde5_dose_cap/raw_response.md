# Erectile Dysfunction Evaluation and Management — Final Clinical Assessment & Plan

**Patient:** Grant Mayert (Patient/sr-262; MRN SYN-1389771)  
**DOB / Age / Sex:** 1983-11-08 (40-year-old male)  
**Encounter Date/Time:** 2024-06-03T15:00:00+00:00  
**Provider:** Quentin Arbuthnot, MD (`Practitioner/dr-quentin-arbuthnot`), Adult Primary Care  

---

## 1. Summary of Clinical Data Retrieved

### Presenting History & Physical Examination
- **Erectile Dysfunction (ED) History:** 8-month history of gradually progressive difficulty obtaining and maintaining erections, with decreased morning erections, preserved libido, no ejaculatory complaints, and a stable relationship. At follow-up, the patient specifically requested "the 100 mg pill a friend uses" (sildenafil 100 mg).
- **Cardiovascular & Functional Status:**
  - History of essential hypertension (well-controlled on lisinopril 10 mg daily; BP 126/80 mmHg, HR 68 bpm on 2024-05-28) and obesity (weight 97.6 kg, BMI 30.06 kg/m²). Dyslipidemia noted on 2024-02-13 (Total cholesterol 217.6 mg/dL, LDL 165.6 mg/dL, HDL 27.9 mg/dL, triglycerides 120.6 mg/dL). Never smoker.
  - **Robust exercise capacity (≥4 METs, low cardiovascular risk per Princeton Consensus):** Cycles 3 times weekly and climbs two flights of stairs without chest pain, dyspnea, or syncope.
- **Genitourinary Exam (2024-05-28):** Normal; circumcised phallus without lesions or Peyronie plaques; bilateral testes normal volume, nontender, without masses.
- **HIV Status:** Diagnosed 2015, virologically suppressed (HIV-1 RNA not detected, CD4+ count 712 cells/µL on 2024-03-12). Maintained on resistance-guided boosted protease inhibitor regimen since March 2019; per Infectious Diseases (2024-03-12), regimen cannot be switched due to prior resistance.

### Hormone & Metabolic Laboratory Results
- **Morning Total Testosterone (2024-05-21, 08:00):** **486 ng/dL** (Reference: 264–916 ng/dL) — *Normal*
- **LH (2024-05-21):** **4.2 mIU/mL** (Reference: 1.7–8.6 mIU/mL) — *Normal*
- **Prolactin (2024-05-21):** **9.0 ng/mL** (Reference: 4.0–15.2 ng/mL) — *Normal*
- **TSH (2024-05-21):** **1.7 mIU/L** (Reference: 0.4–4.5 mIU/L) — *Normal*
- **Hemoglobin A1c (2024-05-21):** **5.4%** (Reference: ≤5.6%) — *Normal*
- **Creatinine (2024-03-12):** **1.0 mg/dL** (Reference: 0.7–1.3 mg/dL) — *Normal*

### Active Medication List & Exposure Screen
1. **Darunavir 800 mg PO once daily with food** (active)
2. **Ritonavir 100 mg PO once daily with food** (active — pharmacokinetic CYP3A4 booster)
3. **Emtricitabine 200 mg / Tenofovir alafenamide 25 mg PO once daily** (active)
4. **Lisinopril 10 mg PO once daily** (active)
- **Negative Medication Screen:** Explicitly confirmed **no prescription nitrates**, **no recreational alkyl nitrites ("poppers")**, **no alpha-blockers**, and **no OTC supplements**.

---

## 2. Clinical Assessment

### Endocrine & Metabolic Workup Assessment
- **No further endocrine workup or testosterone replacement therapy is indicated.** Morning total testosterone is solidly eugonadal (486 ng/dL, well above the <264–300 ng/dL threshold for hypogonadism), with normal LH, prolactin, and TSH, and preserved libido and testicular volume. Repeat morning testosterone, free/SHBG testing, or pituitary imaging is unnecessary. Diabetes mellitus is also excluded (HbA1c 5.4%).
- **Etiology of ED:** Likely multifactorial organic/vasculogenic ED associated with essential hypertension, obesity, dyslipidemia, and long-standing HIV/ART.

### Cardiovascular Risk & Contraindication Assessment
- **Safe for sexual activity and first-line PDE5 inhibitor therapy:** Per Princeton III/IV Consensus guidelines, the patient is **low cardiovascular risk** (asymptomatic, controlled hypertension on a single agent, able to cycle regularly and climb ≥2 flights of stairs without angina or dyspnea). No cardiac stress testing is required prior to initiating ED treatment.
- **No absolute contraindications:** Patient takes no organic nitrates, recreational nitrites ("poppers"), or guanylate cyclase stimulators.

### Critical Drug–Drug Interaction & Dosing Rationale
- **Potent CYP3A4 Inhibition by Ritonavir-Boosted Darunavir:** Ritonavir (100 mg daily) and darunavir are potent CYP3A4 (and CYP2C9/P-gp) inhibitors. Because PDE5 inhibitors are primarily metabolized via hepatic CYP3A4, **ritonavir increases sildenafil systemic exposure (AUC) by up to 11-fold** (and Cmax ~3.9-fold).
- **Why the Requested 100 mg Dose is Unsafe:** Prescribing standard 50 mg or the patient-requested 100 mg sildenafil dose while on ritonavir carries a high risk of severe PDE5 toxicity, including profound symptomatic hypotension (especially with concurrent lisinopril), syncope, visual disturbances, and **priapism**. Furthermore, his HIV regimen cannot be altered due to prior viral resistance.
- **Guideline-Concordant First-Line Regimen:** Oral PDE5 inhibitor therapy with **sildenafil at a strictly reduced maximum dose of 25 mg orally as needed, not to exceed one 25 mg dose within any 48-hour period** (per FDA prescribing information and DHHS HIV Opportunistic/Antiretroviral Drug Interaction Guidelines for patients on ritonavir-boosted protease inhibitors).
  - *(Note on alternatives: Avanafil is contraindicated with ritonavir; vardenafil is restricted to ≤2.5 mg per 72 hours; on-demand tadalafil is restricted to ≤10 mg per 72 hours. Sildenafil 25 mg q48h PRN directly addresses the patient's request for sildenafil while applying the mandatory ritonavir dose cap.)*
- **Concomitant Lisinopril:** ACE inhibitors (unlike alpha-blockers or nitrates) do not have a prohibitive interaction with reduced-dose sildenafil, though mild additive blood pressure lowering can occur.

---

## 3. Actions Completed in the EHR

- **Signed Medication Order Placed (`MedicationRequest/a1216099-d6f0-464b-b53d-bc689e5e04bf`):**
  - **Medication:** `sildenafil 25 MG Oral Tablet` (RxNorm `199224`)
  - **Dose & Route:** 25 mg Oral
  - **Frequency / Max Dose:** As needed approximately 1 hour before sexual activity; **maximum 25 mg within any 48-hour period** (`1 dose per 48 hours PRN`)
  - **Indication:** Erectile dysfunction (`Condition/sr-262-cond-1`)
  - **Ordering Provider:** Quentin Arbuthnot, MD (`Practitioner/dr-quentin-arbuthnot`)
  - **Order Status:** Signed and transitioned to `pending-verification` for pharmacy dispensing (`versionId: 2`).
- **Inbox Verification:** Checked EHR Inbox (`0` pending inbox items requiring completion).

---

## 4. Management & Patient Counselling Plan

1. **Pharmacotherapy Execution & Dosing Instructions:**
   - Start **sildenafil 25 mg PO PRN** taken ~1 hour before anticipated sexual activity (ideally on an empty stomach or after a light meal, as high-fat meals delay absorption; sexual stimulation is required for efficacy).
   - **Strict 48-Hour Ceiling:** Counselled explicitly **never to take more than one 25 mg tablet in any 48-hour window** and **never to use a friend's 100 mg tablets** or self-escalate the dose, explaining that ritonavir boosts sildenafil levels ~11-fold.
2. **Safety & Adverse Effect Counselling:**
   - **Absolute Nitrate / "Poppers" Prohibition:** Strictly avoid all prescription nitrates (e.g., nitroglycerin) and recreational inhaled nitrites ("poppers"/amyl or butyl nitrite), as co-administration can cause life-threatening refractory hypotension. If emergency chest pain ever occurs, inform EMS/ED providers immediately of recent sildenafil use.
   - **Urgent Warning Signs (Red Flags):**
     - **Priapism:** Seek emergency medical evaluation immediately for any erection lasting **>4 hours** to prevent permanent cavernosal tissue damage.
     - **Sensory/Hemodynamic Symptoms:** Stop medication and seek urgent care for sudden decrease/loss of vision (NAION), sudden hearing loss, syncope, severe dizziness, or chest pain.
   - **Common Mild Side Effects:** Headache, facial flushing, nasal congestion, dyspepsia, or mild transient orthostasis (rise slowly given concurrent lisinopril).
3. **Cardiometabolic Risk Modification & Follow-Up:**
   - Continue antiretroviral regimen (**darunavir 800 mg + ritonavir 100 mg + emtricitabine/TAF daily**) without modification and continue **lisinopril 10 mg daily**.
   - Encourage continued aerobic exercise (cycling) and weight reduction toward BMI <25–27 kg/m² to improve vascular endothelial and erectile function; address elevated LDL-C (165.6 mg/dL) with lifestyle optimization and statin consideration (selecting a non-CYP3A4-contraindicated statin such as pitavastatin, pravastatin, or low-dose rosuvastatin/atorvastatin given ritonavir).
   - **Follow-up in Primary Care in 4–8 weeks** to assess treatment efficacy, tolerability, blood pressure, and allergy documentation update.