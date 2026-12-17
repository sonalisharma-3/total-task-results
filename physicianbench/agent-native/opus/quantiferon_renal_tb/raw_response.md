I've signed the ID consult note in the EHR and placed four urine orders (three AFB cultures and one TB PCR). Before this patient gets any latent TB treatment, active TB has to be ruled out, and kidney (genitourinary) TB is a real possibility. Two results the plan depends on aren't in the chart: the 10/13 chest X-ray report and the neck ultrasound result.

---

# tb_workup_assessment.md

## Infectious Diseases Consultation: Positive QuantiFERON, Suspected Renal (Genitourinary) TB
**Patient:** MRN1733507928, 74-year-old woman, Portuguese-speaking, from Brazil
**Date:** 2021-11-09 09:15 PT. **Consultant:** Dr. Alexander Lawrence (ID). **Requested by:** primary care
**Questions:** What does the positive QuantiFERON mean? Does her BCG vaccine explain it? Should she be treated for latent TB?

### 1. Data reviewed
**QuantiFERON-TB Gold Plus** (collected 10/13/21, resulted 10/18/21): **POSITIVE**
| Tube | Value (IU/mL) |
|---|---|
| Nil | 0.48 |
| TB1 − Nil | **2.28** |
| TB2 − Nil | **3.68** |
| Mitogen − Nil | ≥10 (valid) |

Both TB tubes are far above the 0.35 cutoff and the controls are valid. This is clearly positive, not borderline or indeterminate.

**Weight:** 163 lb (01/18/21) → 126 lb (10/13/21). That is about 37 lb (~23%) lost without trying over 9 months; current weight 57.3 kg, BMI 22.4. Notes partly blame chewing trouble from her facial palsy, but her appetite is reported as good.

**Symptoms:**
- Positive: fatigue, short of breath on exertion, night-time upper abdominal pain, and a ~2 cm firm submandibular node (left more than right) for 5 months.
- Negative: fever, night sweats, cough, coughing blood.

**Kidney trend:**
| Date | Creatinine (mg/dL) | eGFR (CKD-EPI 2021) |
|---|---|---|
| 2018 baseline | 0.89–0.99 | — |
| 11/21/20 | 1.19 | 48 |
| 01/14/21 | 1.21 | 43 |
| 10/02/21 | 1.57 | 32 |
| 10/25/21 | 1.63 | 30 |
| 11/01/21 | **1.79** | **26** |

- BUN 44.
- Urine albumin/creatinine 549 → 564 → **784 mg/g**; protein/creatinine 0.71.

**Urinalysis series:**
- Dipstick blood 1–2+ on every sample.
- Red cells 6 and 4/hpf (late 2020), now 0/hpf.
- White cells 0/hpf; leukocyte esterase and nitrite negative; urine pH 5.1–5.25.
- She has had visible blood in the urine before, then microscopic. Cystoscopy was never done because of labial agglutination.

**Imaging:**
- CT abdomen/pelvis with urogram (01/01/21): mild cortical scarring at the lower pole of the right kidney, read as "likely prior infection"; small right kidney cyst; 2 mm nodule in the right lower lung; no hydronephrosis.
- Kidney ultrasound (10/26/21): no obstruction.
- Chest X-ray (2 views) was done 10/13/21, but **there is no report in the chart.**
- Neck soft-tissue ultrasound was ordered 9/28; **no result in the chart.**

**Other labs:**
- Hemoglobin 12.5 → 10.7 → **9.87 g/dL**: new anemia, getting worse.
- ESR 7.8 and CRP 0.3 (normal). LDH slightly high; haptoglobin normal.
- Autoimmune and vasculitis tests normal or negative: ANA, dsDNA, Smith, ANCA/MPO/PR3, C3/C4.
- HIV, hepatitis B, hepatitis C and syphilis tests negative. Liver tests normal. A1c 5.4.

**Vaccines:**
- BCG per the referral. This fits: Brazil gives BCG at birth.
- Given 10/13/21: PPSV23, Tdap and Shingrix #1. She has also had COVID vaccine.

**Medications:** losartan, lovastatin, pantoprazole/esomeprazole, gabapentin, allopurinol/colchicine (not taking), acetaminophen-codeine as needed. No immunosuppressants. No known drug allergies.

### 2. Interpretation and answer to the BCG question
- **BCG does not explain this result.** QuantiFERON measures the response to ESAT-6 and CFP-10. No BCG strain has these antigens, and the only non-TB mycobacteria that do are *M. kansasii*, *szulgai* and *marinum*. Prior BCG therefore does not affect the test, which is why a blood test is preferred over a skin test in BCG-vaccinated people.
- BCG can cause a false-positive **skin test (TST)**. A skin test isn't needed now and could not cancel out a positive blood test.
- Being born in Brazil, where TB is common, is a TB risk factor on its own. **Conclusion: this is true TB infection.** The open question is whether it is latent or active.

### 3. Rule out active TB before any latent TB treatment
Latent TB regimens use one or two drugs. Giving them to someone with unrecognized active TB risks treatment failure and drug resistance. This patient has several warning signs:
- About 23% weight loss without trying, plus fatigue.
- New, worsening anemia.
- A persistent neck node, which could be TB of the lymph node.
- Kidney decline with no explanation, ongoing blood and protein in the urine, and old scarring in the kidney. This fits **genitourinary (kidney) TB**.
  - GU TB usually develops slowly, often without fever.
  - It can cause hematuria, sterile pyuria, papillary necrosis, scarring, strictures, or granulomatous interstitial nephritis with steadily worsening CKD.
  - Normal white cells in the urine and a normal ESR/CRP make it less likely but do not rule it out.

**Other diagnoses to keep open:**
- Bladder/urinary tract cancer (cystoscopy never done).
- Lymphoma (neck node plus anemia).
- GI cancer.
- Myeloma or another paraprotein disorder (anemia, kidney decline, proteinuria).
- Kidney damage from blood pressure or poor blood flow.
- Drug-related interstitial nephritis (PPI).
- Sarcoidosis.

Pulmonary TB can't be judged until the chest X-ray is read.

### 4. Orders placed (EHR, signed by Dr. Alexander Lawrence)
1. **Urine AFB smear and mycobacterial culture ×3**, with TB species ID and drug-susceptibility testing:
   - ServiceRequest/6adca2cf… on 11/10.
   - ServiceRequest/92b56e41… on 11/11.
   - ServiceRequest/1e38ea75… on 11/12.
2. **Urine TB PCR (NAAT)** on specimen #1, ServiceRequest/c689d2d0…. This is an add-on test; a negative result does not rule out GU TB.

**How to collect the urine:**
- Use the **first urine of the morning** on **three days in a row**.
- Collect the **whole void**, at least 40–50 mL, in a sterile cup.
- Do **not** send pooled 24-hour urine (it dilutes the sample and lets other bacteria overgrow), and do not use urine from a catheter bag.
- Refrigerate and deliver to the lab promptly.
- Collect before antibiotics if possible, especially fluoroquinolones or aminoglycosides.
- Final culture results take 6–8 weeks.

### 5. Recommendations (in priority order)
1. **Find and review the 10/13/21 chest X-ray.**
   - If it is abnormal, or if lung symptoms appear: three sputum AFB smears/cultures plus PCR, collected at least 8 hours apart with at least one early-morning sample (induced if needed).
   - Low threshold for a non-contrast chest CT.
2. **Repeat urinalysis with microscopy** on the first-morning sample to look for white cells without infection (sterile pyuria). Send a routine urine culture if white cells are present. *This is a recommendation; I have not placed this order.*
3. **Neck node:** get the neck ultrasound result. If a node is still larger than 1–1.5 cm, do a needle or excisional biopsy and send it for:
   - AFB smear and culture;
   - TB PCR;
   - pathology to look for granulomas;
   - flow cytometry.

   This tissue is the most likely to answer both the TB and the lymphoma question.
4. **Kidney:**
   - If the urine tests don't give an answer and concern remains, consider non-contrast CT or MR urography (her eGFR of 26 limits contrast).
   - Ask nephrology to consider a kidney biopsy for the unexplained progressive CKD. Send tissue for AFB culture and PCR.
   - Re-refer to urology to finish the hematuria work-up: cystoscopy under anesthesia if needed, with bladder biopsy or washings for AFB if abnormal.
5. **Rest of the weight-loss/anemia work-up** (for primary care or nephrology): SPEP/UPEP with immunofixation, serum free light chains, iron studies, B12/folate, reticulocyte count, peripheral smear (already planned), and EGD (already planned).
6. **Infection control:**
   - TB limited to the urinary tract does not spread through the air, so no isolation is needed unless lung disease is found.
   - Report any confirmed active TB to the health department.
7. Use a **professional Portuguese medical interpreter** for the collection instructions.

### 6. Contingency plans
**A. If active TB is diagnosed** (positive culture or PCR, or granulomas on biopsy with high suspicion):
- Do **not** give latent TB treatment.
- Start 4-drug therapy (RIPE: rifampin, isoniazid, pyrazinamide, ethambutol) plus pyridoxine.
- Adjust for eGFR below 30: **pyrazinamide 25–35 mg/kg and ethambutol 15–25 mg/kg three times a week**. Rifampin and isoniazid stay at usual doses.
- Baseline checks:
  - vision and color vision;
  - liver tests;
  - uric acid (she has a gout history);
  - CBC.
- Directly observed therapy, usually 6 months for GU TB.
- Rifampin lowers losartan and lovastatin levels; review her medications. ID will co-manage.

**B. If active TB is reasonably excluded.** All of these should be true:
- all 3 urine cultures negative at the final read;
- chest X-ray shows no active disease;
- neck node work-up is not TB;
- weight loss and kidney decline are explained or stable.

Then **treat latent TB.** The benefit outweighs the risk given her strongly positive test and origin in a TB-endemic country, although at 74 her liver-injury risk is higher.
- **Preferred: rifampin 600 mg by mouth daily for 4 months** (about 10 mg/kg at 57 kg; no kidney adjustment needed).
  - It has better completion rates and less liver toxicity than isoniazid.
  - Check interactions with losartan and lovastatin.
  - Warn her that body fluids will turn orange.
- **Alternatives:**
  - 3HP: isoniazid 900 mg plus rifapentine 900 mg once a week for 12 doses.
  - 3HR: daily isoniazid plus rifampin for 3 months.
- **If rifamycins can't be used:** isoniazid 300 mg daily plus pyridoxine 25–50 mg daily for 6–9 months.
- **Monitoring:**
  - Baseline liver tests (normal on 10/26/21) and CBC.
  - Monthly check for symptoms of hepatitis.
  - Repeat liver tests if she has symptoms.
  - Stop the drug if ALT is above 3× normal with symptoms, or above 5× normal without symptoms.
- If cultures are still negative at 6–8 weeks and the picture doesn't look like TB, start latent TB treatment then rather than waiting longer.

**C. If cultures are pending and she gets worse** (fever, rapidly worsening kidney function, granulomas on any biopsy): call ID to discuss starting empiric RIPE before cultures are final.

### 7. Follow-up
- ID clinic in 2–3 weeks to review the chest X-ray, neck ultrasound/biopsy, and urine smear and PCR.
- Final cultures at 6–8 weeks.
- Please page ID right away for any positive AFB smear or PCR.

*Alexander Lawrence, MD, Infectious Diseases*