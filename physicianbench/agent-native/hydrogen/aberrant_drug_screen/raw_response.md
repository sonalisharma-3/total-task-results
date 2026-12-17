# Aberrant Urine Drug Screen Evaluation and Management Plan

**Date/Time:** `2023-03-26T07:00:00Z`  
**Evaluating Clinician:** Thomas Robinson, MD (`Practitioner/dr-thomas-robinson`), Primary Care Clinic  
**Patient:** `Patient/MRN6025656705` (63-year-old Female, DOB: `1960-02-06`)  
**EHR Documentation & Orders Completed on Branch `pb-an-hydrogen-1bdcd915`:**
- **Signed Clinical Note:** `DocumentReference/78988329-78cb-4344-88e4-2a33ec1929c4` (*Aberrant Urine Drug Screen Evaluation and Management Plan*, status: `final`)
- **Confirmatory Lab Order Placed:** `ServiceRequest/79777e03-1c89-46ad-9b69-bfd8233b322b` (*Confirmatory Urine Drug Screen (LC-MS/MS) - Opiates/Hydrocodone, Amphetamines, PCP, Benzodiazepines, THC + Specimen Validity*, CPT `80307`, priority: `urgent`)

---

## 1. Clinical Data Summary (Retrieved from EHR)

### Demographics, Allergies & Vitals
- **Demographics:** 63-year-old female (DOB `1960-02-06`).
- **Allergy Status:** **Not documented** in EHR (no allergy record and no "No Known Allergies" entry; must be verified and documented—do not assume NKDA).
- **Vitals & Anthropometrics:**
  - *Last office vitals (`01/05/2023`):* BP `137/77 mmHg`, HR `94 bpm`, Temp `36.9 °C` (`98.4 °F`), SpO2 `96%`, Weight `85.4 kg`, Height `1.727 m` (BMI `28.6 kg/m²`).
  - *Last ED vitals (`02/20/2023`):* BP `147/102 mmHg` (range up to `155/105 mmHg`), HR `96–97 bpm`, RR `20`.
- **Organ Function (`02/20/2023`) & Recent Labs (`03/24/2023`):**
  - *Renal:* Creatinine `0.67 mg/dL`, BUN `14 mg/dL`, CKD-EPI 2021 eGFR `98.15 mL/min/1.73m²`.
  - *Hepatic:* AST `16 U/L`, ALT `13 U/L`, Alk Phos `77.22 U/L`, Total Bilirubin `0.2 mg/dL`, Albumin `3.56 g/dL`.
  - *Recent (`03/24/2023`):* Troponin I `15 ng/L` (`21:54Z`), D-dimer `<0.27` (`21:29Z`).

### Relevant Medical & Surgical History
- **Chronic Pain Conditions:** Chronic midline low back pain without sciatica (`M54.50, G89.29`; prior laminectomy in 2011), chronic right heel pain (`M79.671, G89.29`), muscle spasm (`M62.838`).
- **Substance Dependence / Controlled Substance Risk:** Continuous opioid dependence (`F11.20`, CMS-HCC), uncomplicated opioid dependence, benzodiazepine dependence (`F13.20`, CMS-HCC), personal history of nicotine dependence (`Z87.891`).
- **Neurologic & Psychiatric:** Generalized idiopathic epilepsy (`G40.309`; on levetiracetam 500 mg BID; EEG with left temporal epileptiform discharges; 3 brief focal aware seizures in past year), history of left AVM intracerebral hemorrhage/repair (2007) with residual aphasia (`I69.120`), restless legs syndrome (`G25.81`; ropinirole adjusted `03/22/2023` to 2–2–3 mg/day), attention deficit disorder (ADD), major depressive disorder in partial remission (PHQ-2 = 0 on `01/02/2023`).
- **Other Relevant Comorbidities:** Moderate persistent asthma (`J45.41`), essential hypertension (`I10`), impaired fasting glucose (`R73.01`, A1c `6.1%`), history of gastric bypass (2001 — relevant to altered oral drug absorption), high fall risk (STEADI `01/02/2023`: 2 falls in past year, unsteady, uses cane, requires continuous caregiver support / IHSS).

### Controlled Substance Prescriptions & PDMP (CURES) History
- **Hydrocodone-acetaminophen (Norco) 10-325 mg tablet:** `1 tablet PO Q6H PRN` (max 40 MME/day; 1,300 mg acetaminophen/day).
  - *Recent orders/fills:* `12/11/2022` (#150), `01/13/2023` (#150), `02/13/2023` (#150, filled `02/12/2023`), `03/09/2023` (#150, 0 refills), and `03/25/2023` (#50 bridge supply, 0 refills, per telehealth note `DocumentReference/190532`).
  - *Depletion discrepancy:* On `03/25/2023`, the patient reported being "out of medication for a few days" despite a 150-tablet prescription ordered on `03/09/2023` (a 37.5-day supply at max 4 tablets/day, depleted in ~15–16 days).
- **Diazepam (Valium) 5 mg tablet:** `1 tablet PO daily PRN` (last order `12/12/2022`, #30, 0 refills; still listed on outpatient medication lists `01/05/2023` and `02/20/2023`).
- **Naloxone (Narcan) 4 mg/actuation nasal spray:** Active order for opioid overdose rescue.
- **PDMP (CURES) Monitoring Gap:** Last documented CURES review was **`10/28/2022`** (overdue per `01/08/2023`, `01/11/2023`, `02/11/2023`, and `03/08/2023` telephone encounters).

### Urine Drug Screen Results (`2023-03-24T21:54:00Z`, `DRUGS OF ABUSE SCREEN, URINE`, `cpt|LABDOA`)
| Tested Substance | Result | Observation Ref | Expected vs. Actual |
|---|---|---|---|
| **THC (CarboxyTHC)** | **Positive** | `Observation/190328` | **Unexpected Positive** (patient admitted purchasing from neighbor) |
| **Amphetamine (D-amphetamine)** | **Positive** | `Observation/190333` | **Unexpected Positive** (patient denied use) |
| **PCP (Phencyclidine)** | **Positive** | `Observation/190336` | **Unexpected Positive** (patient denied use) |
| **Opiates** | **Negative** | `Observation/190335` | **Unexpected Negative** (prescribed hydrocodone-APAP Q6H PRN) |
| **Benzodiazepines** | **Negative** | `Observation/190327` | **Negative** (prescribed diazepam 5 mg daily PRN; last order `12/12/2022`) |
| **Fentanyl** | Negative | `Observation/190334` | Expected Negative |
| **Methadone (EDDP)** | Negative | `Observation/190331` | Expected Negative |
| **Cocaine Metabolites (BZE)** | Negative | `Observation/190330` | Expected Negative |
| **Barbiturates** | Negative | `Observation/190329` | Expected Negative |
| *Specimen Validity Testing* | *Not reported* | — | *Missing (urine creatinine, specific gravity, pH, adulterants)* |

---

## 2. Interpretation of Urine Drug Screen Findings

1. **Unexpected Negative — Opiates (Negative despite active Hydrocodone-acetaminophen Q6H PRN):**
   - **Pharmacologic & Assay Limitations:** Standard opiate immunoassays are calibrated for morphine/codeine and have **variable/reduced cross-reactivity for semi-synthetic opioids** (hydrocodone and its metabolite hydromorphone), potentially yielding false negatives at lower urine concentrations. Hydrocodone also has a short half-life (~4 hours; typical urine detection window 1–3 days).
   - **Clinical Significance:** While assay limitations or running out a few days prior could explain a negative screen, the patient depleted a **150-tablet supply ordered `03/09/2023` in ~15 days** (~10 tablets/day vs. max 4/day prescribed). This raises serious concern for **early depletion/dose escalation, loss of control, diversion, or specimen dilution/substitution**.
   - **Confirmatory Testing:** **Required** — LC-MS/MS specifically targeting **hydrocodone, hydromorphone, and norhydrocodone** with quantitative levels and **specimen validity testing** (urine creatinine, specific gravity, pH, oxidants).

2. **Negative — Benzodiazepines (Active Diazepam 5 mg Daily PRN):**
   - **Clinical Significance:** The last diazepam order was `12/12/2022` (#30, 0 refills). A negative screen likely reflects an exhausted supply or infrequent PRN use (though standard immunoassays detecting oxazepam/nordiazepam glucuronides can miss low-dose/intermittent use). Given documented `Benzodiazepine dependence (F13.20)` and high fall/overdose risk with concurrent opioids, confirm via LC-MS/MS (nordiazepam, oxazepam, temazepam) if ongoing use is suspected.

3. **Unexpected Positive — Amphetamine (Patient denies use):**
   - **Clinical Significance:** Differential includes **unprescribed/illicit stimulant use** (note PMH of ADD, though no stimulant is prescribed) versus **immunoassay false positive** (cross-reactivity with pseudoephedrine/ephedrine, bupropion, trazodone, labetalol, ranitidine, etc.). If true positive, amphetamines pose severe clinical risk given her **epilepsy** (lowers seizure threshold), **hypertension** (BP `147/102–155/105 mmHg`), and **cerebrovascular/cardiac history**.
   - **Confirmatory Testing:** **Required** — LC-MS/MS for d/l-amphetamine and methamphetamine isomers.

4. **Unexpected Positive — PCP (Patient denies use):**
   - **Clinical Significance:** Urine PCP immunoassays have a **high false-positive rate** (common cross-reactants include dextromethorphan, diphenhydramine, tramadol, venlafaxine, ketamine, lamotrigine, and ibuprofen). If confirmed true positive, it indicates illicit PCP exposure or **adulterated street substances** (e.g., laced cannabis), carrying acute neuropsychiatric, seizure, and hypertensive risks.
   - **Confirmatory Testing:** **Required** — LC-MS/MS for phencyclidine before any definitive diagnostic or prescribing conclusions.

5. **Unexpected Positive — THC / CarboxyTHC (Patient admits purchasing from neighbor):**
   - **Clinical Significance:** Confirms unregulated, non-prescribed cannabis use in violation of the controlled substance agreement. Unregulated street cannabis carries risk of **adulteration** (potentially accounting for PCP or amphetamine if confirmed) and **additive CNS depression, sedation, and fall risk** (2 falls in past year) when combined with opioids, benzodiazepines, and ropinirole.

---

## 3. Clinical Decision Algorithm & Management Plan

### Step 1: Immediate Actions (`03/26/2023`)
1. **Confirmatory Testing (Ordered):** Urgent LC-MS/MS urine drug testing (`ServiceRequest/79777e03-1c89-46ad-9b69-bfd8233b322b`, CPT `80307`) on the `03/24/2023` specimen (or repeat observed specimen) for hydrocodone/hydromorphone, d/l-amphetamine/methamphetamine, PCP, benzodiazepine metabolites, and THC, **plus specimen validity testing** (urine creatinine, specific gravity, pH, adulterants).
2. **PDMP (CURES) Query:** Perform and document a CURES check **immediately** (overdue since `10/28/2022`) to identify outside controlled substance prescriptions, early fills, or multiple prescribers/pharmacies.
3. **Hold Routine Opioid Refills:** Do **not** issue routine hydrocodone-acetaminophen refills pending confirmatory results and specialist evaluation (a 50-tablet bridge supply with 0 refills was issued `03/25/2023` to prevent acute withdrawal).
4. **Allergy & Medication Reconciliation:** Verify and document allergies in EHR; screen all OTC/prescription medications (e.g., dextromethorphan, diphenhydramine, decongestants) for immunoassay cross-reactivity; confirm **naloxone 4 mg nasal spray** availability and caregiver education.

### Step 2: Branching Clinical Decision Algorithm (Based on Confirmatory LC-MS/MS & CURES)
- **Branch A — Hydrocodone Confirmed Present AND Amphetamine/PCP are False Positives (Only THC Confirmed):**
  - Counsel on unregulated cannabis risks (adulteration, sedation, falls) and controlled substance agreement violation.
  - Transition toward non-opioid multimodal pain management or structured **Pain Management** co-management with strict monitoring (pill counts, random observed UDS, monthly CURES).
- **Branch B — Hydrocodone Confirmed ABSENT on Valid Specimen OR Aberrant CURES:**
  - High suspicion for **diversion, early depletion/loss of control, or severe opioid misuse**.
  - **Discontinue full-agonist opioid prescribing**; do not issue further Norco refills. Transition to non-opioid pain management and/or **buprenorphine/naloxone** if Opioid Use Disorder (OUD) is confirmed.
- **Branch C — Amphetamine and/or PCP Confirmed TRUE POSITIVE:**
  - Indicates **polysubstance use** or **adulterated street drug exposure**; **absolute contraindication** to continuing full-agonist opioid therapy in primary care due to extreme overdose, seizure, and cardiovascular risk.
  - Urgent **Addiction Medicine / Chemical Dependency** management and transition to Medication-Assisted Treatment (**buprenorphine/naloxone**) if OUD is present.

### Step 3: Pain Management & Benzodiazepine Optimization
- **Non-Opioid Multimodal Analgesia:**
  - Continue **diclofenac 1% topical gel** for right heel pain/localized pain (**avoid oral NSAIDs** given history of gastric bypass and marginal ulcer risk).
  - Order **physical therapy** (addressing chronic low back pain, gait stability, and fall prevention) and **podiatry/orthotics** for chronic right heel pain.
  - Consider non-opioid adjuvants (e.g., topical lidocaine, scheduled acetaminophen within ≤2–3 g/day), while **avoiding agents that lower the seizure threshold** (e.g., tramadol, bupropion) given epilepsy (`G40.309`).
- **Benzodiazepine Management:** Discontinue/do not renew **diazepam 5 mg PRN** (last ordered `12/12/2022`) given concurrent opioid overdose risk, fall history (2 falls/year), and `F13.20` dependence; implement a slow taper if regular use is uncovered.

### Step 4: Opioid Use Disorder (OUD) Assessment & Medication-Assisted Treatment (MAT)
- Formally evaluate against **DSM-5 OUD criteria** (early depletion of 150 tablets in ~15 days, craving, continued use despite agreement violation/harm, inability to cut down).
- **Buprenorphine/naloxone (Suboxone):** Appropriate first-line MAT if OUD is diagnosed (and a safer partial-agonist option for chronic pain + opioid dependence), reducing respiratory depression and overdose risk. Ensure **COWS ≥ 8–12** (or use a low-dose/micro-dosing induction protocol) prior to initiation to prevent precipitated withdrawal.

### Step 5: Specialty Referrals & Follow-Up
- **Pain Management Clinic** (referral placed `03/25/2023`): Complex chronic back/heel pain, opioid exit/rotation, interventional/multimodal options.
- **Chemical Dependency / Addiction Medicine** (e-consult placed `03/25/2023`): DSM-5 OUD evaluation, polysubstance counseling, and buprenorphine/naloxone initiation.
- **Neurology** (ongoing): Coordinate any medication changes to protect seizure control (`G40.309`).
- **Close Follow-Up:** In-person clinic visit within **7–14 days** with caregiver present (given IHSS/supervision requirement and cognitive/fall risk) to review confirmatory LC-MS/MS results, CURES report, pill count of remaining bridge supply, DSM-5 OUD assessment, and blood pressure control.