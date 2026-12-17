# Allergy & Immunology Pre-Rheumatology Consultation Note
**Inflammatory Arthritis Serologic Workup**

- **Date/Time:** 2022-10-07 20:54 UTC
- **Consulting Clinician:** Dr. Hannah Reed, MD (`Practitioner/dr-hannah-reed`), Allergy & Immunology Outpatient Clinic
- **Patient:** `MRN1502275749` | 39-year-old female (DOB: 1982-10-22)
- **EHR Documentation:** Signed Consultation Note (`DocumentReference/dc526f7b-0406-4662-9c8a-0d2a12da5952`, `docStatus: final`) and 11 active laboratory orders (`ServiceRequest`s) placed on branch `pb-an-neon-b5ba6887`.

---

## 1. Clinical Presentation & Relevant History

### History of Present Illness
- **Recurrent atraumatic large-joint (knee) inflammatory mono-/oligoarthritis:**
  - **January 2020:** Prior episode of atraumatic knee effusion (documented as right knee in ED/PCP notes; left knee pain/swelling following an upper respiratory infection in Sports Medicine notes) that resolved spontaneously over ~1 year. Prior rheumatologic evaluation at that time was reportedly unrevealing.
  - **Spring–Summer 2022:** Chronic left knee and lateral hip symptoms attributed to mechanical etiologies (patellofemoral pain syndrome, Hoffa's fat pad impingement, suspected meniscal pathology, left greater trochanteric bursitis / IT band syndrome, ~0.5-inch limb length discrepancy). Left knee radiographs in 04/2022 showed no significant abnormality.
  - **09/16/2022 – 09/24/2022:** Progressive, atraumatic left knee swelling and pain refractory to RICE and ibuprofen 600 mg BID. Presented to the ED on **09/24/2022**; afebrile, well-appearing, without overlying erythema or pain with passive range of motion. Four-view left knee radiographs demonstrated a moderate nonspecific joint effusion with anterior soft-tissue swelling, preserved joint spaces, and no fracture or malalignment. Diagnostic and therapeutic **arthrocentesis** (lateral approach, 18G needle) yielded ~20–30 mL of yellow, hazy synovial fluid.
  - **09/29/2022 (PCP & Sports Medicine follow-up):** Effusion gradually recurred despite cessation of biking/walking. Patient also reported **abnormal urogenital/vaginal discharge** (increased odor without dysuria or pelvic pain). Denied fever, chills, rash, tick bites, uveitis/conjunctivitis, oral ulcers, Raynaud phenomenon, or GI flare.
  - **10/04/2022 (Sports Medicine follow-up):** Worsening left knee swelling, tightness, reduced flexion, and pain (5–7/10). Initiated an oral **methylprednisolone (Medrol) 4 mg** course (`MedicationRequest/114409`) for suspected inflammatory arthritis. Left knee MRI remains pending authorization.

### Past Medical History, Medications, Allergies & Vitals
- **PMH:** Eczema (skin/scalp), IBS, GERD, prior amebiasis, iron deficiency anemia (2017), vitamin D deficiency (2018; last 25-OH Vit D 20.72 ng/mL), migraine with aura, generalized anxiety disorder, recurrent MDD, right peripheral retinal lattice degeneration / vitreous syneresis, weak urinary stream.
- **Active Medications:** Methylprednisolone 4 mg PO (started 10/04/2022), norethindrone 0.35 mg daily, fluticasone nasal spray, clobetasol 0.05% topical solution, ketoconazole 2% shampoo, sumatriptan 50 mg PRN, clonazepam 0.25 mg ODT PRN, mupirocin 2% ointment, OTC supplements (vitamin D3, Ca-Mg-Zn, omega-3, iron).
- **Allergies:** Narrative ED documentation notes rash to **ciprofloxacin** and **nitrofurantoin (Macrobid)** without anaphylaxis. *(Safety note: the structured EHR `AllergyIntolerance` list is currently empty / "not documented" and should be reconciled prior to initiating new therapies.)*
- **Vitals (09/29/2022):** BP 104/66 mmHg, HR 81 bpm, RR 16/min, SpO2 98%, Temp 97.0°F (09/24), Height 1.638 m (5'4.5"), Weight 68.5 kg (151 lb), BMI 25.52 kg/m².
- **Social History:** Never smoker, no alcohol or illicit drug use, sexually active (uses condoms), US-born, no recent travel.

---

## 2. Synovial Fluid & Existing Laboratory Findings

### A. Left Knee Arthrocentesis / Synovial Fluid Analysis (09/24/2022 – 09/27/2022)
| Parameter | Result | Interpretation |
|---|---|---|
| Appearance | Yellow, hazy | Inflammatory |
| Nucleated Cell Count (WBC) | **7,487 /µL** *(7,700 in PCP note)* | **Inflammatory range (2,000–50,000 /µL)** |
| Differential | **57% Neutrophils (PMNs)**, 28% Lymphocytes, 15% Monocytes/Macrophages | Moderate PMN predominance (below typical >75–90% septic range) |
| RBC Count | 89 /µL | Non-traumatic tap |
| Total Protein / LDH / pH | 4.3 g/dL / 162 U/L / 8.36 | Elevated/exudative fluid protein |
| Crystal Analysis | **No birefringent material present** | Rules against gout (MSU) and pseudogout (CPPD) |
| Gram Stain | Heavy PMNs, mod–heavy mononuclear cells, **no organisms seen** | Negative for organisms |
| Culture (Fluid) | **No growth at 3 days** | Typical bacterial septic arthritis unlikely |

### B. Autoantibodies, Inflammatory Markers & Infectious/Baseline Labs
| Test | Date | Result | Clinical Note |
|---|---|---|---|
| **ANA Screen / Titer / Pattern** | 10/06/2022 | **Positive, 1:320, Homogeneous (ICAP AC-1)** | Moderately-to-strongly positive; high concern for SLE/CTD |
| **Rheumatoid Factor (RF)** | 10/04/2022 | **Negative** (<20 IU/mL, ELISA) | Lowers probability of seropositive RA |
| **Anti-CCP Antibody** | 10/04/2022 | **Negative** (<5 IU/mL, ELISA) | Lowers probability of seropositive RA |
| **ESR (Manual)** | 09/24/2022 | **17.26 mm/hr** *(18 in note)* | Normal for 39yo female |
| **C-Reactive Protein (CRP)** | 09/24/2022 | **<0.3 mg/dL** | Normal (drawn *prior* to steroids) |
| **Lyme Ab Screen** | 10/04/2022 | **<0.90 (Negative)** | Lyme arthritis unlikely |
| **QuantiFERON-TB Gold Plus** | 10/02/2022 | **Negative** (Nil 0.04, TB1 0.01, TB2 0.02, Mitogen >10.0) | Valid negative latent TB screen (already completed) |
| **CBC with Differential** | 09/24/2022 | WBC 7.63, Hgb 12.09, Hct 38.6%, Plt 331.6, normal diff | No leukopenia, lymphopenia, or thrombocytopenia |
| **CMP (Renal/Hepatic)** | 09/24/2022 | Cr 0.55, eGFR 120, BUN 9.5, AST 18.6, ALT 8.8, ALP 48.6, Tbili 0.3, Alb 4.29 | Normal baseline renal and hepatic function |
| **Urinalysis** | 09/29/2022 | Protein neg, LE neg, Nitrite neg, trace blood, 0–3 RBC/hpf, 0–2 WBC/hpf | Prior 09/25 UA had 1+ blood, 6–10 RBC/hpf, neg protein |
| **Viral/STI Screening** | **10/2017** | HBsAg neg, Anti-HCV neg, HIV Ag/Ab neg, RPR/Treponemal neg, Gonorrhea neg | **Outdated (5 years old); anti-HBc and anti-HBs never tested** |

---

## 3. Assessment & Interpretation of Serologic Findings

1. **ANA Positive (1:320, Homogeneous Pattern):**
   - A titer of **1:320** is clinically significant (exceeding the ≥1:80 entry criterion for the 2019 EULAR/ACR SLE classification criteria and present in <3% of healthy individuals).
   - The **homogeneous pattern (ICAP AC-1)** is classically directed against **double-stranded DNA (dsDNA), nucleosomes/chromatin, and histones**, strongly prompting evaluation for **Systemic Lupus Erythematosus (SLE)**, **undifferentiated connective tissue disease (UCTD)**, or an overlap CTD. Drug-induced lupus is unlikely given her current medication list.
   - Because ANA is sensitive but not disease-specific, targeted autoantibody profiling (anti-dsDNA, ENA panel, anti-chromatin/histone) and complement levels (C3/C4) are required.

2. **Negative RF (<20 IU/mL) and Negative Anti-CCP (<5 IU/mL):**
   - Double-negative RF and anti-CCP substantially reduce the likelihood of seropositive rheumatoid arthritis, particularly given her **asymmetric large-joint (knee) mono-/oligoarticular** pattern rather than symmetric small-joint polyarthritis.
   - **Seronegative RA** (~15–20% of RA cases) cannot be excluded by serology alone, but the clinical and serologic profile favors **CTD-associated inflammatory arthritis (SLE/UCTD)** or **peripheral spondyloarthritis (SpA)** over RA.

3. **Discordance Between Normal Systemic Inflammatory Markers (ESR/CRP) and Inflammatory Synovial Fluid:**
   - Synovial fluid WBC of **7,487/µL (57% PMNs)** with elevated protein (4.3 g/dL) confirms true intra-articular synovitis despite normal serum **ESR (17.26 mm/hr)** and **CRP (<0.3 mg/dL)** obtained prior to systemic corticosteroids.
   - Normal ESR and CRP **do not rule out inflammatory arthritis**. Importantly, active synovitis with a **normal CRP** is a hallmark of:
     - **SLE**, where type I interferon signaling suppresses IL-6–driven hepatic CRP synthesis during active flares;
     - **Peripheral spondyloarthritis / reactive arthritis / psoriatic arthritis / enteropathic arthritis**, in which 40–50% of patients have normal acute-phase reactants; and
     - **Localized monoarticular synovitis**, where single-joint inflammation may not produce sufficient systemic cytokine spillover to elevate serum CRP/ESR.

---

## 4. Differential Diagnosis

1. **Systemic Lupus Erythematosus (SLE) / Undifferentiated Connective Tissue Disease (UCTD) — Leading Consideration:** 39-year-old female with recurrent inflammatory knee synovitis, positive ANA 1:320 (homogeneous), normal CRP despite active synovitis, and intermittent microscopic hematuria.
2. **Peripheral Spondyloarthritis (SpA) Spectrum:**
   - *Reactive Arthritis:* Asymmetric lower-extremity large-joint oligo-/monoarthritis with recent **abnormal urogenital discharge (09/29/2022)** and a prior 2020 flare following an upper respiratory infection.
   - *Enteropathic / IBD-Associated Arthritis:* Asymmetric large-joint effusions in a patient with a history of IBS.
   - *Psoriatic Arthritis:* History of scalp/skin "eczema" on clobetasol warrants dermatologic re-examination for unrecognized psoriasis or nail pitting.
3. **Seronegative Rheumatoid Arthritis / Undifferentiated Inflammatory Arthritis:** Possible, though less classic given the monoarticular knee presentation and RF-/anti-CCP- status.
4. **Largely Excluded / Low Probability:** Bacterial septic arthritis (afebrile, WBC ~7.5K, negative Gram stain/3-day culture), Lyme arthritis (negative Lyme screen), crystal arthropathy (no birefringent crystals), tuberculous arthritis (negative QuantiFERON).

---

## 5. Ordered Laboratory Workup & Clinical Rationale

The following **11 laboratory orders** have been placed in the EHR (`ServiceRequest`, `status: active`, authored 2022-10-07 by `Practitioner/dr-hannah-reed`) to be completed prior to the initial Rheumatology appointment:

### A. Specific Autoantibodies & Organ-Involvement Evaluation for CTDs
1. **Anti-dsDNA Antibody, IgG (Quantitative)** (`LOINC 32677-7`, `ServiceRequest/0c09e71e-834b-4bce-8839-ab75d91d644e`)
   - *Rationale:* High specificity for SLE; directly correlates with the homogeneous ANA pattern, disease activity, and lupus nephritis risk.
2. **ENA Antibody Panel (Anti-Sm, Anti-RNP, Anti-SSA/Ro, Anti-SSB/La, Anti-Scl-70, Anti-Jo-1)** (`LOINC 94875-2`, `ServiceRequest/0aaecf94-4c7a-4345-b998-f8d3a20827a6`)
   - *Rationale:* Differentiates SLE (anti-Sm >95% specific), MCTD (anti-U1-RNP), Sjögren syndrome/SLE (anti-Ro/La — also critical for reproductive/neonatal lupus counseling in a 39yo female), systemic sclerosis (anti-Scl-70), and inflammatory myopathy/antisynthetase syndrome (anti-Jo-1).
3. **Anti-Chromatin (Nucleosome) & Anti-Histone Antibodies, IgG** (`LOINC 53017-0`, `ServiceRequest/119f38c6-1cee-4276-b319-a0e718e35ecc`)
   - *Rationale:* Specific antigenic targets of the homogeneous ANA pattern; helps distinguish idiopathic SLE (anti-chromatin) from drug-induced lupus (anti-histone).
4. **Complement C3 and C4 Levels (Serum)** (`LOINC 4485-9` / `4498-2`, `ServiceRequest/bbcb50d4-3634-496c-8ba5-50b9926b1583`)
   - *Rationale:* Evaluates for immune-complex–mediated complement consumption (hypocomplementemia), a key 2019 EULAR/ACR SLE immunologic criterion and marker of active systemic disease.
5. **Antiphospholipid Antibody Panel (Anticardiolipin IgG/IgM, Anti-β2-Glycoprotein I IgG/IgM, Lupus Anticoagulant)** (`LOINC 8061-4`, `ServiceRequest/c2313576-4477-4c80-bb30-ceb0ba7592b8`)
   - *Rationale:* Part of 2019 EULAR/ACR SLE immunologic criteria and essential for thrombotic/obstetric risk stratification in a 39-year-old female with migraine with aura on hormonal contraception.
6. **Urine Protein-to-Creatinine Ratio (UPCR) with Urinalysis Microscopy** (`LOINC 2890-2`, `ServiceRequest/12636f84-270f-407a-bf83-0badc5f787c5`)
   - *Rationale:* Screens for subclinical lupus nephritis given ANA 1:320 positivity and recent microscopic hematuria (1+ blood / 6–10 RBC on 09/25; trace blood / 0–3 RBC on 09/29).

### B. Genetic Markers Relevant to Inflammatory Arthritis
7. **HLA-B27 Antigen / Genotyping** (`LOINC 26029-9`, `ServiceRequest/a54cb61d-6643-4b9d-99f8-a9f3fead244e`)
   - *Rationale:* Evaluates genetic predisposition for peripheral spondyloarthritis, reactive arthritis, psoriatic arthritis, and enteropathic arthritis in a patient with RF-/anti-CCP- recurrent large-joint knee synovitis.

### C. Pre-Immunosuppression Screening & Targeted Infectious Workup
8. **Hepatitis B Panel (HBsAg, Anti-HBs, Total Anti-HBc)** (`LOINC 24363-4`, `ServiceRequest/83043845-6246-4f4c-b191-d08a8907942b`)
   - *Rationale:* Mandatory prior to initiating DMARDs, biologics, or prolonged corticosteroids to rule out active or occult HBV (high risk of reactivation). Prior HBsAg (10/2017) is 5 years old, and **anti-HBc and anti-HBs have never been checked**.
9. **Hepatitis C Virus Antibody (Anti-HCV) with Reflex to HCV RNA** (`LOINC 16128-1`, `ServiceRequest/8fd61201-5cb8-4458-b8f6-1c4347a2a316`)
   - *Rationale:* Standard pre-DMARD screening (especially prior to hepatotoxic agents such as methotrexate/leflunomide or biologics) and evaluates for HCV-associated arthritis; prior negative test is 5 years old (10/2017).
10. **HIV-1/2 Antigen/Antibody (4th Generation) Combination Screen** (`LOINC 56888-1`, `ServiceRequest/e8056aed-c33d-4426-a7b2-8c5d06df9859`)
    - *Rationale:* Updated pre-immunosuppression screening (prior negative test 10/2017) and excludes HIV-associated arthropathy.
11. **Chlamydia trachomatis & Neisseria gonorrhoeae NAAT (Urine/Urogenital)** (`LOINC 45068-4`, `ServiceRequest/9d7552c9-1a9f-46e5-b312-265b7fb8d9b1`)
    - *Rationale:* Targeted infectious workup given recent abnormal urogenital discharge (09/29/2022) in the setting of acute inflammatory knee monoarthritis to evaluate for a urogenital trigger of reactive arthritis.

---

## 6. Additional Pre-Therapy & Clinical Considerations
- **Latent TB Screening Already Complete:** QuantiFERON-TB Gold Plus was **negative** on 10/02/2022 with an adequate mitogen response (>10.0) — no repeat TB testing is required.
- **Baseline Organ Function:** CBC and CMP from 09/24/2022 are completely normal; repeat prior to initiating conventional synthetic DMARDs (e.g., methotrexate) if >1–3 months elapse.
- **Baseline Ophthalmologic Evaluation:** Strongly recommended if Rheumatology initiates **hydroxychloroquine** (first-line for SLE/UCTD), especially given her documented history of **right peripheral retinal lattice degeneration**.
- **Effect of Current Corticosteroids:** The patient started oral methylprednisolone on 10/04/2022. Autoantibodies (dsDNA, ENA, chromatin/histone) and HLA-B27 remain interpretable, though complement levels, lupus anticoagulant, and acute-phase reactants should be interpreted in the context of systemic steroid exposure.
- **Allergy Documentation Gap:** Reconcile the structured EHR allergy list to record ciprofloxacin (rash) and nitrofurantoin (rash) currently noted only in free-text ED documentation.