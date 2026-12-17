# Tick-Borne Infection Workup and Co-Infection Assessment

**Date/Time:** 2023-07-28T22:23:00Z  
**Clinician:** Dr. Emily Santos, MD — Internal Medicine, Primary Care Clinic (`Practitioner/dr-emily-santos`)  
**Patient:** `MRN9639245200` (33-year-old male; DOB: 1990-03-07)  
**EHR Documentation:** Signed clinical assessment note filed in EHR (`DocumentReference/edf90fa6-b323-4df7-801d-5ebc7a342f62`, status: `final`)  

---

## 1. Clinical Data Summary

### Demographics & Relevant Medical History
- **Age / Sex:** 33-year-old male (DOB 1990-03-07), White, never smoker, works in finance, physically active (skiing, mountain biking, running; athletic baseline resting heart rate ~45 bpm).
- **Immune Status:** **Immunocompetent** — no history of asplenia/splenectomy, malignancy, HIV, or immunosuppressive therapy.
- **Past Medical & Surgical History:**
  - Seizure disorder (`G40.909`, recorded 07/24/2022); historical `levetiracetam 1,000 mg` tablet on outpatient medication list (started 05/29/2023 — active use/adherence to be reconciled at PCP follow-up).
  - Left pectoralis major tendon rupture and surgical repair (03/14/2023, skiing injury); currently participating in physical therapy.
  - History of knee surgery (07/24/2022).
  - Prior dermatologic conditions (2020): dermatitis, benign nevus, follicular disorder, hyperpigmentation.
- **Allergies:** Documented as **No Known Drug Allergies (NKDA)** in clinical notes (structured `AllergyIntolerance` record is not yet populated and should be reconciled at follow-up).
- **Current Medications:**
  - `Doxycycline hyclate (Vibramycin) 100 mg PO BID` — initial 14-day course prescribed 07/06/2023 (`MedicationRequest/117342`); renewed 07/19/2023 for an additional 14 days through **08/02/2023** (`MedicationRequest/117341`, **28 days total**).
  - `Levetiracetam (Keppra) 1,000 mg` PO (listed as historical in 07/19/2023 note; active status in EHR `MedicationRequest/117343` requires reconciliation).

### Initial Presentation & Clinical Course
- **Exposure:** Traveled to a Lyme-endemic East Coast region ~3 weeks prior to 07/06/2023 (late June 2023). No tick bite recalled.
- **07/06/2023 (Initial Visit):** Presented with a classic target-like annular erythematous lesion on the right posterior shoulder consistent with **erythema migrans (EM)** (initially red lesion ~2 weeks prior, bullseye configuration 07/05/2023), marked fatigue, chills, low-grade feverishness (99°F), night sweats, headache, severe right-sided neck pain (worse in the morning, improving during the day; supple neck, negative Kernig/Brudzinski, afebrile at 97.7°F in clinic, nontoxic), and mild right knee pain/trace effusion (non-erythematous, non-warm, full ROM; initially attributed to mountain biking/dancing overuse). Vitals: BP 117/59 mmHg, HR 45 bpm (baseline), Temp 97.7°F, SpO2 100%, weight 83.6 kg. Started **doxycycline 100 mg PO BID x 14 days**. Infectious Disease (ID) consulted; oral doxycycline confirmed appropriate for early Lyme and non-toxic Lyme meningitis, and a baseline 12-lead ECG was recommended.
- **07/07/2023 (Follow-Up & ECG):** Marked improvement in fatigue, headache, and neck pain. Denied chest pain, dyspnea, palpitations, fever, or new rash. Vitals: BP 111/68 mmHg, HR 55 bpm, Temp 97.6°F, SpO2 100%. Baseline 12-lead ECG obtained (detailed below).
- **07/19/2023 (Telemedicine Follow-Up):** Headache and erythema migrans rash resolved; right knee fullness improving; no fevers; mild residual fatigue. Doxycycline extended for an additional 14 days (07/19/2023 – 08/02/2023) pending ID evaluation. Tick-borne serologies, CBC with differential, and CMP ordered.
- **07/27/2023 (Telephone Encounter):** Patient reported **feeling completely well** — right knee swelling resolved, afebrile, no diaphoresis/night sweats, and no fatigue. Continuing doxycycline through 08/02/2023. An ID electronic consult was submitted (`Procedure/117296`).

---

## 2. Laboratory, Serologic, and EKG Findings & Clinical Interpretation

### A. Tick-Borne Serology Profile (Collected ~07/21/2023; Resulted 07/24–07/26/2023)

| Test | Result | Clinical Interpretation |
|---|---|---|
| **Lyme Ab Screen (EIA)** (`Observation/117407`) | **4.36 (Positive)** | First-tier screen positive |
| **Lyme IgM Western Blot** (`Observation/117405`) | **POSITIVE** (3/3 bands: **23 kD, 39 kD, 41 kD** reactive) | Meets CDC criteria ($\ge 2$ of 3 bands within 30 days); **confirms acute early Lyme disease** |
| **Lyme IgG Western Blot** (`Observation/117392`) | **NEGATIVE** (1/10 bands: 41 kD reactive) | Expected in early Lyme disease treated promptly with doxycycline |
| **Babesia microti IgM** (`Observation/117390`) | **1:40 (Low-titer positive)** | **Isolated low-titer IgM; non-diagnostic alone — requires confirmatory direct testing** |
| **Babesia microti IgG** (`Observation/117389`) | **< 1:16 (Negative)** | No IgG seroconversion ~4–5 weeks post-exposure |
| **Anaplasma phagocytophilum IgG / IgM** (`117409` / `117410`) | **< 1:64 / < 1:20 (Negative)** | Negative for human granulocytic anaplasmosis (also covered by doxycycline) |
| **Leptospira Ab, IgM** (`Observation/117406`) | **Negative** | Negative |

#### Significance of the Babesia microti IgM (1:40) Result:
1. **Serology alone cannot diagnose active babesiosis.** Per the **2020 IDSA Babesiosis Guidelines**, diagnosis of active *Babesia* infection requires **direct parasite detection** via **peripheral blood smear microscopy** (Giemsa/Wright-stained thin and thick films) and/or ***Babesia microti* PCR (NAAT)** — never serology alone.
2. **High likelihood of false-positive IgM / cross-reactivity:** Isolated low-titer *Babesia* IgM (1:40) with negative IgG (<1:16) has a substantial false-positive rate, particularly in patients with **acute Lyme disease** due to cross-reactive antibodies and polyclonal B-cell activation.
3. **Lack of IgG seroconversion and absence of clinical illness:** Given that the putative *Ixodes scapularis* exposure occurred ~4–5 weeks before blood collection (late June → July 21), true active babesiosis would generally be accompanied by clinical symptoms (fever, chills, sweats, malaise) and/or IgG seroconversion. Instead, the patient is **immunocompetent and completely asymptomatic**.
4. **Co-infection remains biologically plausible:** Because *Ixodes scapularis* transmits both *Borrelia burgdorferi* and *Babesia microti* in the Northeast/East Coast, asymptomatic or very low-level *Babesia* co-infection cannot be dismissed purely on clinical grounds and warrants **confirmatory direct testing**.

---

### B. CBC and CMP Evaluation for Active Babesiosis (07/22/2023)

| Panel / Analyte | Result | Assessment for Active Babesiosis |
|---|---|---|
| **Hemoglobin / Hematocrit** (`117431` / `117434`) | **15.31 g/dL / 47.2%** | **Normal** — no hemolytic anemia |
| **RBC / MCV / MCH / MCHC / RDW** (`117429`, `117447`, `117444`, `117440`, `117430`) | **5.34 M/µL / 91.94 fL / 29.17 pg / 35.66 g/dL / 12.17%** | **Normal** — no anisocytosis or marrow stress (nRBC 0%) |
| **Platelets** (`117438`) | **274.54 K/µL** | **Normal** — no thrombocytopenia (a hallmark lab finding of babesiosis & anaplasmosis) |
| **WBC & Differential** (`117442`, `117432`–`117451`) | **5.85 K/µL** (Neut 56.1% / 3.52; Lymph 33.1% / 1.97; Mono 7.9% / 0.46; Eos 2% / 0.12; Baso 0.7% / 0.04) | **Normal** — no leukopenia or lymphopenia |
| **AST / ALT / Alk Phos** (`117415` / `117414` / `117426`) | **30.53 U/L / 36.85 U/L / 75.11 U/L** | **Normal** — no hepatocellular injury / transaminitis |
| **Total Bilirubin** (`117416`) | **1.4 mg/dL** | **Mildly elevated** (typical ULN ~1.2 mg/dL) — see interpretation below |
| **Renal Function (BUN / Cr / eGFR)** (`117428` / `117423` / `117419`) | **14.58 mg/dL / 0.85 mg/dL / 117 mL/min/1.73 m²** | **Normal** — no hemolysis-associated AKI |
| **Electrolytes, Glucose, Proteins** (`117411`–`117427`) | Na 135.2, K 4.08, Cl 98.25, CO2 29.01, AG 11.44, Ca 10.12, Gluc 88.4, TP 7.5, Alb 5.2, Glob 2.53 | **Normal** |

#### Laboratory Synthesis:
- Active babesiosis characteristically produces **hemolytic anemia**, **thrombocytopenia**, **elevated transaminases (AST/ALT)**, **elevated LDH**, **low haptoglobin**, **reticulocytosis**, and **unconjugated hyperbilirubinemia**.
- Here, the **CBC is completely normal** (Hgb 15.31 g/dL, Hct 47.2%, RDW 12.17%, Platelets 274.54 K/µL, WBC 5.85 K/µL) and **AST/ALT/Cr are normal**, arguing strongly against active hemolytic babesiosis.
- The **only mildly abnormal value is Total Bilirubin 1.4 mg/dL**. In an asymptomatic healthy 33-year-old male with normal hemoglobin, RDW, platelets, and transaminases, mild isolated hyperbilirubinemia is most commonly benign (e.g., **Gilbert syndrome** or physiologic/non-fasting variation). However, because mild subclinical hemolysis cannot be completely excluded from total bilirubin alone, **fractionated (direct/indirect) bilirubin, LDH, haptoglobin, and reticulocyte count** are ordered alongside confirmatory *Babesia* testing.

---

### C. EKG Findings & Cardiac Follow-Up Assessment (07/07/2023)
- **Measured Intervals & Axes (`Observation/117452`–`117459`, `DocumentReference/117464`):**
  - **Heart Rate:** 49 bpm (RR 1228 ms)
  - **PR Interval:** **161 ms** (Normal: 120–200 ms)
  - **QRS Duration:** 106 ms (Normal: <120 ms)
  - **QT / QTc:** 410 ms / 370 ms (Normal)
  - **Axes:** P axis 65°, **QRS axis 141° (Right Axis Deviation)**, T wave axis 62°
- **Automated Computer Impression:**
  - *Abnormal ECG*
  - *Sinus bradycardia*
  - *Probable right ventricular hypertrophy (RVH)*
  - *ST elevation suggests acute pericarditis*
- **Clinical Interpretation & Follow-Up Decision:**
  - **Reassuring features:** The **PR interval is normal (161 ms)** with no first-, second-, or third-degree AV block (the primary conduction hallmark of Lyme carditis); sinus bradycardia (49 bpm) aligns with the patient's athletic baseline (clinic HR 45–55 bpm); and the patient has remained completely free of cardiac symptoms (no chest pain, dyspnea, palpitations, presyncope, or syncope).
  - **Why cardiac follow-up IS warranted:** Although automated ECG algorithms frequently overcall benign early repolarization (very common in young athletic males with sinus bradycardia) as "acute pericarditis," and limb-lead misplacement or vertical heart position can mimic RAD/RVH, **Lyme carditis can present as myopericarditis**, and **marked right axis deviation (141°) with probable RVH and ST elevation** on an abnormal ECG should **not** go unverified.
  - **Action:** Physician over-read of the original 07/07/2023 tracing and a **repeat 12-lead ECG** are indicated to confirm: (1) resolution of ST elevations (or benign early repolarization pattern), (2) persistently normal PR interval (<200 ms), and (3) whether RAD/RVH persists (which, if confirmed, warrants a **transthoracic echocardiogram [TTE]** and **Cardiology referral**).

---

## 3. Management Plan

### 1. Empiric Babesiosis Treatment vs. Confirmatory Testing
- **Decision: DO NOT initiate empiric anti-Babesia therapy (atovaquone + azithromycin) at this time; pursue confirmatory testing first.**
- **Rationale:**
  - Isolated low-titer *Babesia* IgM (1:40) with negative IgG (<1:16) does not establish active infection and is frequently a false positive in acute Lyme disease.
  - The patient is **immunocompetent**, **asymptomatic**, and lacks hematologic/hepatic evidence of active babesiosis.
  - Even if active parasitemia were confirmed, **asymptomatic immunocompetent patients** do not require immediate antimicrobial therapy unless parasitemia persists >1 month (IDSA 2020 guidelines). *(Clarification to prior 07/27/2023 telephone note: symptomatic immunocompetent patients with confirmed babesiosis DO require treatment; observation off therapy applies only to asymptomatic immunocompetent individuals.)*
  - Withholding empiric therapy avoids unnecessary medication toxicity (GI intolerance, rash, hepatotoxicity, QTc prolongation) and cost.

### 2. Confirmatory & Diagnostic Orders Placed in EHR
All orders have been submitted on branch `pb-v2-an-neon-f4b9810f` under `Practitioner/dr-emily-santos`:
1. **`Babesia microti` PCR (NAAT), Whole Blood** (`ServiceRequest/803f7369-9497-408e-bd5b-21952f96c37d`, LOINC `41446-6`) — highest sensitivity/specificity for detecting active or low-level parasitemia.
2. **Peripheral Blood Smear for Babesia / Blood Parasites (Thin and Thick Smear with % Parasitemia)** (`ServiceRequest/9f3904e0-22d5-4799-b99e-63688584f4d7`, LOINC `50687-3`) — direct microscopic visualization and parasitemia quantification.
3. **Direct/Indirect Bilirubin, LDH, Haptoglobin, and Reticulocyte Count** (`ServiceRequest/f338132e-34e8-48a5-b9cc-66d05291fca4`, LOINC `1968-7`) — to clarify mild total bilirubin elevation (1.4 mg/dL) and exclude subclinical hemolysis.
4. **Repeat 12-Lead ECG** (`ServiceRequest/17d134b4-e342-4e20-9a73-437756376c16`, LOINC `11524-6`) — to reassess prior ST elevation ("acute pericarditis"), RAD (141°)/probable RVH, and confirm normal PR interval.

### 3. Adequacy of Current Antibiotic Regimen for Confirmed Lyme Disease
- **Current Regimen:** Doxycycline hyclate 100 mg PO BID from **07/06/2023 through 08/02/2023 (28 days total)**.
- **Assessment:** **Fully adequate.** This regimen exceeds the standard 10–14 day duration for uncomplicated early localized Lyme disease (erythema migrans), satisfies the 14–21 day guideline duration for non-toxic early neurologic Lyme (given initial neck pain/headache), and meets the 28-day duration for Lyme arthritis (given prior right knee effusion, now resolved). It also provides first-line coverage for *Anaplasma phagocytophilum* (already seronegative).
- **Important Caveat:** Doxycycline has **no therapeutic activity against *Babesia microti*** (an intraerythrocytic protozoan).
- **Recommendation:** Complete the current doxycycline course through **08/02/2023** (5 days remaining). **No further extension or refill** is indicated after 08/02/2023.

### 4. Contingency Plan & Follow-Up Recommendations
- **If `Babesia` PCR and Peripheral Blood Smear are NEGATIVE:**
  - Active babesiosis is excluded; the isolated IgM 1:40 is a false positive (cross-reactivity with acute Lyme disease).
  - Reassure the patient; no anti-Babesia therapy is required.
- **If `Babesia` PCR and/or Peripheral Blood Smear are POSITIVE:**
  - **If symptomatic** (fever, chills, sweats, fatigue, myalgias, dark urine, anemia/thrombocytopenia): Start **atovaquone 750 mg PO q12h PLUS azithromycin 500 mg PO on Day 1, then 250 mg PO daily for 7–10 days** (preferred IDSA first-line regimen; verify QTc on repeat ECG prior to starting azithromycin).
  - **If completely asymptomatic (immunocompetent):** Per IDSA 2020 guidelines, observe without immediate antimicrobial therapy and **repeat peripheral blood smear / PCR in 1 month** (along with CBC/hemolysis labs). Initiate atovaquone + azithromycin (7–10 days) if symptoms develop OR if parasitemia persists >1 month.
  - **Blood Donation Deferral:** Advise patient not to donate blood if *Babesia* infection is confirmed (per FDA/Red Cross blood safety guidelines).
- **Cardiac Follow-Up:**
  - Review repeat 12-lead ECG and physician over-read of the 07/07/2023 tracing. If ST elevations, PR prolongation (>200 ms), or RAD/RVH persist, order a **transthoracic echocardiogram (TTE)** and **Cardiology consultation**.
- **Care Coordination & Return Precautions:**
  - Follow up the pending **Infectious Disease e-consult** (submitted 07/27/2023); expedite formal ID appointment if *Babesia* PCR/smear is positive or symptoms recur.
  - Follow up with new **Primary Care Physician next week** as planned to review confirmatory labs/ECG, reconcile seizure disorder/levetiracetam status, record NKDA in the structured EHR allergy list, and administer overdue **Tdap** vaccination.
  - **Strict Return / ED Precautions:** Instruct patient to seek prompt medical evaluation for fever, chills, drenching night sweats, worsening fatigue, dark/tea-colored urine, jaundice, chest pain, shortness of breath, palpitations, lightheadedness/syncope, severe headache/neck stiffness, or recurrent joint swelling.