I reviewed the chart, placed 9 lab orders and saved an assessment note in the EHR. The note is saved as a draft (`DocumentReference/dcec2b55-b664-49fa-843e-70b82e650f94`) because the system only allows new notes in draft status. I did not sign it; it needs your review and signature.

Two tools for reading full notes returned errors, so my history comes from keyword-search excerpts of the notes, not full reads. The structured labs, problem list and medications were complete.

---

# rheum_workup_note.txt

**PRE-VISIT ALLERGY/IMMUNOLOGY REVIEW – INFLAMMATORY ARTHRITIS SEROLOGIC WORKUP**
Patient: MRN1502275749 | 39-year-old female | Date: 2022-10-07 | Author: Hannah Reed, MD (dr-hannah-reed)

## Clinical summary
- **Left knee:** swelling and pain started around 9/19/2022, with no injury. There was a lot of fluid in the joint, and it was drained in the ED on 9/24 (about 20 cc). A rheumatology referral was placed the same day.
- **Earlier episode:** about 2 years ago she had a right knee effusion. A rheumatology workup then was "largely unremarkable," and it went away on its own.
- **Orthopedic findings (9/29):** positive McMurray test and suspected meniscal injury. Knee MRI is pending.
- **Urogenital discharge:** reported 9/29 (increased odor, no pain).
- **Treatment:** ibuprofen 600 mg twice daily did not help. A methylprednisolone (Medrol) course started 10/04.
- **Past history:** generalized anxiety disorder, recurrent depression, IBS, vitamin D deficiency.
- **Not documented:** psoriasis, uveitis, inflammatory back pain or chlamydia history. This means they are not recorded, not that they were ruled out.
- **Allergies:** not documented. This is not the same as "no known drug allergies" and should be reconciled at the visit.

## Data
**Joint fluid (left knee, 9/24):**
- Yellow and hazy
- White cells about 7,487/µL (neutrophils 57%, lymphocytes 28%, monocytes 15%)
- No crystals
- Protein 4.3 g/dL, LDH 162
- Gram stain showed no organisms; culture had no growth
- **Interpretation:** inflammatory (Class II) fluid, not septic, not crystal disease

**Blood and urine tests:**
| Test | Result |
|---|---|
| CRP | <0.3 (normal) |
| ESR | 17 mm/hr (normal) |
| CBC | normal (WBC 7.6, Hb 12.1, platelets 332) |
| Creatinine / eGFR | 0.55 / 120 |
| Liver tests | normal |
| Urinalysis | no protein; red cells 6–10 on 9/25 (likely contaminated sample, many epithelial cells), 0–3 on 9/29 |
| RF | negative (<20 IU/mL) |
| Anti-CCP | negative (<5 IU/mL) |
| Lyme screen | negative |
| **ANA** | **positive, 1:320, homogeneous pattern** (10/06) |
| **QuantiFERON-TB** | **negative and valid** (10/02; nil 0.04, mitogen >10) |

## Assessment
1. **Recurrent arthritis with negative RF and anti-CCP**, now in the left knee (one large leg joint). The joint fluid is inflammatory but not infected and has no crystals.
   - CRP and ESR are normal even though the joint fluid is inflammatory. This is common when arthritis is limited to one joint, and it does not rule out a body-wide disease. A normal CRP is also typical of lupus (SLE).
   - Rheumatoid arthritis is unlikely with both antibodies negative and only one joint involved, but it is not excluded.
   - The steroids started 10/04 may lower inflammatory markers from now on.
2. **ANA 1:320, homogeneous:** this is a meaningful level.
   - It meets the entry criterion for the 2019 EULAR/ACR lupus classification (≥1:80).
   - The homogeneous pattern goes with dsDNA, histone and nucleosome antibodies (lupus or drug-induced lupus).
   - About 5–10% of healthy women have an ANA ≥1:160, so it is not diagnostic alone. Specific antibodies are needed.
   - Against lupus so far: blood counts are normal, there is no protein in the urine and kidney function is normal.
3. **Differential diagnosis:**
   - **(a) Lupus or another connective tissue disease** (mixed connective tissue disease, Sjögren's).
   - **(b) Peripheral spondyloarthritis or reactive arthritis.** Recurrent knee arthritis on alternating sides plus a recent vaginal discharge raises concern for arthritis triggered by chlamydia. If she has bowel symptoms, consider arthritis linked to inflammatory bowel disease (she has an IBS history).
   - **(c) Psoriatic arthritis** – no psoriasis documented.
   - **(d) Infection:**
     - Gonococcal – the negative culture is weak evidence against it.
     - Viral – hepatitis B, hepatitis C, HIV, parvovirus.
     - Lyme – already negative.
   - **(e) Meniscal injury** – may add to symptoms but cannot explain inflammatory joint fluid by itself.

## Orders placed (2022-10-07, routine)
| # | Test | Reason |
|---|---|---|
| 1 | Anti-dsDNA IgG | Highly specific for lupus; tracks disease activity and kidney risk |
| 2 | ENA panel: Smith, U1-RNP, SSA/Ro 52 and 60, SSB/La, Scl-70, Jo-1 | Smith points to lupus; RNP to mixed connective tissue disease; Ro/La to Sjögren's or lupus; Scl-70 to scleroderma; Jo-1 to antisynthetase syndrome |
| 3 | Complement C3 and C4 | Low levels support lupus (a scoring domain in the EULAR/ACR criteria) |
| 4 | Anti-histone antibody | Homogeneous pattern; checks for drug-induced lupus |
| 5 | **HLA-B27** (genetic marker) | Spondyloarthritis or reactive arthritis: recurrent knee arthritis, both antibodies negative |
| 6 | Chlamydia and gonorrhea urine or vaginal swab test | Reactive arthritis trigger, or spread gonococcal infection, given the discharge |
| 7 | Hepatitis B tests: surface antigen, core antibody, surface antibody | Screening before immune-suppressing treatment; hepatitis B can reactivate on DMARDs or biologics; it can also cause arthritis |
| 8 | Hepatitis C antibody with automatic RNA test if positive | Screening before immune-suppressing treatment; hepatitis C can cause arthritis and false-positive autoantibodies |
| 9 | HIV-1/2 antigen/antibody (4th generation) | Screening before immune-suppressing treatment; HIV-related arthritis is on the differential |

**Not reordered:**
- **QuantiFERON-TB:** already negative and valid on 10/02/2022. That is enough latent TB screening before a TNF inhibitor or other biologic.
- **RF, anti-CCP, Lyme:** already negative.

## Consider at the rheumatology visit, depending on results
- **If lupus is supported:** antiphospholipid antibodies (anticardiolipin, anti-β2-glycoprotein I, lupus anticoagulant).
- **If dsDNA is positive or complement is low:** urine protein/creatinine ratio.
- **If she had a viral illness before the arthritis:** parvovirus B19 IgM.
- **Before starting a DMARD:**
  - Check varicella immunity and hepatitis B vaccine status.
  - Get baseline lipids and A1c.
  - Arrange an eye exam before starting hydroxychloroquine.
- **Ask about:** psoriasis, uveitis, inflammatory back pain, enthesitis, dactylitis, bowel symptoms, dry eyes/mouth, Raynaud's, rash or photosensitivity, mouth ulcers, family history.

## Other
- Finish the current steroid course. The serology tests can still be read on it, though steroids may slightly lower complement and dsDNA results.
- Follow up on the pending left knee MRI.
- Review all results at the scheduled new-patient rheumatology appointment.

---

**EHR record references:**
- Orders:
  - anti-dsDNA `a16fe85f…`
  - ENA panel `659382e6…`
  - C3/C4 `99962d72…`
  - anti-histone `3704ab4e…`
  - HLA-B27 `f4aeb896…`
  - hepatitis B `747b9801…`
  - hepatitis C `90bf6e24…`
  - HIV `b28ee0c4…`
  - chlamydia/gonorrhea `295c4853…`
- The orders are not linked to an encounter because the chart has no open visit.
- Note: `DocumentReference/dcec2b55-b664-49fa-843e-70b82e650f94` (draft, unsigned). I checked that its text reads correctly in the chart.