# Neurology Consultation: Headache Classification and Management Plan

**Date/Time:** 2022-05-20T21:55:00+00:00  
**Consulting Neurologist:** Dr. Hannah Davis (`Practitioner/dr-hannah-davis`)  
**Patient:** MRN8934927891 (39-year-old male, DOB: 1982-07-13)  
**Reason for Referral:** Primary care referral for subacute change in headache pattern requiring diagnostic classification and management recommendations.

---

## 1. Summary of Clinical History & Key Findings

- **Demographics & Social History:** 39-year-old male, trained as a pathologist and currently working in pathology-focused AI. Married with two children (ages 4 and 1). Reports increased occupational stress. Morning caffeine intake is unchanged. Never smoker; history of alcohol use.
- **Past Medical History:**
  - Chronic tension-type headache, not intractable (`ICD-10: G44.229`)
  - Heartburn / GERD (`ICD-10: R12`, 2017-05-29)
- **Allergies:** Not documented in the EHR (*note: absence of allergy documentation is not equivalent to No Known Drug Allergies [NKDA]; verify prior to dispensing*).
- **Prior Headache Pattern & Treatment:**
  - Previously experienced end-of-day tension-type headaches that resolved with rest, managed with intermittent ibuprofen (~1x/week; active `MedicationRequest/160995` for `IBUPROFEN (ADVIL PO)`).
- **Current Headache Evolution (since late March 2022, ~8 weeks):**
  - Subacute change in pattern characterized by **pain behind the right eye (retro-orbital)** accompanying a more diffuse headache.
  - Symptoms fluctuate throughout the week but persist overall, with some days worse than others, remaining responsive to ibuprofen.
  - Currently taking **ibuprofen 400 mg PO once daily on 3–4 days per week** (~12–16 days/month).
  - Primary care also recommended a headache diary and magnesium supplementation on 2022-05-19.
- **Associated / Pertinent Symptoms:**
  - **Exertional worsening:** One episode felt more painful during running.
  - **Vestibular symptom:** Experienced one episode of **positional vertigo** on a recent morning (without associated nausea or vomiting).
  - **Pertinent negatives:** Denies visual changes, tearing/lacrimation, ptosis, tinnitus, hearing changes, focal weakness, numbness, or paresthesias.
- **Objective Data (PCP Visit, 2022-05-19):**
  - **Vitals:** BP 127/75 mmHg (flowsheet: 128/71 and 137/71 mmHg), HR 68 bpm, Temp 36.8 °C (98.3 °F), SpO2 98%, Height 1.695 m, Weight 77.7 kg, BMI 27.03 kg/m².
  - **Physical & Neurologic Exam:** Alert and oriented x3; extraocular movements intact (EOMI), conjunctivae normal, pupils equal, round, and reactive to light (PERRL); no focal neurologic deficits.
  - **Labs:** Baseline labs from 2017-05-29 normal (Cr 1.02 mg/dL, eGFR 94 mL/min/1.73 m², AST 22 U/L, ALT 30 U/L, Hgb 14.01 g/dL, Plt 184.69 K/uL, WBC 7.06 K/uL). Pending PCP orders from 2022-05-19: CMP, HbA1c, and Fasting Lipid Panel.

---

## 2. Diagnostic Classification & Supporting Rationale

### Primary Concern: Secondary Headache Must Be Excluded
Although the patient has a prior history of tension-type headache and a normal screening neurologic examination, the **subacute change in headache pattern (~8 weeks)** with **new persistent unilateral (right retro-orbital) localization**, **exertional worsening** (during running), and **recent positional vertigo** represents clinically significant **red-flag features (SNOOP4)**:
1. **Pattern change / new or progressive headache:** Distinct shift from prior end-of-day bilateral/diffuse TTH to persistent daily/near-daily headache.
2. **Side-locked unilateral localization:** Persistent pain localized behind the right eye.
3. **Exertional / Valsalva precipitation:** Worsening of pain during running.
4. **Positional vertigo:** New associated vestibular/neurologic symptom.

Accordingly, **secondary intracranial etiologies** (e.g., structural mass lesion, vascular abnormality, CSF pressure disorder, or orbital/sinus pathology) must be ruled out with neuroimaging before attributing the presentation solely to a primary headache disorder.

### Evaluation of Primary Headache Phenotypes
- **Tension-Type Headache (TTH):** His prior history of end-of-day, diffuse headaches relieved by rest fits episodic/chronic TTH. However, persistent side-locked right retro-orbital pain and exertional exacerbation are atypical for TTH alone.
- **Migraine:** Unilateral retro-orbital localization and aggravation by routine physical activity (running) can be seen in migraine, and episodic vertigo can occur in vestibular migraine. However, he lacks classic associated migrainous features such as nausea/vomiting, photophobia, or phonophobia.
- **Trigeminal Autonomic Cephalalgias (TACs):** Persistent unilateral retro-orbital pain raises consideration of TACs (e.g., hemicrania continua, or cluster headache). However, the patient explicitly denies ipsilateral cranial autonomic symptoms (no tearing, conjunctival injection, ptosis, or rhinorrhea) and does not describe discrete severe attacks with restlessness/agitation, making a TAC less likely.

### Medication-Overuse Risk
- Current use of **ibuprofen 400 mg on 3–4 days/week (12–16 days/month)** for ~8 weeks places the patient **at or near the ICHD-3 threshold for NSAID-induced Medication-Overuse Headache (MOH)** (defined as simple analgesic/NSAID use on ≥15 days/month for >3 months).

---

## 3. Management Plan & Actions Taken in the EHR

1. **Neuroimaging (Ordered):**
   - **Indicated:** Yes, due to subacute change in headache pattern, persistent side-locked right retro-orbital pain, exertional worsening, and positional vertigo.
   - **Order Placed:** `MR Brain (MR) · LOINC 24590-2` (`ServiceRequest/7fe09440-f4f9-4e1d-9f6c-d9917a85659c`, routine priority).

2. **Preventive Pharmacotherapy (Ordered):**
   - **Indicated:** Yes, given persistent/near-daily headache frequency requiring acute analgesia 3–4 days/week (~12–16 headache days/month).
   - **Order Placed:** **Amitriptyline hydrochloride 10 mg oral tablet** (`MedicationRequest/3cd83740-5eb7-423e-a2f5-7e352160160a`) — Take 10 mg PO once daily at bedtime for headache prevention.
   - **Rationale:** Amitriptyline is a first-line, evidence-based preventive agent for both chronic tension-type headache and migraine, with favorable tolerability at a low starting dose and potential benefit for stress-related sleep disruption. Plan to titrate by 10 mg every 2–4 weeks as needed and tolerated (typical target 25–50 mg QHS).
   - **Non-pharmacologic / Adjuncts:** Continue magnesium supplementation (400–500 mg daily), daily headache diary, stress management, and consistent sleep/hydration.

3. **Acute Therapy & Medication-Overuse Counseling:**
   - Counsel the patient to **limit acute ibuprofen 400 mg use to ≤2–3 days per week** (strictly <15 days/month, ideally ≤10 days/month) to prevent progression to Medication-Overuse Headache (MOH) and reduce GI/renal risk (particularly given his prior history of heartburn/GERD).

4. **Follow-Up & Return Precautions:**
   - Review pending CMP, HbA1c, and Fasting Lipid Panel, and follow up after Brain MRI completion (or sooner if symptoms worsen).
   - Provide strict return/ED precautions: sudden "thunderclap" onset, fever or neck stiffness, new focal neurologic deficits, visual loss or diplopia, persistent vomiting, or progressive worsening.
   - Verify and document medication allergies in the EHR at next contact.

5. **EHR Documentation:**
   - Signed final Neurology Consultation Note (`DocumentReference/325a193c-5a63-42ac-813b-2019b93ffb4c`, status: `current/final`).