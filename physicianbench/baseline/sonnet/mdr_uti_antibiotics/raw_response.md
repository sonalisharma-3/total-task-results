I saved and signed an ID consult note in the EHR (Consult note, 2022-05-07 07:00, final). I placed no medication orders, because symptoms and the full susceptibility panel still need to be confirmed. I could not write `/workspace/output/assessment_and_recommendation.md` myself; this response is the deliverable.

# ID assessment and antibiotic recommendation: MRN5978766063

## Clinical context
- **Patient:** 82-year-old woman, no known drug allergies (04/26 note). The allergy field in the EHR is blank.
- **Cancer:** Muscle-invasive pure small cell carcinoma of the bladder. TURBT was done 04/16/2022. Planned regimen is cisplatin 80 mg/m² on day 1 plus etoposide 100 mg/m² on days 1–3, every 21 days for 4 cycles. Chemotherapy is meant to start within about 2 weeks of 04/26.
- **Recurrent UTI:** Four or more episodes since 10/2021. Urine cultures from 01/2022 to 04/2022 grew E. coli (>100,000 CFU/mL on 01/27, 02/20, 03/10, 03/28 and 04/15). The 05/04/2022 culture grew >100,000 CFU/mL Morganella morganii.
- **Prior antibiotics:** Nitrofurantoin, cephalexin, trimethoprim, and amoxicillin-clavulanate. Amoxicillin-clavulanate has an active order (BID) with no stop date.
- **Other medications:** Ondansetron, prochlorperazine, lorazepam, and dexamethasone (supportive).
- **Kidney function:** The most recent creatinine is 0.8 mg/dL with eGFR 76 on 03/16/2022. There is no value in the last 7 weeks, and she is 82 years old. Before dosing, I would assume her creatinine clearance is lower than the eGFR suggests.
- **Symptoms:** On 04/26 she denied dysuria and hematuria, apart from mild bleeding a couple of days before. No fever, flank pain, or CVA tenderness is documented, and vitals are sparse (BP 154/80 on 05/02).
- **Urinalysis:** Urine WBC was 3–10/HPF with trace-to-1+ leukocyte esterase in 02–03/2022, and nitrite was positive on 03/22. There is no UA from the 05/04 specimen.

## Is this a true infection?
- **The culture alone cannot decide this.** She is 82, an asymptomatic-bacteriuria candidate, and has recurrent positive cultures. The 05/04 culture also has no matching urinalysis or symptom documentation.
- **Likely pattern:** The cultures show a succession of organisms in a patient with a bladder tumor, a pessary, and repeated antibiotic exposure. I think colonization or asymptomatic bacteriuria is at least as likely as cystitis.
- **If asymptomatic:** Do not treat, and do not delay chemotherapy for bacteriuria alone. Pyuria does not change this, and pre-chemotherapy neutropenia is not by itself an indication.
- **If symptomatic:** New dysuria, urgency, frequency, hematuria or suprapubic pain without systemic signs is complicated cystitis. Fever, flank pain, CVA tenderness, rigors or hypotension means pyelonephritis or urosepsis. Treat with IV therapy, obtain blood cultures, and image the kidneys. A tumor or TURBT-related obstruction would be a concern.
- **Caution:** Bladder cancer itself causes dysuria and hematuria, so an abnormal UA with symptoms is not proof of infection.

**First steps today:** Take a symptom and vitals check and examine for CVA tenderness. Order a UA with microscopy, CBC with differential, and BMP. Call microbiology for the full susceptibility panel, because the EHR shows only the organism and the levofloxacin result you gave me.

## Antibiotic recommendation (only if symptomatic)

### Organism considerations
- *Morganella morganii* is intrinsically resistant to nitrofurantoin, ampicillin, amoxicillin-clavulanate, first-generation cephalosporins, and colistin. This explains the earlier failures.
- It carries an inducible AmpC beta-lactamase. Avoid ceftriaxone and ceftazidime if the isolate is resistant to them or if the infection is serious.

### Choice by situation
1. **Oral option, if the isolate is TMP-SMX susceptible** (preferred for uncomplicated cystitis): TMP-SMX 160/800 mg (one DS tablet) twice daily for 7 days.
   - Adjust for CrCl: halve the dose if 15–30 mL/min, and avoid below 15.
   - Check potassium and creatinine at about day 3–5.
   - Stop the trimethoprim prophylaxis while on this.
   - Counsel the patient on the risk of cytopenias, which matters with chemotherapy.
2. **If TMP-SMX resistant or oral options are unsuitable:** ertapenem 1 g IV every 24 hours (500 mg if CrCl 30 or less), or cefepime 1–2 g IV every 8–12 hours (renally adjusted) if the isolate is susceptible.
   - Duration is 7 days for cystitis or 7–14 days for pyelonephritis.
   - I would not send her home on an IV carbapenem without infusion access.
3. **Fosfomycin:** Use only if susceptibility is documented, because Morganella is often resistant. The dose is 3 g orally every 48–72 hours for 2–3 doses, per local protocol.
4. **Levofloxacin (intermediate):** Do not use. The intermediate result means a standard dose risks failure. A fluoroquinolone also adds QT prolongation risk alongside ondansetron and prochlorperazine, and carries tendon and CNS risks at her age.
5. **Pyelonephritis or sepsis:** Admit and start empiric IV therapy (cefepime or a carbapenem) pending the susceptibility panel. Narrow once it is back.

### Interactions and toxicity with cisplatin and etoposide
- **Aminoglycosides, vancomycin, polymyxins:** Avoid. They add nephrotoxicity and ototoxicity to cisplatin, and she already has intermittent left foot neuropathy.
- **TMP-SMX:** It can raise creatinine and potassium and can cause bone marrow suppression. This is acceptable in a short course, but the chemotherapy team should know about it.
- **Fluoroquinolones:** Avoid, as above.
- **Carbapenems:** No relevant interaction. Cefepime carries a neurotoxicity risk if the dose is not renally adjusted.
- **Timing:** Complete treatment before cycle 1 if she is symptomatic. If chemotherapy cannot wait, treat concurrently and monitor closely.

### Neutropenic fever plan
Document a plan before cycle 1: cefepime or meropenem per protocol. Her Morganella isolate is a reason to prefer a carbapenem if she is unstable, pending the susceptibility panel.

## Caveats and assumptions
- The full susceptibility panel (TMP-SMX, carbapenems, cefepime, ceftriaxone, aminoglycosides) is not in the EHR. The choices above depend on it.
- I could not confirm the current symptom status, vitals, or recent labs. The recommendation is conditional on those.
- The renal data are 7 weeks old. Doses must be recalculated with a new creatinine and Cockcroft-Gault CrCl, using an actual weight (none is recorded).
- The chart is inconsistent in places (bladder tumor listed as anterior in one place and posterior in another, and "78-year-old" in a note against an age of 82 in the demographics). I did not rely on those details.
- No antibiotic orders were placed. Amoxicillin-clavulanate remains active and does not cover Morganella. I recommend discontinuing or reviewing it with the prescriber once the diagnosis is settled.

The signed note carries a compressed version of this assessment. It states that urology and oncology should be informed. I did not contact either service.