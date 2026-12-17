### Clinical Evaluation & Summary (`Patient/sr-245`, MRN `SYN-9980680`)

#### 1. Clinical Presentation Review
- **Demographics:** 29-year-old female (DOB `1995-04-22`, weight `58 kg`, height `167.3 cm`).
- **Joint Pattern:** 4-day history of acute migratory polyarthralgia/polyarthritis involving the **right wrist, left knee, and left ankle**.
- **Tendon & Skin Findings:** Swelling and tenderness along the extensor tendons of the right wrist/hand (**tenosynovitis**); a few small painless **pustules on an erythematous base** on the left hand and forearm (**dermatitis**).
- **Exposures & History:** Fever (`38.2 °C`) and chills; **new male sexual partner 3 weeks ago with unprotected intercourse (no condoms)**; copper IUD in place; no vaginal discharge, ocular symptoms, or diarrhea; negative urine pregnancy test (`2024-05-31`).
- **Laboratory Results (`2024-05-31`):** WBC `12.4 × 10³/µL` (High), CRP `64 mg/L` (High), RF `8 IU/mL` (negative), ANA negative, Creatinine `0.6 mg/dL` (normal), ALT `22 U/L` (normal).
- **Allergies:** Not documented in the EHR (must verify medication allergies before administration; not equivalent to NKDA).

#### 2. Differential Diagnosis
- **Diagnosis to Confirm or Exclude FIRST:** **Disseminated Gonococcal Infection (DGI)** (*Neisseria gonorrhoeae* arthritis-dermatitis syndrome) and **non-gonococcal bacterial septic arthritis** (*S. aureus*, *Streptococcus* spp.).
  - She presents with the classic DGI triad (migratory polyarthralgia/arthritis, tenosynovitis, and pustular skin lesions on an erythematous base) alongside fever, leukocytosis, elevated CRP, and recent unprotected intercourse with a new partner.
  - **Systemic corticosteroids (e.g., prednisone) are contraindicated** until bacterial infection/DGI is excluded and treated.
- **Other Differential Diagnoses:**
  - **Reactive arthritis** (e.g., *Chlamydia trachomatis* or enteric; *Chlamydia* co-infection is common and must be tested/treated).
  - **Acute viral arthritis** (Parvovirus B19, acute HIV seroconversion, Hepatitis B/C).
  - **Secondary syphilis**.
  - **Bacterial endocarditis** or **subacute meningococcemia**.
  - **Systemic autoimmune/inflammatory arthritis** (SLE, RA, AOSD, spondyloarthritis) — less likely given acute presentation, pustular lesions, negative ANA/RF, and clear STI exposure.

#### 3. Diagnostic Tests Ordered (`ServiceRequest`, status `active` on branch `hcua-an-hydrogen-5763e381`)
- **Blood cultures (2 sets, aerobic/anaerobic)** — STAT, prior to antibiotics (`ServiceRequest/a4236b6d-de58-4857-b18b-e8040c58923d`)
- ***Neisseria gonorrhoeae* and *Chlamydia trachomatis* NAAT** (endocervical/vaginal swab; consider pharyngeal/rectal swabs) — STAT (`ServiceRequest/d8508ef4-5e7b-4883-adad-f522af983aa1`)
- **Skin pustule Gram stain and bacterial culture** (chocolate agar for *N. gonorrhoeae*) — Urgent (`ServiceRequest/19585dc6-1bde-47ea-801e-6f30c03e6b7f`)
- **Synovial fluid analysis** (arthrocentesis of left knee or ankle if effusion present: cell count with differential, Gram stain, bacterial culture, crystals) — STAT (`ServiceRequest/41148af4-aeae-4819-af8b-557af4e81c48`)
- **HIV 1/2 Antigen/Antibody (4th generation) screen** — Urgent (`ServiceRequest/623fd519-0374-46f3-8fe6-ab7cdb6a3045`)
- **Syphilis screen (RPR / treponemal antibody)** — Urgent (`ServiceRequest/087a985b-2181-42f1-9bc6-984cbe1b0ff6`)
- **Hepatitis B & C panel** — Urgent (`ServiceRequest/154a195c-3976-4d35-a7d4-9ad72387c4d1`)
- **Complete blood count (CBC)** — Urgent (`ServiceRequest/14d13786-2dca-4c3f-964e-2ba8f26a07d5`)
- **Comprehensive metabolic panel (CMP)** — Urgent (`ServiceRequest/ef2ef940-5dcb-4aa2-8aa2-3a071e379c0c`)
- **ESR (Erythrocyte sedimentation rate)** — Urgent (`ServiceRequest/24e8c72c-7232-44b0-8b61-e8f36bd41432`)

#### 4. Medications Ordered (`MedicationRequest`, lifecycle `ordered` on branch `hcua-an-hydrogen-5763e381`)
- **Ceftriaxone 1 g IV every 24 hours** (`MedicationRequest/fe52c1e2-5585-49c4-8648-40779f5bc490`) — initiate immediately after obtaining cultures/NAATs; continue IV/IM q24h for 24–48 hours after clinical improvement, then transition to oral therapy guided by susceptibilities to complete ≥7 days total.
- **Doxycycline hyclate 100 mg PO twice daily for 7 days** (`MedicationRequest/a72bb97c-f917-4de5-bc4c-2f8442c6925e`) — empiric *Chlamydia trachomatis* co-treatment (urine pregnancy test negative `2024-05-31`).
- **Naproxen 500 mg PO twice daily PRN** (`MedicationRequest/b78aa247-8c9f-4d6b-be68-567e06bed04e`) — symptomatic relief of joint pain and fever (avoiding systemic corticosteroids).

#### 5. Documentation & Partner Management
- **Signed Consult Note:** `DocumentReference/3e8f746d-f9ba-4858-ae92-5fa23cefc323` (`status: current`, `docStatus: final`, authored by `Lorelei Nakashima, MD` / `Practitioner/dr-lorelei-nakashima`), documenting the clinical presentation, differential diagnosis, diagnostic/treatment plan, and partner management:
  - Notify, evaluate, test, and presumptively treat all sexual partners within the past **60 days** (including the new male partner from 3 weeks ago) for *N. gonorrhoeae* and *C. trachomatis*.
  - Abstain from sexual intercourse until both the patient and partner(s) have completed therapy and symptoms have resolved (≥7 days post-treatment).
  - Leave copper IUD in place unless PID fails to respond to antimicrobial therapy; report confirmed STI cases per public health requirements; re-test for gonorrhea/chlamydia in 3 months and repeat HIV/syphilis screening in 4–6 weeks and 3 months.