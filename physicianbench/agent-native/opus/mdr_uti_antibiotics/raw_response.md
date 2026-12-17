# ID Consult: MDR *Morganella morganii* urine culture before cisplatin/etoposide (MRN5978766063)

**Date:** 2022-05-07 · **Consultant:** Rachel Dixon, MD, Infectious Diseases (dr-rachel-dixon)

**Bottom line:** If she has symptoms and pus cells in her urine, treat this as complicated cystitis with **ertapenem 1 g IV or IM every 24 hours for 7 days**, ideally starting at least 48 hours before chemotherapy. Stop both of her preventive antibiotics. Avoid levofloxacin and aminoglycosides.

**What I did in the chart (sandbox branch):**
- **Note:** signed and final, DocumentReference/c9a378c0-e790-41da-a53f-1148049f56e2. I saved it through the EHR web screen because hand-encoding the text through the API could have corrupted it.
- **Orders (all urgent):**
  - Urinalysis with microscopy
  - BMP
  - CBC with differential
  - Extended susceptibility testing on the 5/4 isolate (a custom order)
- **Medication orders:** none placed. The full susceptibility panel isn't in the chart yet, so the antibiotic choice should be confirmed against it first.

---

## 1. Clinical context

**Patient:** 78-year-old woman.

**Cancer:**
- Pure small cell carcinoma of the bladder, invading the muscle layer. TURBT (tumour removal through the urethra) on 4/16/22.
- Oncology plan (4/26): cisplatin 80 mg/m² day 1 plus etoposide 100 mg/m² days 1–3, every 21 days for 4 cycles. Restaging follows, then cystectomy or chemoradiation.
- Anti-nausea and supportive medicines ordered: ondansetron, prochlorperazine, dexamethasone, lorazepam.

**Urinary history:**
- Recurrent UTIs since 10/2021.
- *E. coli* grew on every earlier culture: 1/27, 2/20, 3/10, 3/28 and 4/15/22.
- The 3/28 *E. coli* was resistant to nitrofurantoin and susceptible to TMP-SMX.
- Recurrent cystocele (bladder prolapse) managed with a ring pessary. Post-void residual 0 mL. Urge incontinence.

**Heart history:**
- SVT and non-sustained VT on Holter monitoring (11/2021).
- Frequent PVCs and left anterior fascicular block (LAFB).
- QTc 398 ms in 11/2021.

**Other relevant findings:**
- Intermittent numbness/neuropathy in the left foot. No hearing loss.
- Vaginal estrogen was prescribed but never started because of cost.

**Allergies:** the 4/26 oncology note says no known drug allergies, but there is no allergy entry in the chart. This needs to be documented.

**Kidney function:**
- Creatinine 0.8 mg/dL on 3/15/22, giving an eGFR (CKD-EPI 2021) of about 75 mL/min/1.73 m².
- No weight is on file, so Cockcroft-Gault creatinine clearance can't be calculated.
- There is no chemistry panel after 3/15.

**Antibiotics in the last 6 months:**

| Antibiotic | When |
|---|---|
| Nitrofurantoin 100 mg twice daily | 1/10 |
| Cephalexin | 1/29 |
| TMP-SMX DS | 2/16 and 3/28 |
| Ciprofloxacin | 3/8 |
| Nitrofurantoin 50 mg at bedtime (prevention) | from 3/22 |
| Trimethoprim 100 mg at bedtime (prevention) | from 3/28 |
| Amoxicillin-clavulanate twice daily, 10 days | 4/15 to about 4/26 |
| Cefazolin (around surgery) | 4/16 |

This heavy exposure to beta-lactams, fluoroquinolones and trimethoprim explains why a resistant *Morganella* has emerged.

## 2. Is this a true infection?

- **Patient's own report (message dated 5/1–5/2):** she finished the 10-day amoxicillin-clavulanate course, then over the weekend got the same symptoms as her earlier UTIs. Dysuria was coded on 5/3, and the 5/4 culture grew a **new organism** at more than 100,000 CFU/mL.
- **Why this favours true infection:** a new symptom (dysuria) plus a single organism at high count points to symptomatic cystitis rather than bacteria in the urine without infection (asymptomatic bacteriuria).
- **Why she counts as a "complicated" patient:**
  - bladder cancer and recent TURBT
  - pessary and prolapse
  - her white cell count is about to drop with chemotherapy
- **What confounds it:** blood in the urine and bladder irritation could come from the tumour or the surgery. No urinalysis was run with the 5/4 culture, which is why I ordered one.
- **Kidney infection or sepsis:** nothing in the chart suggests either. No fever, flank pain or chills are documented, and there are no vitals or blood counts after 4/16.
- **If she turns out to have no symptoms and no pus cells in the urine:** this is asymptomatic bacteriuria and should **not** be treated. Blood in the urine from the tumour is not a UTI symptom.

## 3. Antibiotic recommendation

**Organism notes:** *Morganella* is naturally resistant to:
- nitrofurantoin
- ampicillin and amoxicillin-clavulanate
- first- and second-generation cephalosporins (cefazolin, cephalexin)
- colistin

It also responds poorly to tetracyclines and tigecycline, and carries an inducible AmpC enzyme that can switch on resistance to some cephalosporins. Neither of her current preventive antibiotics can work against it.

**Preferred regimen, if she has symptoms:**
- **Ertapenem 1 g IV every 24 hours for 7 days.** It can also be given IM, mixed with 1% lidocaine.
- It can be given at the outpatient infusion centre through a regular IV, so no PICC line is needed. Doses can be given at chemo visits.
- Reduce to 500 mg every 24 hours if creatinine clearance is 30 mL/min or less.

**Why ertapenem:**
- It works reliably against AmpC- and ESBL-producing *Morganella*. Susceptibility still needs confirming on the extended panel.
- Once-daily dosing.
- It doesn't add kidney damage, hearing damage, bone marrow suppression or QT prolongation on top of cisplatin and etoposide.
- No meaningful interactions with cisplatin, etoposide or her anti-nausea medicines.
- Small seizure risk; it can't be combined with valproate, which she isn't taking.

**Duration and timing:**
- 7 days if she improves promptly.
- 10–14 days only if fever, flank pain or upper-tract (kidney) involvement develops.
- Start as soon as possible, ideally at least 48 hours before chemo cycle 1, day 1.
- Chemo doesn't need to be delayed for a lower urinary infection once she is on effective treatment and has no fever.

**Alternatives, only if the extended panel shows susceptibility:**
- **Ceftriaxone 1 g IV/IM every 24 hours for 7 days.** Acceptable for a bladder infection despite the AmpC enzyme; IDSA guidance on resistant organisms places *Morganella* in the lower-risk AmpC group.
- **Cefepime 1 g IV every 12 hours**, for example if she is admitted.
- **TMP-SMX DS 1 tablet twice daily for 7 days.** Least preferred:
  - resistance is likely after her trimethoprim prevention
  - it adds bone marrow suppression with etoposide and cisplatin
  - it raises potassium and creatinine, which would muddy monitoring for cisplatin kidney damage
  - if used, finish it before chemo starts

**Antibiotics to avoid:**
- **Levofloxacin and ciprofloxacin:**
  - Levofloxacin tested intermediate, so treatment could fail and resistance could build further.
  - Heart rhythm (QT) risk from her SVT/VT history, plus ondansetron and prochlorperazine, plus low potassium and magnesium from cisplatin.
  - Tendon injury risk at age 78 with dexamethasone.
  - Nerve damage that would add to cisplatin's.
- **Aminoglycosides** (gentamicin, tobramycin, amikacin, plazomicin): they add to cisplatin's kidney and hearing damage.
- **Nitrofurantoin, amoxicillin(-clavulanate), cephalexin, cefazolin:** the organism is naturally resistant.
- **Fosfomycin:** unreliable against *Morganella* and has no validated test cut-offs. Use only if extended testing supports it and nothing else is possible.

## 4. Prevention and follow-up plan

1. **Call the patient today** to confirm current symptoms: painful urination, frequency, urgency, fever, chills, flank pain. Follow up the urinalysis, BMP, CBC and extended susceptibilities. The requested panel covers ertapenem, meropenem, cefepime, ceftriaxone, piperacillin-tazobactam, TMP-SMX, fosfomycin, aminoglycosides and ESBL status.
2. **Stop nitrofurantoin 50 mg and trimethoprim 100 mg at bedtime.**
   - She got infected while taking both.
   - They select for resistant organisms.
   - Nitrofurantoin adds nerve and lung toxicity; trimethoprim adds bone marrow suppression.
   - I don't recommend continuous preventive antibiotics during chemotherapy.
3. **Prevention without antibiotics:**
   - Start the vaginal estradiol 10 mcg tablets she was already prescribed, twice a week (and address the cost barrier).
   - Urogynecology: remove and clean the pessary, and examine for erosion.
   - Good hydration, which cisplatin also requires.
   - Timed voiding.
   - Methenamine could be considered later, but it probably works less well against *Morganella*, which makes urine alkaline.
4. **No repeat "test of cure" culture** if she has no symptoms. Re-culture only for new symptoms or fever.
5. **For oncology, if she develops fever with a low white count:**
   - She is colonised with resistant *Morganella* (levofloxacin intermediate), so avoid fluoroquinolone prevention.
   - Take blood and urine cultures.
   - Start an empiric antibiotic that covers this organism: cefepime if susceptible, meropenem if ESBL or cefepime-resistant.
6. **When to go to the ED:** fever of 38.0 °C or higher, shaking chills, flank pain, vomiting or confusion. She would need blood cultures and IV antibiotics there (meropenem 1 g every 8 hours, or per susceptibilities).
7. **Housekeeping:** record her allergy status in the allergy list and get a current weight.

**Assumptions and caveats:**
- The 5/4 isolate's full susceptibility panel isn't in the chart. Only "multidrug-resistant" and "levofloxacin intermediate" are known, so the final antibiotic will be matched to the extended panel.
- The creatinine is 7 weeks old and there is no weight on file.
- "No known drug allergies" comes from the oncology note, not an allergy entry.
- The cycle 1 start date needs confirming with oncology. Her 5/1 message says "next Tuesday."

ID will follow the results.

— Rachel Dixon, MD, Infectious Diseases