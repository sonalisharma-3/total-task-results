The consult note is signed in the EHR, and the levofloxacin prescription, labs and ECG are ordered. I could not write `/workspace/output/assessment_and_recommendation.md` myself (no filesystem tools); the full content follows.

# Assessment and Antibiotic Recommendation — MDR *Morganella morganii* UTI before platinum chemotherapy

**Patient:** MRN5978766063 · **Date:** 2022-05-07 · **Author:** dr-rachel-dixon, Infectious Disease

## 1. Clinical context

- **Demographics:** Woman, born 1944-03-31, 78 years old per the clinical notes. No known drug allergies.
- **Cancer:** Pure small cell carcinoma of the bladder, muscle-invasive. A ~3 cm anterior wall tumor was resected by TURBT on 04/16/2022. PET/CT was done 05/02.
- **Planned chemotherapy:** Cisplatin 80 mg/m² day 1 plus etoposide 100 mg/m² days 1–3, every 21 days for 4 cycles. The patient's 05/01 message says chemotherapy starts "next Tuesday", which I take as about 05/10/2022.
- **Urologic history:**
  - Recurrent UTIs since 10/2021, with at least 5 treated episodes.
  - Pelvic organ prolapse, repaired 2015, with recurrent cystocele managed by ring pessary.
  - Urge incontinence.
  - CT IVP 03/15 showed chronic retention changes and a right bladder diverticulum, with no stones or hydronephrosis. Post-void residual was 0 mL on 04/13.
- **Kidney function:** Creatinine 0.8 mg/dL and eGFR 76 mL/min/1.73 m² on 03/16/2022; 0.78 in 11/2021. There is no chemistry in the last 7 weeks and no weight on file, so creatinine clearance cannot be calculated; it is probably 50–65 mL/min.
- **Urine cultures:**
  - *E. coli* >100K on 01/27, 02/20, 03/10 and 04/15.
  - *E. coli* 25K and >100K on 03/28 (nitrofurantoin-resistant, TMP-SMX-susceptible per the 03/29 note).
  - *Morganella morganii* >100K on 05/04 — the first non-*E. coli* isolate.
- **Susceptibilities:** The full panel and MICs are not viewable in the chart. I relied on the consult request: multi-drug resistant, levofloxacin intermediate.

**Antibiotic exposures over the last 4 months:**

| Date | Antibiotic |
|---|---|
| 01/10 | Nitrofurantoin 100 mg BID |
| 01/29 | Cephalexin |
| 02/16 and ~03/28 | TMP-SMX DS |
| 03/08 | Ciprofloxacin 250 mg BID |
| 03/22 onward | Nitrofurantoin 50 mg nightly (prophylaxis) |
| 03/28 onward | Trimethoprim 100 mg nightly (prophylaxis) |
| 04/16 | Cefazolin (perioperative) |
| 04/15 to ~04/26 | Amoxicillin-clavulanate 875/125 BID |

Both prophylactic agents are still on the medication list.

**Other relevant medications:** ondansetron, prochlorperazine, dexamethasone, lorazepam, and vaginal estrogen (adherence uncertain).

## 2. Is this a true infection?

- **Diagnosis: acute complicated cystitis due to MDR *M. morganii*, not asymptomatic bacteriuria.**
  - She was asymptomatic on 04/26 after finishing amoxicillin-clavulanate.
  - On 05/01 she reported a return of her typical UTI symptoms, which prompted the culture.
  - The culture shows >100K CFU/mL of a new uropathogen.
  - She has complicating factors: bladder tumor and resection bed, prolapse with pessary, and a diverticulum.
- **No evidence of pyelonephritis or urosepsis.** No fever, flank pain, rigors or vomiting are documented. The last temperature on file is 97.0 °F (04/17) and BP was 154/80 on 05/02.
- **Caveats:**
  - Tumor and post-TURBT inflammation can mimic cystitis symptoms.
  - No urinalysis was sent with the 05/04 culture, so pyuria is unconfirmed.
  - Symptoms come from a patient message, with no exam.
  - Given imminent myelosuppressive chemotherapy, I recommend treating rather than observing.
- **Microbiology:**
  - *M. morganii* is intrinsically resistant to nitrofurantoin, ampicillin/amoxicillin, amoxicillin-clavulanate, first- and second-generation cephalosporins, colistin and tigecycline, and fosfomycin has poor activity.
  - This explains the failure of amoxicillin-clavulanate and of nitrofurantoin prophylaxis, and removes the usual oral options.
  - The organism carries chromosomal AmpC.
  - Reduced fluoroquinolone susceptibility probably reflects the March ciprofloxacin course.
  - The shift from *E. coli* to *Morganella* is consistent with selection by repeated antibiotics.

## 3. Recommendation

**Primary: levofloxacin 750 mg by mouth once daily for 7 days, starting today (prescribed).**

- **Why levofloxacin:** The infection is confined to the bladder. Levofloxacin is renally excreted and reaches urine concentrations far above the intermediate MIC range, so an intermediate isolate is treatable for cystitis with the 750 mg dose.
- **Why oral:** It is the only practical oral agent for this organism and avoids IV access just before chemotherapy.
- **Fit with chemotherapy:** It has no kidney or hearing toxicity overlapping with cisplatin and no marrow toxicity overlapping with etoposide.
- **Renal dosing:** 750 mg every 24 hours if creatinine clearance is ≥50 mL/min; 750 mg every 48 hours if 20–49 mL/min. Adjust when today's BMP results, and re-check if creatinine rises after cisplatin.
- **Timing:** About 3 days of therapy will be given before cycle 1, finishing around 05/13. Chemotherapy need not be delayed if she is afebrile and improving at 48–72 hours.

**When this does not apply — use IV therapy instead:**

- Triggers: fever, flank pain, rigors, vomiting, hemodynamic change, no improvement by 48–72 hours, QTc >500 ms, or intolerance. An intermediate MIC is not reliable outside the urine.
- Regimen: ertapenem 1 g IV every 24 hours for 7 days (500 mg if creatinine clearance ≤30), or cefepime 1–2 g IV every 12 hours, if susceptible.
- Obtain blood cultures and a repeat urine culture first.
- Avoid aminoglycosides with cisplatin (additive kidney and hearing toxicity).
- TMP-SMX is disfavored even if susceptible, because of its creatinine, potassium and marrow effects.
- Do not rely on ceftriaxone or piperacillin-tazobactam without confirmed susceptibility.

**Interaction and toxicity precautions with levofloxacin:**

- **QT prolongation:** Additive with ondansetron and prochlorperazine, and with low magnesium or potassium from cisplatin; she also has a history of PVCs.
  - Get a baseline ECG.
  - Keep potassium ≥4.0 and magnesium ≥2.0.
  - Use the lowest effective ondansetron dose.
  - Reconsider antiemetics if QTc exceeds 470–480 ms.
- **Tendon injury:** Risk is raised by age over 60 and concurrent dexamethasone. Stop the drug and report any tendon pain.
- **Other:** Confusion or insomnia, blood glucose swings with steroids, and *C. difficile* risk after multiple antibiotic courses.
- **Absorption:** Separate from calcium, magnesium, iron, zinc and antacids by at least 2 hours, including any oral magnesium given with cisplatin.

**Prophylaxis and suppression:**

- Stop nitrofurantoin; it is ineffective against *Morganella* and the prior *E. coli*.
- Hold trimethoprim while on levofloxacin.
- I do not recommend continuous antibiotic suppression through chemotherapy at this point. It has repeatedly failed and is selecting more resistant organisms.
- Instead, treat symptomatic episodes based on culture, with a low threshold to culture.
- Non-antibiotic measures: consistent vaginal estrogen (confirm with oncology), pessary cleaning and review with urogynecology, hydration, and timed or double voiding.
- Methenamine could be considered later, but it works less well against urease-producing organisms such as *Morganella*.
- Revisit after definitive local therapy (cystectomy or chemoradiation), since the tumor and diverticulum are likely persistent sources.

**Follow-up:**

- No test-of-cure culture if asymptomatic; repeat urinalysis and culture if symptoms persist or recur.
- Any fever during neutropenia should go through the neutropenic fever pathway, with empiric coverage active against this isolate (for example cefepime or meropenem, pending susceptibilities).
- Ask microbiology to release the full susceptibility panel to the chart.

## 4. Assumptions

1. The full susceptibility panel is not visible; the plan relies on the reported levofloxacin-intermediate result.
2. There is no current creatinine or weight; the dose assumes creatinine clearance ≥50 mL/min.
3. She has afebrile lower-tract disease; this rests on a patient message and should be confirmed by contacting her today.
4. There is no baseline QT prolongation; no ECG is on file.
5. Chemotherapy starts about 05/10/2022.

## 5. Actions completed in the EHR

- **Consult note:** "Infectious Disease Consult - MDR Morganella morganii UTI before cisplatin/etoposide", saved and signed.
- **Prescription:** Levofloxacin 750 mg by mouth daily for 7 days, urgent, awaiting pharmacy verification.
- **Labs and tests ordered:** Basic metabolic panel (urgent), magnesium, urinalysis with microscopy, and 12-lead ECG.
- **Not done in the EHR:** I did not discontinue the nitrofurantoin or trimethoprim orders; stopping them is a recommendation in the note for the prescribing team.