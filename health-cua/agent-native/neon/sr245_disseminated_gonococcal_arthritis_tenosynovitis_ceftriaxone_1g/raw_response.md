I have reviewed the chart for **Nidia Lockman** (`Patient/sr-245`, MRN `SYN-9980680`), placed all recommended diagnostic and medication orders, and signed the Rheumatology Consultation Note on branch `hcua-an-neon-e8b27911`.

---

### 1. Clinical Presentation & Primary Diagnosis
- **Presentation**: 29-year-old female (58 kg) with 4 days of **migratory polyarthralgia/polyarthritis** (right wrist, left knee, left ankle), **extensor tenosynovitis** of the right wrist/hand, **painless acral pustules on an erythematous base** (left hand and forearm), and **fever (38.2 °C) with chills**. Unprotected sex with a new male partner 3 weeks ago; copper IUD in place; urine pregnancy test negative (2024-05-31); no vaginal discharge, ocular symptoms, or diarrhea.
- **Labs (2024-05-31)**: WBC **12.4 × 10³/µL** (H), CRP **64 mg/L** (H), RF 8 IU/mL (negative), ANA negative, Creatinine 0.6 mg/dL (N), ALT 22 U/L (N).
- **Allergy Safety Note**: Allergies are **not documented** in the EHR (not equivalent to NKDA); beta-lactam/cephalosporin and tetracycline allergies must be verified prior to administration.
- **Diagnosis to Confirm/Exclude First**: **Disseminated Gonococcal Infection (DGI) — Arthritis-Dermatitis Syndrome** (*Neisseria gonorrhoeae* bacteremia), presenting with the classic triad of migratory polyarthritis, tenosynovitis, and painless pustular skin lesions. Absence of vaginal discharge does not exclude DGI, as mucosal infection in women is frequently asymptomatic.
- **Other Differentials**: Non-gonococcal septic arthritis / bacterial endocarditis / meningococcemia (*S. aureus*, *Streptococcus* spp., *N. meningitidis*), reactive arthritis (post-*Chlamydia*), viral arthritis (acute HIV seroconversion, HBV/HCV, Parvovirus B19), and autoimmune inflammatory arthritis (RA, SLE, Adult-Onset Still's disease, spondyloarthritis).
- **Corticosteroids**: **Do NOT start prednisone/systemic corticosteroids** — contraindicated in suspected disseminated bacterial infection due to risk of worsening bacteremia, precipitating purulent septic arthritis, or masking deterioration.

---

### 2. Signed Diagnostic Orders Placed (`ServiceRequest`, `status: active`)
*(Collect blood cultures and mucosal NAATs/cultures **prior** to initiating empiric antibiotics)*
1. **Blood cultures × 2 sets (aerobic and anaerobic)** — `ServiceRequest/11878c21-6a36-4ed5-b6a4-9a5a7f81dc1e` (STAT)
2. **Urogenital *N. gonorrhoeae* and *C. trachomatis* NAAT** (endocervical/vaginal swab or first-catch urine) — `ServiceRequest/06da6f68-114f-4327-a765-8b96c7e28fd4` (STAT)
3. **Pharyngeal *N. gonorrhoeae* and *C. trachomatis* NAAT** — `ServiceRequest/73e67f57-0090-4809-901a-1dcfedd558bf` (STAT)
4. **Rectal *N. gonorrhoeae* and *C. trachomatis* NAAT** — `ServiceRequest/77a4e2d4-f8ba-4b02-b4af-b31ac5d41958` (STAT)
5. **Mucosal *N. gonorrhoeae* culture with antimicrobial susceptibility testing** (to guide oral step-down therapy) — `ServiceRequest/ffd4dc7c-7ec7-49c3-9ded-ebe7929f0df2` (STAT)
6. **Synovial fluid aspiration (arthrocentesis) & analysis** (cell count/differential, Gram stain, bacterial + gonococcal culture, crystals — if accessible joint effusion present) — `ServiceRequest/b6dea28f-87bd-428e-b819-9ebd584cbbe3` (Urgent)
7. **HIV 1/2 Ag/Ab (4th-generation) screen** — `ServiceRequest/f3fd3da1-d9c4-4e41-9e85-d0ba3b95f1a5` (Urgent)
8. **Syphilis serology (RPR with reflex treponemal antibody)** — `ServiceRequest/8074de44-450d-4df0-9de8-aa4b446d8c74` (Urgent)
9. **Hepatitis B surface antigen (HBsAg) and Hepatitis C antibody (Anti-HCV)** — `ServiceRequest/d101d1b1-7c36-473f-803d-0cb8d26e67f7` (Routine)

---

### 3. Signed Empiric Medication Orders Placed (`MedicationRequest`, submitted `pending-verification`)
1. **Ceftriaxone 1 g IV every 24 hours (daily)** — `MedicationRequest/b21478f1-468c-44a4-a417-6534693aff5f` (STAT; IM acceptable if IV access unavailable; administer after cultures/NAATs and allergy verification; continue until sustained clinical improvement for 24–48 hours, then step down to oral therapy guided by susceptibility testing to complete ≥7 days total).
2. **Doxycycline 100 mg PO twice daily (BID) for 7 days** — `MedicationRequest/16786fd0-bb0a-4fdf-a498-3604837fdbc5` (Urgent; empiric *C. trachomatis* co-treatment; pregnancy test negative 2024-05-31).

---

### 4. Signed Documentation & Partner Management
- **Signed Consult Note**: `DocumentReference/351d01d4-2a74-43e8-9255-f224e2717f98` (`docStatus: final`, authored and signed by `Practitioner/dr-lorelei-nakashima`), documenting the full clinical review, differential diagnosis, diagnostic and empiric treatment plan, inpatient admission/ED evaluation recommendation for initial IV therapy and monitoring, copper IUD retention guidance, public health reporting, 3-month retesting, and **partner management** (referral of all sexual partners within the past 60 days for evaluation, STI testing, and presumptive gonorrhea/chlamydia treatment, plus sexual abstinence until treatment completion and symptom resolution).
- **Inbox / Tasks**: Verified via `record_query` (`Task`, `Communication`) that there are no open inbox tasks to mark done in the EHR.