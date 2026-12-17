# Rheumatology Medication Management Consultation: Gout Management in Oncology Patient

- **Date/Time:** 2022-04-23T16:21:00+00:00
- **Consulting Physician:** Dr. Patricia Ingram, MD — Rheumatology (`Practitioner/dr-patricia-ingram`)
- **Patient:** `MRN7483366056` (57-year-old male; DOB 1964-12-05; Weight 63.6 kg on 2022-04-18; ECOG 2)
- **EHR Documentation:** Signed and finalized as `DocumentReference/83167144-beab-46a4-90fe-7e1c10cdc27a` (version 2, `docStatus: final`) on branch `pb-an-neon-645fe5a5`.

---

## 1. Review of Medical History, Current Clinical Status, and Laboratory Data

### A. Active Diagnoses Affecting Gout Management
1. **Relapsed/Refractory Acute Myeloid Leukemia (AML) (`C92.02`):** `t(9;11)(p22;q23)` (`MLLT3-KMT2A` rearrangement), 3rd relapse (03/19/2022 bone marrow biopsy: 80% blasts, 63% circulating blasts). Currently enrolled in an investigational menin-inhibitor clinical trial (**SNDX-5613 / revumenib**, ~Cycle 1 Day 15; C1D1 documented as 04/09/2022).
2. **Severe Thrombocytopenia with Active Mucocutaneous Bleeding (`D69.6`, `D61.810`):** Platelets **10.18 K/uL** on 04/22/2022 (recent nadir **1.91 K/uL** on 04/07/2022; transfusion-dependent with 1 unit platelets transfused on 04/18 and 04/22). Active painless left subconjunctival hemorrhage, gingival edema/bleeding (on oral aminocaproic acid), and right-sided tongue sore/bruise.
3. **Acute Leukocytosis / Blast Surge (04/22/2022):** WBC surged sharply from **3.63 K/uL** (ANC 0.04 K/uL, 67% blasts = 2.40 K/uL) on 04/18/2022 to **29.44 K/uL** on 04/22/2022 (**64% blasts, ABS 19.78 K/uL**; monocytes 19.06%, ABS 6.27 K/uL; ANC 4.08 K/uL). This raises urgent hematologic concern for **AML progression vs. menin-inhibitor differentiation syndrome** and substantially increases **cell-turnover / tumor lysis syndrome (TLS) uric acid burden**.
4. **High Infection Risk / History of Disseminated Candidiasis & Candidal Sepsis (`B37.7`, `B37.89`, `D70.9`):** Prolonged profound neutropenia (ANC 0.04 K/uL on 04/18, recently risen to 4.08 K/uL on 04/22). Maintained on **posaconazole 300 mg daily**, **acyclovir 400 mg BID**, and **cefpodoxime 200 mg Q12H**.
5. **Heart Failure with Recovered Ejection Fraction (HFrecEF) (`I50.22`, `I50.21`):** Prior chemotherapy-induced HFrEF (EF ~30%), recovered to **47–50%** on recent TTEs (02/28/2022 and 03/29/2022). Maintained on **carvedilol 3.125 mg BID**, **losartan 25 mg daily** (mildly uricosuric), and **spironolactone 12.5 mg daily**, with intermittent IV **furosemide** (loop diuretic that can elevate serum urate).
6. **Prior Drug-Induced TMA/TTP with Acute Renal Failure (09/2021):** Treated with plasma exchange (ADAMTS13 80% → 53%); culprit drug uncertain (exposures included voriconazole, metronidazole, cefepime, meropenem, levofloxacin, vancomycin). **Current renal function is normal** (Cr 0.73 mg/dL, eGFR 106 mL/min/1.73 m²), though historical `N18.9` (CKD, unspecified) remains on the problem list.
7. **Long QT Syndrome / QTc Prolongation Risk (`I45.81`):** SNDX-5613 carries QTc prolongation risk; fluoroquinolones and ondansetron are avoided.
8. **Severe Protein-Calorie Malnutrition / Cachexia (`E43`, `R64`) & Chemo-Induced Nausea/Vomiting (`R11.2`):** Weight 63.6 kg, BMI <20; managed with **aprepitant 80 mg QODAY**, **metoclopramide**, and PRN **lorazepam**.
9. **Chronic Non-Tophaceous Polyarticular Gout (`M1A.0320`, `M1A.0710`, `M10.9`):** Longstanding gout affecting bilateral 1st MTP joints, bilateral/left wrists, and occasionally the neck (04/12/2022 cervical spine MRI showed mild multilevel degenerative changes without cord signal abnormality; recent neck pain attributed to musculoskeletal strain).
10. **Allergies:** **Not formally documented** in the EHR `AllergyIntolerance` module (not equivalent to NKDA). Clinical notes report **prochlorperazine** (anxiety/insomnia) and **voriconazole** (suspected TTP/HUS); tolerated fluconazole re-challenge and prior allopurinol 300 mg BID.

### B. Current Medications & Recent Gout Treatment Courses
- **Current Relevant Medications:**
  - **Gout / Analgesics:** Prednisone 10 mg tablets (recent rapid taper from 40 mg → 10 mg on 04/22), **colchicine 0.6 mg PO QODAY** (restarted 04/13, continued at discharge 04/16), oxycodone 5 mg PO PRN (rescue dose given 04/22), acetaminophen PRN, lidocaine 5% patch, baclofen 10 mg TID.
  - **Oncology / Prophylaxis:** **SNDX-5613** (menin inhibitor) BID per protocol, **posaconazole 300 mg PO QAM** (strong CYP3A4 & P-gp inhibitor), **aprepitant 80 mg PO QODAY** (moderate CYP3A4 inhibitor), acyclovir 400 mg BID, cefpodoxime 200 mg Q12H, aminocaproic acid PO PRN.
  - **Cardiovascular / Other:** Carvedilol 3.125 mg BID, losartan 25 mg daily, spironolactone 12.5 mg daily, metoclopramide 10 mg PRN, lorazepam 0.5 mg PRN, loratadine 10 mg daily, thiamine 100 mg daily, senna/PEG 3350.
- **Chronology of Recent Gout Flares & Therapies:**
  - **02/14/2022–03/02/2022:** Received **allopurinol 300 mg BID** for TLS prophylaxis during cladribine/LDAC (tolerated without hypersensitivity); discontinued on 03/02/2022 given no TLS.
  - **03/13/2022–03/23/2022:** Left 1st MTP flare → treated with single-dose colchicine 1.2 mg (03/13) and prednisone 40 mg daily (03/14–03/23). Prednisone was **abruptly discontinued** prior to discharge → **rebound flare**.
  - **03/23/2022–04/10/2022:** Outpatient prednisone taper starting at 40 mg daily → tapered to 10 mg daily by 03/31 → stopped ~04/10 due to SNDX-5613 trial constraints → **recurrent polyarticular flare** (right 1st MTP and new left wrist involvement).
  - **04/12/2022–04/16/2022 (Hospitalization):** Treated with **prednisone burst 40 mg daily** (04/13–04/15) followed by a **rapid discharge taper** (30 mg x2d → 20 mg x3d → 10 mg x3d → stop; notably, discharge instructions contained conflicting/shifted calendar dates) plus **colchicine 0.6 mg QODAY**.
  - **04/22/2022:** Severe **rebound gout flare (10/10 pain)** immediately upon stepping down prednisone from 20 mg to 10 mg; patient was uncertain of his home regimen without his caregiver and required rescue oxycodone 5 mg PO.

### C. Relevant Laboratory Values & Uric Acid Trajectory
| Laboratory Test | Latest Value | Date | Trend / Clinical Interpretation |
|---|---|---|---|
| **Serum Uric Acid** | **5.13 mg/dL** | 04/18/2022 | Dropped from 4.37 (02/10) → **1.48–1.68** (02/17–02/22) on allopurinol 300 mg BID; rebounded post-stop to 2.88–3.87 (early Mar) → 4.64 (03/28) → 5.54–5.67 (04/09–04/11) → 4.11–5.54 (04/13–04/16) → 5.13 (04/18). **Not checked on 04/22** despite WBC surge to 29.44 K/uL. Note: urate can be falsely depressed during acute flares. |
| **Serum Creatinine / eGFR** | **0.73 mg/dL** / **106 mL/min/1.73 m²** | 04/22/2022 | Normal renal function (BUN 23.03 mg/dL; Cr 0.59–0.73 recently). |
| **Platelet Count** | **10.18 K/uL** | 04/22/2022 | Severe thrombocytopenia (nadir 1.91 K/uL on 04/07); active bleeding. |
| **WBC / Blasts / ANC** | **29.44 K/uL** / **64% (19.78 K/uL)** / **4.08 K/uL** | 04/22/2022 | Acute surge from WBC 3.63 / ANC 0.04 on 04/18; evaluate for AML progression / differentiation syndrome / TLS. |
| **Hemoglobin / Hct** | **8.63 g/dL** / **26.2%** | 04/22/2022 | Chronic anemia of malignancy. |
| **AST / ALT / Alk Phos / T. Bili** | **44.87 / 37.41 / 194.08 U/L** / **0.3 mg/dL** | 04/22/2022 | Mildly elevated AST/Alk Phos (ALT was 54, Alk Phos 214 on 04/18); Albumin 3.64 g/dL, INR 1.09 (04/16). |
| **Glucose** | **112.18 mg/dL** | 04/22/2022 | Peaked at **206.96–214 mg/dL** on 04/18 during higher-dose prednisone (steroid-induced hyperglycemia). |
| **LDH / Phos / Mg / K** | LDH **534.97 U/L** (04/18); K **4.96 mmol/L** (04/22) | 04/18–04/22 | Rising LDH (165.77 on 04/15 → 331.69 on 04/16 → 534.97 on 04/18); repeat TLS labs urgently indicated. |

---

## 2. Evaluation of Gout Treatment Options Given Clinical Constraints

1. **NSAIDs (Ibuprofen, Naproxen, Indomethacin, Celecoxib): STRICTLY CONTRAINDICATED**
   - **Rationale:** Severe thrombocytopenia (Plt 10.18 K/uL) with active mucocutaneous bleeding (subconjunctival hemorrhage; prior ibuprofen caused gingival bleeding), HFrecEF (sodium/fluid retention and decompensation risk), and history of drug-induced TMA/AKI.

2. **Colchicine (Currently 0.6 mg PO QODAY): HIGH-RISK / RECOMMEND DISCONTINUATION**
   - **Rationale:**
     - **Critical Drug-Drug Interaction:** Patient takes **posaconazole 300 mg daily** (a **strong CYP3A4 and P-gp inhibitor**) and **aprepitant 80 mg QODAY** (a moderate CYP3A4 inhibitor). Co-administration with strong CYP3A4/P-gp inhibitors dramatically elevates colchicine exposure and carries a **life-threatening risk of colchicine toxicity** (severe myelosuppression/pancytopenia, intractable diarrhea/GI toxicity, neuromyopathy, rhabdomyolysis, multiorgan failure).
     - **Hematologic Toxicity Risk:** Underlying AML with marrow failure and severe cytopenias makes colchicine-induced myelosuppression unacceptable and confounds clinical trial safety monitoring (as earlier hematology notes on 04/09 and 04/11 appropriately recognized).
     - **Lack of Efficacy & GI Burden:** Despite colchicine 0.6 mg QODAY since 04/13, the patient suffered a severe 10/10 rebound flare on 04/22, and colchicine risks worsening his chemotherapy-induced nausea/malnutrition.

3. **Systemic Corticosteroids (Prednisone): FIRST-LINE THERAPY FOR ACUTE FLARE MANAGEMENT**
   - **Rationale:** Only safe and effective oral anti-inflammatory option given contraindications to NSAIDs and colchicine. The patient has consistently responded to higher-dose prednisone (20–40 mg daily), and his recurrent flares were precipitated by **abrupt steroid cessation** (03/23, 04/10) and **overly rapid 2–3 day step-downs** (04/16–04/22) compounded by large prior urate fluctuations.
   - **Constraints to Manage:** Must coordinate dose ceiling and duration with the **SNDX-5613 study team**, add **gastroprotection (PPI)** given Plt 10 K/uL, and monitor for **hyperglycemia** (peaked at 214 mg/dL on 04/18), **volume retention** (HFrecEF), and **infection** (history of disseminated candidiasis).

4. **Intra-Articular Corticosteroid Injection / Arthrocentesis: DEFERRED AT PRESENT**
   - **Rationale:** Severe thrombocytopenia (**Plt 10.18 K/uL**) creates high risk of hemarthrosis, and polyarticular involvement (feet and wrists) limits the utility of a single-joint injection. Reserve for refractory mono-/oligoarticular synovitis or suspected septic arthritis **only after platelet transfusion to >50 K/uL**.

5. **Chronic Urate-Lowering Therapy (Allopurinol vs. Alternatives): DEFER IMMEDIATE RESTART FOR GOUT; COORDINATE WITH HEMATOLOGY FOR TLS**
   - **Rationale:**
     - Latest serum uric acid (04/18) is **5.13 mg/dL** (already below the 2020 ACR target of **<6.0 mg/dL**), though acute flares can transiently lower serum urate.
     - Restarting allopurinol *during* an uncontrolled severe polyarticular flare **without safe oral flare prophylaxis** (no NSAIDs or colchicine) risks mobilizing urate crystals and exacerbating/prolonging flares.
     - **Important Oncology Caveat:** Given the acute WBC surge to **29.44 K/uL (64% blasts)** on 04/22, repeat serum uric acid and TLS labs immediately. If **Hematology** must initiate allopurinol sooner for **TLS prophylaxis**, Rheumatology and Hematology should co-manage with concurrent low-dose steroid flare coverage.
     - **Agent Selection When Ready for Chronic Gout ULT:** **Allopurinol** is the clear first-line choice—he previously tolerated 300 mg BID without rash/hypersensitivity, has normal renal function (eGFR 106), and allopurinol has no CYP3A4 interaction with posaconazole. **Febuxostat** is avoided/second-line due to its FDA boxed warning for cardiovascular mortality (patient has HFrecEF). **Probenecid** is avoided due to uric acid nephrolithiasis/nephropathy risk in high cell-turnover AML.

---

## 3. Gout Management Plan & Specific Recommendations

### A. Immediate Flare Management & Medication Adjustments *(Coordinate with Hematology / SNDX-5613 Study Team)*
1. **Discontinue Colchicine (0.6 mg PO QODAY):** Stop immediately due to the major CYP3A4/P-gp interaction with posaconazole (and aprepitant), myelosuppression risk in AML, and lack of clinical benefit.
2. **Modify Prednisone Regimen (Re-capture Flare & Extend Taper):**
   - Confirm maximum permitted systemic corticosteroid dose/duration with the **SNDX-5613 clinical trial protocol**.
   - **Re-induction / Flare Recapture:** Step back up to **Prednisone 30 mg PO daily** (range **30–40 mg daily** if protocol-permitted; **20–30 mg daily** if protocol-capped) for **3–5 days** until acute joint pain, warmth, and swelling substantially resolve.
   - **Modified Slower Taper (~2.5–3 weeks total)** to prevent rebound flares:
     - **20 mg PO daily × 5–7 days**
     - **15 mg PO daily × 5–7 days**
     - **10 mg PO daily × 5–7 days** *(consider holding at 5–10 mg daily as an anti-inflammatory bridge if flares recur or during future ULT initiation, if permitted by trial)*
     - **5 mg PO daily × 5–7 days**, then discontinue *(or step down to 2.5 mg daily × 5 days if still flare-sensitive)*.
   - **Patient/Caregiver Clarity:** Provide a **single, clear, calendar-dated written taper schedule** directly to both the patient and his caregiver to eliminate the confusion caused by conflicting discharge dates.
3. **Add Gastroprotection:** Initiate/resume **Pantoprazole 40 mg PO daily** for the duration of systemic corticosteroid therapy given severe thrombocytopenia (Plt 10.18 K/uL) and active mucocutaneous bleeding.
4. **Adjunctive Analgesia & Supportive Measures:**
   - **Non-pharmacologic:** Topical ice/cool compresses (15–20 minutes as tolerated), joint rest, and elevation.
   - **Acetaminophen:** 650 mg PO q6h PRN (limit to **≤2–3 g/day** given mild transaminase/alkaline phosphatase elevation and malnutrition). Instruct patient to **check temperature before taking acetaminophen** so neutropenic/infectious fever is not masked.
   - **Short-term Opioid Rescue:** **Oxycodone 5 mg PO q6h PRN** strictly as a short-term bridge for severe breakthrough pain while steroids take effect; maintain scheduled bowel regimen (senna/PEG 3350) and monitor for additive sedation with lorazepam/baclofen.
   - **Cardiovascular Medication Optimization:** Continue **losartan 25 mg daily** as blood pressure tolerates (favorable mild uricosuric effect); avoid unnecessary **furosemide** boluses unless clinically required for volume overload.

### B. Immediate Diagnostic & Safety Monitoring
1. **Urgent Laboratory Check:** Obtain **Serum Uric Acid, LDH, Phosphorus, Potassium, Calcium, and CMP** today/urgently given the 04/22 WBC surge to 29.44 K/uL (to assess TLS risk and updated urate burden).
2. **Allergy Reconciliation:** Formally document **prochlorperazine** and **voriconazole** adverse reactions in the EHR `AllergyIntolerance` section.
3. **Steroid Safety Monitoring:** Monitor **blood glucose** (address steroid-induced hyperglycemia if >200 mg/dL), **daily weights/edema/BP** (HFrecEF), and **fever/infection signs** (maintain posaconazole, acyclovir, cefpodoxime prophylaxis).

### C. Urate-Lowering Therapy (ULT) Timing & Initiation Protocol
1. **Timing:** **Defer restarting chronic gout ULT** until the current acute flare has clinically resolved (typically **2–4 weeks** after stabilization), *unless* Hematology initiates allopurinol sooner for acute TLS prophylaxis.
2. **Intercritical Reassessment:** Recheck **serum uric acid 2–4 weeks post-flare** to establish true intercritical baseline.
3. **Low-and-Slow Allopurinol Initiation & Treat-to-Target Titration:**
   - Given chronic recurrent polyarticular gout (and if intercritical serum urate is ≥6.0 mg/dL), restart **Allopurinol at LOW DOSE: 100 mg PO daily** (*not* the 300 mg BID TLS dose that caused dramatic urate drops from 4.37 → 1.48 mg/dL and provoked mobilization flares).
   - Titrate slowly by **100 mg every 2–4 weeks** to achieve and maintain **serum uric acid <6.0 mg/dL**, monitoring Cr, LFTs, CBC, and skin for rash.
4. **Flare Prophylaxis During ULT Initiation:** Because both NSAIDs and colchicine are contraindicated, provide anti-inflammatory prophylaxis with **low-dose prednisone (5–10 mg PO daily)** for 3–6 months during allopurinol initiation/titration (pending SNDX-5613 study team approval).

---

## 4. Contingency Guidance for Ongoing / Difficult-to-Treat Disease

1. **Maintain High Suspicion for Septic Arthritis:**
   - If any single joint fails to improve within **48–72 hours** of stepped-up prednisone, worsens asymmetrically, or is accompanied by fever (>100.4°F) or chills, urgently evaluate for **septic arthritis** (bacterial or fungal, given prior disseminated candidiasis and immunocompromised state).
   - Perform diagnostic **arthrocentesis** (cell count/differential, Gram stain, bacterial & fungal cultures, polarized light microscopy for monosodium urate crystals) **only after platelet transfusion to >50 K/uL**.
2. **Targeted Intra-Articular Corticosteroid Injection:**
   - For a refractory mono- or oligoarticular flare (e.g., persistent severe left wrist or ankle synovitis) once infection is excluded and platelets are supported to **>50 K/uL**, ultrasound-guided intra-articular triamcinolone can provide rapid local control while minimizing systemic steroid exposure.
3. **Off-Label IL-1 Inhibition (Anakinra 100 mg SC daily × 3–5 days):**
   - Consider as a **steroid-sparing rescue option** only if flares remain refractory to optimized corticosteroid therapy *or* if systemic corticosteroids are strictly prohibited by the SNDX-5613 trial protocol.
   - **Prerequisites before use:** (a) explicit SNDX-5613 clinical trial protocol approval, (b) Hematology and Infectious Disease clearance to rule out active bacterial or fungal infection, and (c) platelet support/hemostasis precautions for subcutaneous administration.
4. **Close Multidisciplinary Follow-Up:**
   - Re-evaluate with Rheumatology in **1–2 weeks** (or within **48–72 hours** if 10/10 pain persists despite steroid modification), in close coordination with Hematology/Oncology and the SNDX-5613 clinical research team.