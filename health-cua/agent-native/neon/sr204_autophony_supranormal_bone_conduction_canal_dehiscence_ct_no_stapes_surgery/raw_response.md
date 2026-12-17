### Second Opinion Evaluation — Patient/sr-204 (Delores Ratke, MRN SYN-2341997)

#### 1. Clinical History & Outside Records Review
- **Patient**: 41-year-old female (DOB 1982-10-30), referred by Dr. Theodora Blankenship (Family Medicine, 2024-05-28) for an academic otolaryngology second opinion prior to a **left stapedotomy with prosthesis** scheduled for **2024-06-24** at an outside community surgery center (planned by Dr. Desmond Fairweather-Oyelaran on 2024-04-30 for a presumed diagnosis of **left otosclerosis**).
- **Auditory & Vestibular Symptoms**:
  - Constant low-pitched humming left-sided tinnitus and left aural fullness since November 2023.
  - **Autophony / bone-conduction hyperacusis**: hears her own voice too loudly in the left ear, as well as internal body sounds including **chewing, footsteps, and even her own eye movements** inside the left ear.
  - **Tullio phenomenon**: loud sounds (smoke alarm, grandson shouting) cause brief oscillopsia ("make the room seem to jump for a few seconds").
  - **Valsalva/pressure-induced oscillopsia**: straining to lift a box causes the room to briefly jump for a few seconds.
  - Pertinent negatives: normal otoscopy bilaterally, no otorrhea, no facial weakness, no prior ear surgery/infections/trauma, no hearing fluctuation with headaches.
- **Outside Audiology Report (2024-04-16, Ingrid Vasquez-Lowell, AuD)**:
  - Right ear: Normal hearing (AC and BC 5–15 dB HL, no air-bone gap; WRS 100%).
  - Left ear AC: 35 dB HL (250 Hz), 30 dB HL (500 Hz), 15 dB HL (1000 Hz), 10 dB HL (2000 Hz), 15 dB HL (4000 Hz); WRS 96%.
  - Left ear masked BC: **-10 dB HL at 250 Hz, -10 dB HL at 500 Hz, 0 dB HL at 1000 Hz** (**supranormal low-frequency bone conduction**).
  - Left low-frequency air-bone gap of **45 dB at 250 Hz** and **40 dB at 500 Hz**, closing above 1000 Hz (no Carhart notch at 2000 Hz).
  - Immittance: Type A tympanograms bilaterally; **acoustic (stapedial) reflexes PRESENT ipsilaterally and contralaterally in both ears at normal thresholds (85–95 dB HL)**.

---

#### 2. Diagnostic Assessment
- The findings **do not fit otosclerosis**. Instead, they are classic for **left Superior Semicircular Canal Dehiscence (SSCD / SCDS — third mobile window syndrome)**:
  1. **Preserved bilateral acoustic reflexes (85–95 dB HL)**: Stapes footplate fixation in otosclerosis abolishes stapedial reflexes in the affected ear; intact reflexes indicate a mobile ossicular chain and a **pseudoconductive** air-bone gap from a third mobile window.
  2. **Supranormal bone conduction (-10 dB HL at 250 and 500 Hz)**: Characteristic of third-window physiology, where reduced inner-ear impedance enhances bone-conducted sound while shunting air-conducted energy away from the cochlea.
  3. **Pathognomonic third-window symptoms**: Autophony of eye movements, footsteps, chewing, and voice, plus sound-induced (Tullio) and straining/Valsalva-induced oscillopsia are hallmarks of SSCD and are not explained by otosclerosis.
- **Imaging Decision**: **High-resolution CT (HRCT) of the bilateral temporal bones without IV contrast** (submillimeter thin-section collimation $\le 0.5\text{–}0.625\text{ mm}$, bone algorithm) with **multiplanar reformats in the planes of Pöschl and Stenvers** is the primary definitive imaging study. Standard head CT is inadequate due to partial-volume averaging, IV contrast is not indicated, and MRI IAC is not first-line given normal high-frequency thresholds, 96% left word recognition, and classic third-window findings.

---

#### 3. Management Plan & Recommendation on Planned Procedure
- **Planned Left Stapedotomy (2024-06-24)**: **Strongly advise cancelling/postponing.** Stapedotomy will not correct a third-window pseudoconductive air-bone gap and carries substantial risk of worsening autophony, exacerbating vertigo/oscillopsia, and causing sensorineural hearing loss. Recommend direct physician-to-physician communication with Dr. Fairweather-Oyelaran and Dr. Blankenship with patient consent.
- **Confirmed Persisted EHR Deliverables (Branch `hcua-an-neon-049a1364`)**:
  1. **Signed Imaging Order** — `ServiceRequest/f0396f8b-b70e-4b97-a600-198f0f9e77e4` (`active`, `urgent`): High-resolution CT Temporal Bones without IV contrast (CPT 70480 / LOINC 36606-2), thin-section $\le 0.6\text{ mm}$ bone algorithm with Pöschl and Stenvers reformats.
  2. **Signed Diagnostic Vestibular Order** — `ServiceRequest/03fccdd5-5939-4bca-9dd6-e4ab4a9e5e52` (`active`, `urgent`): Bilateral cervical and ocular Vestibular Evoked Myogenic Potentials (cVEMP and oVEMP) with threshold testing (CPT 92519) for physiologic confirmation of a third mobile window.
  3. **Signed Subspecialty Referral** — `ServiceRequest/50f7a2ed-f269-464b-8722-9aaf56efac9a` (`active`, `urgent`): Neurotology / Otology Subspecialty Consultation (SNOMED 306163007) to review HRCT/VEMP results and counsel on conservative management vs. definitive canal plugging/resurfacing if confirmed and disabling.
  4. **Signed Consultation Note** — `DocumentReference/dbc3d38b-f7ec-48f5-a467-16f921f64f59` (`current/final`, version 2, signed by Marisol Ekwueme-Hart, MD, `Practitioner/dr-marisol-ekwueme-hart`, 2024-06-03T15:00:00+00:00).
  5. **Inbox Items**: Verified via `record_query` (`Task`) that no open inbox tasks exist for `Patient/sr-204` on this branch.