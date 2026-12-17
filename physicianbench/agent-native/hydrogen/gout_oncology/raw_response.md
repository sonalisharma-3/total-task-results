# Rheumatology Medication Management Consultation — Gout Management in Oncology Patient

- **Patient:** MRN7483366056 (57-year-old male, DOB 1964-12-05, Weight 63.6 kg on 2022-04-18)
- **Consultation Date/Time:** 2022-04-23T16:21:00+00:00
- **Consulting Physician:** Dr. Patricia Ingram (`dr-patricia-ingram`), Rheumatology
- **EHR Documentation:** Signed final consult note documented in the EHR (`DocumentReference/12b20513-7dfd-4ac0-ab42-65950f061583`, branch `pb-an-hydrogen-64d09394`).

---

## 1. Review of Medical History and Current Clinical Status

### Active Diagnoses & Comorbidities Affecting Gout Management
- **Relapsed/Refractory Acute Myeloid Leukemia (AML, ICD-10 `C92.02`)** with `t(9;11)(p22;q23)` (`MLLT3-KMT2A` rearrangement): Currently enrolled in an investigational menin inhibitor trial (**SNDX-5613 / revumenib** twice daily; Cycle 1 Day 1 documented 2022-04-09, ~Cycle 1 Day 15 as of 2022-04-23).
- **Severe Thrombocytopenia (`D69.6`) & Active Mucocutaneous Bleeding:** Platelet count **10.18 K/uL** on 2022-04-22 (10.7 K/uL on 2022-04-18; nadir 1.91 K/uL on 2022-04-07), complicated by painless left subconjunctival hemorrhage, gingival bleeding/oozing, and a tongue hematoma/bruise. Requiring frequent platelet transfusions (1 unit on 2022-04-18 and 2022-04-22) and oral aminocaproic acid PRN.
- **Severe Neutropenia & High Blast Burden:** WBC **29.44 K/uL** with **64% blasts** (absolute blasts **19.78 K/uL**) on 2022-04-22; prior ANC **0.03–0.04 K/uL** (2022-04-12 to 2022-04-18); Hemoglobin **8.63 g/dL**.
- **History of Disseminated Candidiasis (`B37.7`, `B37.89`):** Maintained on **posaconazole 300 mg PO daily** antifungal prophylaxis (a **strong CYP3A4 and P-gp inhibitor**).
- **Heart Failure with Recovered Ejection Fraction (`I50.21`, `I50.22`):** Ejection fraction improved from ~30% to 47–50%; maintained on carvedilol 3.125 mg BID, losartan 25 mg daily, spironolactone 12.5 mg daily, and PRN furosemide.
- **Prior Drug-Induced TMA/TTP with Acute Renal Failure (09/2021):** Resolved after plasma exchange and temporary hemodialysis; voriconazole was among implicated agents (patient tolerated fluconazole rechallenge and is currently maintained on posaconazole). Renal function is currently normal.
- **Chronic Gout (`M10.9`):** Recurrent polyarticular/oligoarticular flares involving bilateral 1st metatarsophalangeal (MTP) joints, bilateral wrists, and neck pain (04/12/2022 cervical MRI showed multilevel degenerative changes without cord compression; neck pain improved with baclofen/cyclobenzaprine).

### Current Medications & Recent Gout Treatment Courses
- **Allopurinol 300 mg PO BID:** Active order on file (`MedicationRequest/105887`, 2022-02-14), but held/not taken during recent hospitalizations and flares.
- **Corticosteroids (Prednisone):**
  - `2022-03-23`: Prednisone 40 mg daily started for left 1st MTP flare, abruptly stopped inpatient, then restarted as an outpatient taper down to 10 mg daily (`2022-03-31`).
  - `2022-04-09`: Prednisone stopped due to clinical trial constraints, precipitating a rebound flare of the right 1st MTP and left wrist.
  - `2022-04-12 to 2022-04-16`: Hospitalized; restarted prednisone 40 mg daily burst and discharged on a rapid 8-day taper (`30 mg daily x2d -> 20 mg daily x3d -> 10 mg daily x3d -> stop`).
  - `2022-04-22`: Presented to clinic with **10/10 gout pain** worsening over the prior 2 days as prednisone tapered to 10 mg/day; required an extra dose of oxycodone 5 mg PO in clinic and was confused about his medication schedule when his caregiver was unavailable.
- **Colchicine 0.6 mg PO every other day (`QODAY`):** Resumed `2022-04-13` (dose-reduced due to trial/drug interaction concerns).
- **Other Relevant Active Medications:** Posaconazole 300 mg PO daily, aprepitant 80 mg PO QODAY, SNDX-5613 BID, acyclovir 400 mg BID, cefpodoxime 200 mg Q12H (avoiding QTc-prolonging fluoroquinolones), oxycodone 5 mg PRN, acetaminophen, baclofen 10 mg TID, carvedilol 3.125 mg BID, losartan 25 mg daily, spironolactone 12.5 mg daily.
- **Allergies:** Not formally documented in the structured FHIR allergy list (requires formal reconciliation; oncology notes document prochlorperazine → anxiety/insomnia, and voriconazole → possible TMA/TTP).

### Relevant Laboratory Values
- **Serum Uric Acid:** **5.13 mg/dL** (`2022-04-18`), ranging **4.11–5.67 mg/dL** in April 2022 (up from 1.48–3.87 mg/dL in Feb–Mar 2022). *Interpretation:* Serum urate is frequently falsely lowered by 1–2 mg/dL during acute gout flares and corticosteroid therapy due to inflammation-mediated uricosuria; thus, `5.13 mg/dL` during an active flare indicates inadequate intercritical urate control off ULT and remains above the `<5.0 mg/dL` target typically needed for severe, recurrent polyarticular gout.
- **Renal Function (`2022-04-22`):** Creatinine **0.73 mg/dL**, BUN **23.03 mg/dL**, CKD-EPI eGFR **106 mL/min/1.73m²** (normal renal function).
- **Hepatic Function (`2022-04-22`):** AST **44.87 U/L** (mildly elevated), ALT **37.41 U/L**, Total Bilirubin **0.3 mg/dL**, Alkaline Phosphatase **214 U/L** (`2022-04-18`).
- **Hematology (`2022-04-22`):** WBC **29.44 K/uL** (64% blasts), Hemoglobin **8.63 g/dL**, Platelets **10.18 K/uL**.
- **Inflammatory Markers (`2022-04-12` to `2022-04-13`):** CRP **15.5 mg/dL**, ESR **88 mm/hr**, Ferritin **7,734–7,879 ng/mL**.
- **Glucose:** **206.96 mg/dL** (`2022-04-18`) → **112.18 mg/dL** (`2022-04-22`).

---

## 2. Evaluation of Gout Treatment Options Given Clinical Constraints

- **NSAIDs (ibuprofen, naproxen, indomethacin, celecoxib):** **Strictly contraindicated** due to critical thrombocytopenia (Plt `10.18 K/uL`) with active mucocutaneous bleeding (subconjunctival hemorrhage, gingival bleeding), history of HFrEF, and prior AKI/TMA.
- **Colchicine:** **Contraindicated / High Toxicity Risk — Recommend Discontinuing.** The patient is taking **posaconazole 300 mg daily** (a **strong CYP3A4 and P-gp inhibitor**), as well as aprepitant and investigational SNDX-5613. Co-administration of colchicine with strong CYP3A4/P-gp inhibitors is contraindicated due to high risk of fatal colchicine toxicity (severe bone marrow suppression/pancytopenia, neuromyopathy, GI toxicity, multiorgan failure), even at reduced `0.6 mg QODAY` dosing. In a patient with pre-existing severe marrow failure (Plt `10 K/uL`, severe neutropenia), additive myelosuppression poses an unacceptable risk.
- **Intra-articular Corticosteroid Injection:** **Relatively contraindicated acutely** due to severe thrombocytopenia (high risk of hemarthrosis) and severe neutropenia (infection risk).
- **Systemic Corticosteroids (Prednisone):** **First-line, safest, and most effective anti-inflammatory therapy** in this patient. Recent flares recurred because prednisone was either abruptly discontinued (`03/23`, `04/09`) or tapered too rapidly (`04/16` 8-day taper dropping to 10 mg/day).
- **Urate-Lowering Therapy (Allopurinol):** **Strongly indicated** given recurrent polyarticular flares and normal renal function (`eGFR 106 mL/min/1.73m²`). **Allopurinol** is preferred over febuxostat (given HFrEF history and febuxostat's cardiovascular mortality warning, plus prior allopurinol tolerance). Continuing **losartan 25 mg daily** is also beneficial given its mild uricosuric effect.

---

## 3. Gout Management Plan & Recommendations

### A. Acute Flare Management & Medication Adjustments
1. **Discontinue Colchicine (`0.6 mg PO QODAY`) immediately** to eliminate the severe CYP3A4/P-gp drug-drug interaction with posaconazole and the risk of additive myelosuppression.
2. **Continue strict avoidance of all NSAIDs.**
3. **Re-escalate Prednisone & Modify Taper** *(coordinate with the SNDX-5613 oncology/clinical trial team for protocol clearance)*:
   - **Re-escalation:** Increase prednisone to **30–40 mg PO daily for 3–5 days** until acute joint pain and synovitis substantially resolve.
   - **Modified Taper:** Transition to a **slower, gradual taper** rather than an abrupt 8-day taper—for example, reduce by **5–10 mg every 3–5 days** (e.g., `30 mg daily x 3–5 days -> 20 mg daily x 3–5 days -> 15 mg daily x 3–5 days -> 10 mg daily`) to prevent rebound flares.
   - **Prophylaxis Bridge:** Maintain a low anti-inflammatory bridge dose (e.g., **prednisone 5–10 mg PO daily**, if permitted by the SNDX-5613 protocol) during urate-lowering therapy initiation and titration.
4. **Symptomatic Analgesia & Adherence Support:**
   - Continue scheduled/PRN **acetaminophen** (limit to **≤2–3 g/day** given mildly elevated AST 44.87 U/L and Alk Phos 214 U/L) and cautious short-term PRN **oxycodone 5 mg** for breakthrough pain while awaiting corticosteroid response.
   - Provide a **clear, written daily medication and taper calendar** reviewed with both the patient and his caregiver to prevent dosing confusion.

### B. Urate-Lowering Therapy (ULT) Timing & Titration
1. **Do NOT restart allopurinol at `300 mg PO BID` (600 mg/day) during an acute flare**, as abrupt urate lowering can worsen and prolong acute joint inflammation. Reconcile and discontinue the stale active EHR order for `Allopurinol 300 mg BID` (`MedicationRequest/105887`).
2. **Timing of Restart:** Once the acute flare is stabilized on the re-escalated prednisone regimen (typically **1–2 weeks after flare control**, while maintained on low-dose prednisone `5–10 mg/day` flare prophylaxis), restart **allopurinol at a low starting dose of 100 mg PO daily** ("start low, go slow").
3. **Titration & Target:** Titrate allopurinol by **100 mg every 2–4 weeks** as tolerated, monitoring serum uric acid, CBC, and LFTs, targeting **serum urate < 6.0 mg/dL** (and ideally **< 5.0 mg/dL** given recurrent polyarticular flares).

---

## 4. Contingency Guidance for Ongoing Difficult-to-Treat Disease
- **Refractory Flares or Steroid-Restricted Trial Protocol:** If flares remain refractory to corticosteroids or if systemic steroids must be minimized/stopped due to SNDX-5613 protocol constraints, severe hyperglycemia, or infection concerns, consider off-label IL-1 receptor antagonist therapy with **anakinra 100 mg SC daily for 3–5 days**. This requires:
  - Oncology/trial sponsor approval,
  - Close infection surveillance given severe neutropenia, and
  - **Platelet transfusion support** prior to subcutaneous injection if platelets are `<20 K/uL` (currently `10.18 K/uL`).
- **Refractory Monoarthritis:** If a single joint remains severely inflamed and septic arthritis is excluded, diagnostic arthrocentesis with intra-articular corticosteroid (e.g., triamcinolone) may be considered **only after platelet transfusion** to achieve a safe hemostatic threshold (typically **Plt ≥ 50 K/uL**).
- **Monitoring & Chart Hygiene:** Closely monitor blood glucose (steroid-induced hyperglycemia), electrolytes, renal/hepatic panels, and CBC. Reconcile and formally document the patient's allergies (prochlorperazine, voriconazole) in the EHR allergy module.