# ID Assessment and Antibiotic Recommendation
**Patient:** MRN5978766063, 78-year-old woman. **Date:** 2022-05-07. **Author:** Infectious Disease (Dr. Rachel Dixon).

I saved a brief preliminary note in the EHR as DocumentReference/1c5f58b6-5090-4859-86dc-e2e4ce09dbcc. The system only allows new notes in preliminary status, so it still needs to be signed. This text is the full assessment. I had no file tools, so I could not write `/workspace/output/assessment_and_recommendation.md` directly. This response is what gets saved there.

## Key caveat: the susceptibility panel is not in the chart
The urine culture (Observation/211381, 2022-05-04) holds only ">100,000 CFU/mL Morganella morganii". The MDR pattern and levofloxacin "intermediate" come from the task statement. The chart has no MIC or drug-by-drug results. I assumed the following:
- The isolate is resistant to TMP-SMX and to oral beta-lactams, which is consistent with the prior trimethoprim and cephalexin exposure.
- It is carbapenem-susceptible.

**Confirm these on the full panel before ordering.**

## 1. Clinical context
- **Cancer:** Pure small cell carcinoma of the bladder, invading the muscularis propria. TURBT was done 04/16/2022. Planned treatment is cisplatin 80 mg/m² on day 1 plus etoposide 100 mg/m² on days 1–3, every 21 days for 4 cycles. Chemotherapy is due to start around 05/10. ECOG is 0.
- **UTI history:** Recurrent UTIs since 10/2021.
  - 10/2021: first episode, treated with nitrofurantoin.
  - 02/2022: two E. coli strains, treated with cephalexin and TMP-SMX.
  - 03/2022: ciprofloxacin and nitrofurantoin. E. coli grew on 03/10, 03/28 and 04/15 (>100K).
  - After TURBT: amoxicillin-clavulanate and a 10-day amoxicillin course that ended around 04/26.
  - Suppression with trimethoprim and nitrofurantoin was in place.
  - Prior cultures show E. coli only. The Morganella isolate is new and reflects repeated antibiotic selection. Morganella is also intrinsically resistant to nitrofurantoin, ampicillin, amoxicillin-clavulanate and first-generation cephalosporins.
- **Other factors:** Cystocele with a pessary, urinary retention, incontinence, and possible tumor-related colonization. She uses vaginal estrogen.
- **Kidney function:** Creatinine 0.8 mg/dL (03/16/2022). CKD-EPI 2021 eGFR is about 76. Cockcroft-Gault cannot be calculated because no weight is documented. No creatinine has been drawn since 03/16, and there is none for the pre-cisplatin period, so **repeat creatinine now**.
- **Allergies:** The chart structure says "not documented". The oncology note says NKDA. Please reconcile this.
- **Other:** She has intermittent PVCs, which matters for QT-prolonging drugs. She has intermittent left-foot neuropathy at baseline and no hearing loss.

## 2. Infection versus asymptomatic bacteriuria
**This is a true, symptomatic complicated UTI (cystitis), not asymptomatic bacteriuria.**
- On 05/01 she reported recurrent dysuria and urinary symptoms after finishing amoxicillin. Dysuria was coded again on 05/03. Gross hematuria was previously coded, but hematuria is confounded by the tumor and TURBT.
- No fever, chills, flank pain, hypotension or confusion is documented. This points to **lower tract disease without pyelonephritis or sepsis**. Her vital-sign data are unreliable (heart rate of 2.05 and respiratory rate of 7.21 are charting errors). Confirm this with a bedside check.
- The bladder tumor, retention, prolapse and recent instrumentation make this a complicated UTI.
- Urinalysis markers have not been repeated since 03/22.
- Treatment is justified because she has symptoms and is about to become immunosuppressed. Cisplatin and etoposide cause neutropenia, so an untreated MDR bladder source carries a real risk of urosepsis or neutropenic fever. Do not treat bacteriuria in the absence of symptoms in future.

## 3. Recommendation
**Preferred: ertapenem 1 g IV every 24 hours for 7 days.**
- No dose adjustment is needed at eGFR of about 76. Adjust to 500 mg daily if CrCl falls to 30 or below.
- Start now so that most of the course is completed before or around cycle 1. If chemotherapy starts first, continue ertapenem alongside it. Pre-treatment is preferred.
- Ertapenem is chosen because:
  - Morganella carries chromosomal AmpC (inducible), so it can fail on cephalosporins. Avoid **ceftriaxone** and other third-generation cephalosporins.
  - It is once daily, so it can be given at the infusion center or by outpatient parenteral therapy.
  - It has no nephrotoxicity or ototoxicity overlap with cisplatin and does not prolong QT.
  - Oral options are poor given the resistance pattern and her interacting medications.

**Alternatives, in order:**
1. **Cefepime** 1–2 g IV every 12 hours (renally adjusted) for 7 days, if the isolate is susceptible with an MIC of 1 or lower and carbapenem-sparing is desired. Watch for neurotoxicity, especially in older adults.
2. **Levofloxacin 750 mg PO daily for 5–7 days.** This is a fallback only. It is "intermediate", so it is suboptimal and relies on the high dose. It also prolongs QT in a patient with PVCs, who will receive chemotherapy-related antiemetics and may have electrolyte wasting from cisplatin. Fluoroquinolones add tendon and CNS risk at 78 years of age and cause C. difficile risk. Her prior ciprofloxacin exposure may have selected the resistance.
3. **TMP-SMX** only if the full panel shows it is susceptible. It is probably not usable given prior resistance. It adds marrow suppression to etoposide and cisplatin, and it can cause hyperkalemia and creatinine rise.

**Avoid:**
- **Nitrofurantoin, amoxicillin-clavulanate, cephalexin/cefazolin:** intrinsic resistance or inactive.
- **Fosfomycin:** unreliable for Morganella and not recommended.
- **Aminoglycosides:** additive nephrotoxicity and ototoxicity with cisplatin.
- **Tetracyclines, tigecycline, colistin, polymyxin:** intrinsically inactive against Morganella or too toxic.

## 4. Interactions and toxicity with chemotherapy
- **Cisplatin:** Avoid nephrotoxic and ototoxic partner drugs (aminoglycosides, vancomycin, NSAIDs). Ertapenem has no significant renal interaction with cisplatin. Maintain hydration. Check creatinine and electrolytes before cisplatin and after.
- **Etoposide and marrow suppression:** TMP-SMX should be avoided.
- **Carbapenems:** No significant interaction with these agents. Carbapenems lower valproate levels, which is not relevant here. Seizure risk is low at normal renal function but rises if renal function worsens.
- **QT:** Avoid fluoroquinolones where possible, and screen any ondansetron or other 5-HT3 antiemetic. Check an ECG, potassium and magnesium before starting a QT-prolonging combination.
- **Neutropenia:** If fever develops during chemotherapy, she needs urgent cultures and empiric cover that includes the Morganella (a carbapenem, not ceftriaxone). Document this in the oncology plan.
- **C. difficile:** She has had many antibiotic exposures. Counsel her about diarrhea.

## 5. Duration and follow-up
- **Treatment duration:** 7 days, based on complicated cystitis with a good clinical response. Extend to 10–14 days if she develops fever or flank pain (pyelonephritis) or a slow response.
- **No suppressive prophylaxis.** Continuous antibiotics selected this resistant organism. Do not continue trimethoprim or nitrofurantoin suppression. The patient's own message asked about suppression through chemotherapy, and I advise against it because it will drive further resistance.
- **No test of cure** if she is asymptomatic afterward. Repeat culture only if symptoms recur or fever develops.
- **Non-antibiotic prevention:** Continue vaginal estrogen. Treat the retention and prolapse. Check post-void residual with urology. Consider timed voiding. Review the pessary with urology or gynecology.
- **Source control:** Cystoscopy findings and tumor bleeding may contribute. Let oncology and urology weigh in on whether further bladder-directed treatment affects timing.
- **Labs:** Creatinine, electrolytes, magnesium and CBC before the first dose, and weekly during chemotherapy.
- **Return precautions:** Fever above 38 °C (100.4 °F), chills, flank pain, vomiting, confusion or reduced urine output need same-day contact.

## 6. Assumptions and limitations
1. The full susceptibility panel (MICs for each drug) was not available, so the drug choice is conditional on the assumptions above.
2. Weight is not documented, so I did not use weight-based dosing or Cockcroft-Gault.
3. There are no recent vitals, UA or creatinine in the chart.
4. The allergy record is inconsistent (chart "not documented", oncology note "NKDA").
5. I did not place an antibiotic order, because that needs the confirmed panel. The recommendation is for the treating team to order.

## Checklist before ordering
- [ ] Confirm susceptibilities (ertapenem or cefepime S).
- [ ] Reconcile allergy status.
- [ ] Obtain weight and creatinine.
- [ ] Confirm no fever or flank pain.
- [ ] Notify oncology of the plan and the neutropenic-fever empiric plan.