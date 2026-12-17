The retention is caused by the prostate blocking the bladder outlet, not by a weak bladder. I've placed a TURP order and a pre-op urine culture, and signed an assessment note in the EHR. The audit log confirms all three were saved once, on your branch.

**History**
- **Retentions:** the first episode was on 2024-01-14 (1,450 mL drained), set off by pseudoephedrine. He had no neurological symptoms.
- **Failed catheter-free trials:** he failed twice. The first was on 2024-01-21, on tamsulosin (voided 40 mL, 820 mL left in the bladder). The second was on 2024-04-22, after 3 months of tamsulosin plus finasteride (voided 60 mL, 720 mL left).
- **Prostate:** 64 mL on ultrasound, with a small median lobe. PSA is 1.4.
- **Catheter:** he has had an indwelling catheter since, with one catheter-related urine infection in March.
- **Other labs:** HbA1c 5.4%, B12 512 and creatinine 1.02 (eGFR 74), so there's no sign of diabetic or B12-related nerve damage.
- **Incomplete study (2024-05-07):** it was done lying flat and he couldn't start a void. That was a problem with the setup, not proof that the bladder can't contract. It was repeated sitting up.

**Pressure-flow study (2024-05-28, seated, no artifacts)**
- **Raw values:** Qmax 6 mL/s, PdetQmax 94 cmH₂O, voided 210 mL, 310 mL left in the bladder, one sustained bladder contraction.
- **Obstruction index (BOOI)** = 94 − 2×6 = **82**. Anything over 40 counts as obstructed, so he is clearly obstructed.
- **Contractility index (BCI)** = 94 + 5×6 = **124**. The normal range is 100–150, so bladder strength is normal.
- **Voiding efficiency** = 210 / (210 + 310) = 40%.
- **Diagnosis:** retention from benign prostatic obstruction with normal bladder contractility. Maximal medication has failed.

**Orders (active)**
- **TURP:** `ServiceRequest/d7a4cfae-…`. The catalogue had no TURP entry, so this went in as a free-text procedure order. HoLEP would be an acceptable alternative.
- **Urine culture before surgery:** `ServiceRequest/e6d75c43-…`, because of the long-term catheter and the earlier infection.
- **Until surgery:** he keeps the catheter as a bridge and stays on tamsulosin and finasteride.
- **Signing the orders:** the system doesn't let physicians "sign" orders; only administrators can. Orders placed by a physician go straight to active, so I left them that way.

**Treatments to avoid**
- **Self-catheterisation as the long-term plan:** it's meant for a weak bladder, and his bladder strength is normal (BCI 124). The nursing note on his dexterity and willingness doesn't change that.
- **Long-term catheter**, either through the urethra or above the pubic bone.
- **More catheter-free trials or more time on medication**, since both trials already failed.
- **Prostatic urethral lift (UroLift):** ruled out by the median lobe and the catheter-dependent retention.
- **Anticholinergics, beta-3 agonists, bethanechol and sacral neuromodulation:** none fits a normally contracting bladder, and anticholinergics would make retention worse.
- **Decongestants such as pseudoephedrine**, which triggered the first episode.

**Note:** `DocumentReference/166538da-…`, signed as final. It covers the history, the index calculations, the diagnosis, the plan and the treatments to avoid. No inbox item was offered in this interface, so there was nothing to mark done.