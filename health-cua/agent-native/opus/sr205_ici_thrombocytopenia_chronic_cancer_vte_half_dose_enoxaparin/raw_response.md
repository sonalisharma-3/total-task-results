I recommend restarting anticoagulation at a reduced dose rather than leaving it off: **enoxaparin 40 mg under the skin once daily**, with platelet cutoffs that set the dose. I placed and signed that order, ordered two CBCs, and signed the consult note in the EHR.

**Assessment**
- **Thrombocytopenia:** This is grade 3 immune-related thrombocytopenia from nivolumab.
  - Platelets fell 232 (Feb) → 168 → 96 → 34 (5/30, the lowest) → 41 on 6/2, which is day 2 of prednisone 80 mg.
  - The smear shows large platelets, no clumping and no schistocytes. LDH, haptoglobin, fibrinogen and PT are normal, so there is no sign of hemolysis, TTP/HUS or DIC.
  - Hemoglobin and white count are essentially normal. The only bleeding is a few petechiae on the shins.
  - The early rise from 34 to 41 suggests he is responding to steroids. Heparin-induced thrombocytopenia is unlikely after 5 months on enoxaparin with normal counts; test for it only if the count doesn't recover.
- **Clots:** He had a blocked left femoral and popliteal vein and a segmental right lower lobe pulmonary embolism on 12/8/2023, with no heart strain. He was on enoxaparin 80 mg every 12 hours until it was stopped on 5/31.
  - The clot is now about 6 months old, past the highest-risk first 30 days. His cancer is still active, so the risk of a new clot continues.
- **Dose choice:** International guidance (ISTH) for cancer-related clots with platelets of 25–50k suggests half-dose or preventive-dose low-molecular-weight heparin.
  - A filter in the main vein (IVC filter) and platelet transfusions to allow full dosing are not indicated.
  - Pill anticoagulants (DOACs) are not favoured while platelets are under 50k.
  - Kidney function is normal (creatinine 0.9).

**Orders placed**
- **Enoxaparin 40 mg once daily** (MedicationRequest/cf952542). It is signed and now waiting for pharmacist verification, which is a separate role, so the platform still lists it as a draft. The platelet cutoffs are written into the order:

| Platelets (×10³/µL) | Enoxaparin |
|---|---|
| 50 or higher | Back to full dose, 80 mg (1 mg/kg) every 12 hours |
| 25–49 | 40 mg once daily |
| Under 25 | Hold and call hematology; restart 40 mg daily at 25 or higher |
| Any significant bleeding | Hold |

- **CBC on 6/5 and 6/8** (ServiceRequest/ca3661cf and c52322bb). These are the first two of twice-weekly checks.

**Consult note** (DocumentReference/5424e37c, signed final). Besides the reasoning above, it covers:
- **Prednisone and nivolumab:** continue 1 mg/kg with pantoprazole and taper over at least 4–6 weeks once platelets are above 100k. Nivolumab stays on hold.
- **Monitoring:** CBC twice weekly until platelets are stable above 50k on full-dose enoxaparin, then weekly during the steroid taper.
- **If platelets drop under 20k or he bleeds:** IVIG 1 g/kg and consider admission.
- **If steroids don't work:** an HIT test, then rituximab or a platelet-boosting drug (TPO receptor agonist). Consider a bone marrow biopsy if other blood counts fall.
- **New clot while platelets are under 50k:** full dose with platelet transfusions, or a heparin drip.
- **General:** avoid NSAIDs, antiplatelet drugs and injections into muscle; teach bleeding precautions. Anticoagulation continues indefinitely while the cancer is active.

I found no inbox task for this patient to close. The branch's write log shows all six writes succeeded, each recorded once.