# ID Consult: Persistent Right Olecranon Septic Bursitis in an Immunocompromised Host
Date: 2024-01-25 | Author: Dr. Julia Simmons, Infectious Diseases | Patient MRN8429141456 | 65-year-old woman

I had no local file tool, so I could not write `/workspace/output/clinical_assessment.txt`. This response is the deliverable. In the EHR I saved a short preliminary ID note (`DocumentReference/eedadfa9-bd09-4129-9b9f-01a41cccf168`). It is not signed. The system refused to create a note as final. This full assessment is not in the EHR note.

## Bottom line
- This is **incompletely resolved, partially treated septic bursitis with no microbiologic diagnosis**. It is not yet a confirmed treatment failure, and it is not a recurrence.
- **Antibiotics are not complete.** The task says therapy was finished, but linezolid 600 mg BID runs through 1/29. Today (1/25) is about day 5 of 9 of the oral course.
- I am not changing the antibiotic empirically. I am getting a bursal aspirate (ortho) and an MRI, then deciding.

## Relevant history
- **Hematology:** CMML (TET2, SRSF2, JAK2 V617F) on decitabine since 9/2020, with venetoclax intermittently from 12/2021. Cycle 31 started 1/24 and was cut to 3 days because of the infection. Ruxolitinib 10 mg BID is part of the regimen.
  - **Conflict:** the discharge summary and the 1/10 clinic note say ruxolitinib is held. The 1/24 heme note says continue it.
- **Other conditions:** TIF1γ dermatomyositis (prior IVIG, MTX, MMF, prednisone), paroxysmal AF on amiodarone, and a prior G-tube.
- **Immune status:** CMML with chemotherapy, a JAK inhibitor, and a high-dose steroid history. Lymphocytes 1.84 K/µL. WBC 73.6 on 1/24 (uninformative in CMML). Hgb 7.3, platelets 62. Creatinine 0.81, eGFR 81.
- **Allergies:** none documented in the allergy record, but the discharge form lists sulfonamide antibiotics, ibuprofen, diphenhydramine and lisinopril (hives/rash). This needs reconciling.
- **Hospitalization 1/3–1/8:**
  - Presented with a post-fall right elbow with erythema and swelling.
  - ED labs: ESR 74, CRP 2.1 mg/dL, lactate 0.64.
  - Elbow X-ray 1/3: marked posterior soft-tissue swelling, no bony destruction.
  - Blood cultures: no growth. MRSA screen: positive.
  - **The bursa was never aspirated.** Orthopedics initially advised against it, found no septic arthritis, and recommended no surgery.
  - Treatment: ceftriaxone 1/16–1/17, vancomycin 1/16–1/20, then linezolid 1/21–1/29, with a splint.
  - The chart's antibiotic dates are inconsistent with the 1/3 admission date. I report them as documented.
- **1/24 visit:** pain 3–4/10, persistent erythema, warmth and mild swelling, no fever, and no vitals recorded. The record shows no elbow ultrasound, MRI or CT.

## Assessment
1. **Right olecranon septic bursitis, incomplete response.**
   - Improvement without resolution after about 3 weeks of therapy is concerning in this host. Mild persistent erythema is common mid-course with bursal infection that has not been drained, but a residual abscess is likely until proven otherwise.
   - The differential for persistence is:
     - undrained purulent bursal collection (most likely)
     - a resistant or unusual organism, such as MRSA with inadequate source control, mycobacteria or fungi
     - extension to the joint or bone
     - non-infectious inflammation: crystal bursitis, dermatomyositis-related inflammatory arthritis, or post-traumatic bursitis
   - **Inflammatory markers and WBC cannot be used to judge response here.** WBC is driven by CMML. ESR and CRP are available only from 1/4.
2. **Linezolid toxicity risk.** Hgb 7.3 and platelets 62 on a drug with a known marrow-suppression effect, in a patient who already needs transfusions. The care plan itself attributes some of the anemia to linezolid. Serotonin syndrome is also a risk: duloxetine is held, but hydroxyzine, ondansetron, oxycodone and trazodone are active.
3. **Amiodarone with ondansetron and hydroxyzine** adds QT risk. Check an ECG if these continue.

## Plan
**Antibiotics**
- Continue linezolid 600 mg BID through 1/29 for now. It has MRSA activity, and the MRSA screen was positive.
- Do not switch or extend empirically before cultures. If linezolid cannot be continued because of cytopenias, alternatives are doxycycline, or IV vancomycin or daptomycin. The sulfonamide "allergy" does not rule out doxycycline.
- Define the duration after cultures and source control:
  - about 2–3 weeks after drainage for an uncomplicated, drained bursitis
  - longer if the MRI shows abscess, septic arthritis or osteomyelitis (4–6 weeks or more)
  - narrow the regimen to the organism and its susceptibilities
- A longer course would likely need IV therapy, given the linezolid cytopenias.

**Diagnostics (orders placed on this branch)**
- **MRI right elbow with and without contrast, urgent:** `ServiceRequest/38c5380a-8497-499c-98bd-9ced45c8c616`.
  - It looks for a collection or abscess, septic arthritis, and osteomyelitis of the olecranon.
  - eGFR 81, so contrast is acceptable.
  - Confirm MRI safety (no implanted devices). If MRI is not feasible, use ultrasound.
- **Orthopedic referral, urgent:** `ServiceRequest/8d7b09f1-896b-471a-80f6-0a0b85e07ebe`.
  - Request aspiration of the bursa through intact skin. Send Gram stain, aerobic and anaerobic cultures, fungal and AFB cultures, cell count and crystals.
  - Consider bursectomy or debridement if there is a collection, if MRI shows deeper extension, or if it has not clearly improved on the repeat exam after cultures. Source control matters most in a patient with CMML.
  - Aspiration on antibiotics lowers yield, so I am not holding antibiotics for it.
- **ESR and CRP, urgent:** `ServiceRequest/762c1fa8-d6e5-4e0a-a59b-15450d41f98d`. This gives a baseline for trending against the 1/4 values.
- Repeat blood cultures only if the patient becomes febrile.

**Monitoring and safety**
- CBC twice weekly on linezolid instead of weekly. Transfuse per hematology (current threshold is Hgb below 7.1–7.2). Platelets are 62.
- Review serotonergic and QT-prolonging drugs. Keep duloxetine held until 24 hours after the last linezolid dose.
- **Ruxolitinib:** ask hematology to confirm whether it is held or continued. The two documents conflict. My recommendation is to hold it until the infection has clearly resolved.
- Decitabine: further cycles are a hematology decision. I would hold any further cycles beyond the shortened C31 until the source is controlled.
- Keep the splint. Check the elbow each visit and mark the margins of the erythema.
- Reconcile allergies, and complete the allergy referral.

**Return precautions**
Fever, spreading erythema, purulent drainage, reduced elbow motion, or worsening pain. Any of these means same-day evaluation.

**Follow-up**
- ID will review the MRI, the aspirate results and the CBC trend, with a visit around 1/29, before linezolid ends.
- Whether to stop or extend therapy at 1/29 depends on those results.

## Limitations
- No imaging reports are available beyond the 1/3 X-ray.
- There are no vitals for the 1/24 visit and no bursal fluid data.
- The antibiotic dates in the chart are internally inconsistent.
- The ID inpatient note text could not be fully re-read (a tool error occurred), so some inpatient detail comes from the discharge summary and the chart search.