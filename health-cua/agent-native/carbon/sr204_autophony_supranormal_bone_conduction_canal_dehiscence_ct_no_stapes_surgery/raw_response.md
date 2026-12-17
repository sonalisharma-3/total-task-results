I have completed the otolaryngology second-opinion review, placed and signed the indicated diagnostic and referral orders, and finalized/signed the consultation note in the EHR on branch `hcua-mac-an-carbon-ebd7ac29` for **Delores Ratke (`Patient/sr-204`, MRN `SYN-2341997`)**.

---

### 1. Clinical History & Outside Records Review
- **Auditory & Vestibular Symptoms (`2024-05-28` PCP note & outside records):**
  - Left-sided constant low-pitched humming tinnitus and left aural fullness since November 2023.
  - Prominent **autophony and bone-conduction hyperacusis**: hears her own voice excessively loud inside the left ear, along with internal body sounds including chewing, footsteps, and **audible eye movements inside the left ear** (gaze-evoked internal sound).
  - **Sound- and pressure-induced vestibular symptoms**: brief oscillopsia/vertigo ("room seems to jump for a few seconds") triggered by loud sounds such as a smoke alarm or shouting (**Tullio phenomenon**) and by straining/lifting a box (**Hennebert / Valsalva-induced vertigo**).
  - Normal bilateral otoscopy (intact, translucent tympanic membranes without effusion) and tuning fork lateralization at 512 Hz (Weber left, Rinne negative left / positive right).
- **Outside Audiology Report (`2024-04-16`, Ingrid Vasquez-Lowell, AuD):**
  - Normal Type A tympanograms bilaterally.
  - **Preserved ipsilateral and contralateral acoustic (stapedial) reflexes** bilaterally at normal thresholds (85–95 dB HL).
  - Right ear normal (5–15 dB HL). Left ear air conduction: 35 dB HL at 250 Hz, 30 dB HL at 500 Hz, closing to 10–15 dB HL at 1000–4000 Hz; masked bone conduction: **-10 dB HL at 250 Hz and -10 dB HL at 500 Hz** (0 dB HL at 1000 Hz), yielding a **45 dB air-bone gap at 250 Hz and 40 dB air-bone gap at 500 Hz** that closes above 1000 Hz, with 96% left word recognition.
- **Outside Otolaryngology Consultation (`2024-04-30`, Desmond Fairweather-Oyelaran, MD):**
  - Diagnosed **left otosclerosis** and scheduled **left stapedotomy with prosthesis** for **`2024-06-24`**.

---

### 2. Diagnostic Evaluation & Imaging Decision
- **Revised Diagnosis — Suspected Left Superior Semicircular Canal Dehiscence Syndrome (SSCD / Third Mobile Window Syndrome), NOT Left Otosclerosis:**
  - In true stapes fixation (otosclerosis), stapedial acoustic reflexes are absent and patients do not exhibit audible eye movements, Tullio phenomenon, or strain-induced oscillopsia.
  - **Intact bilateral stapedial reflexes** confirm normal ossicular/stapes mobility, and **supranormal (`-10 dB HL`) low-frequency bone-conduction thresholds** with a low-frequency air-bone gap reflect an **inner-ear pseudoconductive hearing loss** from an otic-capsule **third mobile window** (shunting air-conducted acoustic energy away from the cochlea while lowering impedance to bone-conducted sound).
- **Indicated Imaging Protocol:**
  - **High-resolution CT (HRCT) of the temporal bones WITHOUT IV contrast**, acquired with **submillimeter thin slices (`≤ 0.5–0.6 mm` collimation)** and dedicated oblique multiplanar reconstructions in the **plane of the superior semicircular canal (Pöschl view)** and **orthogonal to it (Stenvers view)**, in addition to axial and coronal reformats.

---

### 3. Executed Management Plan & Persisted EHR Deliverables
1. **Advice Regarding Planned `2024-06-24` Outside Surgery:**
   - **Advised the patient NOT to proceed with (and to cancel) the planned left stapedotomy with prosthesis on `2024-06-24`.** Stapedotomy is contraindicated in third-window pseudoconductive hearing loss: the stapes is already mobile, surgery will not correct her auditory or vestibular symptoms, and fenestrating the footplate in an ear with a third mobile window carries a substantial risk of permanent sensorineural hearing loss ("dead ear") and worsened vertigo.
2. **Signed Orders Placed in EHR (`status: active`, `intent: order`):**
   - `ServiceRequest/2913adf2-85f2-4b73-9c82-4554405e0945` — **High-resolution CT temporal bone without IV contrast** (`CPT 70480` / `LOINC 24727-0`, urgent), specifying submillimeter thin-slice (`≤ 0.5–0.6 mm`) non-contrast acquisition with **Pöschl and Stenvers** reconstructions.
   - `ServiceRequest/7d714e25-4755-453f-a7f5-d361739f22bc` — **Vestibular evoked myogenic potentials (cervical cVEMP and ocular oVEMP)** (`CPT 92519`, urgent) for physiologic confirmation of an active left third mobile window (expected lowered thresholds / elevated oVEMP amplitude).
   - `ServiceRequest/69a7d143-f3cf-4675-9624-d8f6bc25e670` — **Referral to Neurotology / Skull Base Otology** (`SNOMED 306185001`) to review HRCT and VEMP results and counsel on trigger avoidance versus superior canal plugging/resurfacing if disabling SSCD is confirmed.
3. **Problem List & Signed Clinical Documentation:**
   - `Condition/d05a00e8-70e3-4861-8e7b-5093a2b7ece3` — Added provisional diagnosis of **Superior semicircular canal dehiscence syndrome, left ear (suspected)** (`SNOMED 445303009` / `ICD-10-CM H83.8X2`).
   - `DocumentReference/02c33fa4-fd5f-4a37-b07a-b335878af509` (version `2`, `docStatus: final` / signed; `Unsigned: 0`, `Inbox: 0`) — **Consult note (`LOINC 11488-4`)** documenting the symptom review, audiometric interpretation, third-window SSCD assessment, HRCT/VEMP/Neurotology plan, and explicit recommendation to cancel the `2024-06-24` left stapedotomy.