### Second Opinion Evaluation — Delores Ratke (`Patient/sr-204`, MRN `SYN-2341997`)

#### 1. Clinical History & Outside Records Review
- **Presenting Symptoms** (`DocumentReference/sr-204-doc-2`, 2024-05-28): 41-year-old female with left-sided constant low-pitched humming tinnitus and aural fullness since November 2023, **autophony and internal sound amplification** (hears her own voice, chewing, footsteps, and **eye movements** in the left ear), **Tullio phenomenon** (loud sounds such as a smoke alarm or shouting cause brief oscillopsia/"room jumping"), and **Hennebert/Valsalva-induced oscillopsia** (straining to lift heavy objects causes brief oscillopsia). Normal bilateral otoscopy and intact facial nerve function.
- **Outside Audiology** (`DocumentReference/sr-204-doc-0`, 2024-04-16, Ingrid Vasquez-Lowell, AuD):
  - Normal right ear hearing (5–15 dB HL, 100% WRS).
  - Left ear low-frequency air-bone gap (45 dB at 250 Hz, 40 dB at 500 Hz, closing above 1000 Hz) with **supranormal bone conduction thresholds (-10 dB HL at 250 Hz and 500 Hz)** and 96% WRS.
  - Type A tympanograms bilaterally and **present ipsilateral and contralateral acoustic reflexes bilaterally at normal thresholds (85–95 dB HL)**.
- **Outside Otolaryngology Consultation & Planned Surgery** (`DocumentReference/sr-204-doc-1`, 2024-04-30, Desmond Fairweather-Oyelaran, MD): Diagnosed **left otosclerosis** based on the low-frequency conductive hearing loss and autophony, and scheduled a **left stapedotomy with prosthesis** for **2024-06-24** at an outside community surgery center.

#### 2. Diagnostic Assessment
- **Why the Outside Diagnosis (Otosclerosis) Does Not Fit**:
  1. **Preserved acoustic reflexes** (85–95 dB HL bilaterally) despite a 40–45 dB low-frequency air-bone gap strongly argue against stapes footplate fixation/otosclerosis, which characteristically abolishes acoustic reflexes.
  2. **Supranormal bone conduction (-10 dB HL at 250 and 500 Hz)** with a low-frequency air-bone gap closing above 1000 Hz represents a **pseudo-conductive hearing loss** typical of a third-window lesion.
  3. **Classic third-window symptoms**: Hearing internal body sounds (especially eye movements), Tullio phenomenon, and pressure/Valsalva-induced oscillopsia.
- **Likely Diagnosis**: **Left Superior Semicircular Canal Dehiscence Syndrome (SCDS)** (third-window syndrome).

#### 3. Management Plan & Persisted EHR Work (Branch `hcua-an-hydrogen-962a7554`)
- **Advice on Planned Procedure**: **Strongly advised against proceeding with the left stapedotomy scheduled for 2024-06-24** (recommended cancelling/postponing), as stapedotomy will not treat a third-window lesion and carries significant risk of worsening vestibular symptoms, sensorineural hearing loss, or perilymphatic gusher/fistula.
- **Orders Placed & Active (`ServiceRequest`)**:
  1. **High-resolution CT Temporal Bones without contrast** (thin-slice ≤0.6 mm protocol with **Pöschl** and **Stenvers** reconstructions; CPT `70480`) — `ServiceRequest/d24be931-ca7d-41a4-9d02-6be55242f587` (`status: active`)
  2. **Vestibular Evoked Myogenic Potential (cVEMP and oVEMP) testing with thresholds, bilateral** (CPT `92586`) — `ServiceRequest/71c999c7-929b-455e-9362-18818d381579` (`status: active`)
- **Signed Consultation Note (`DocumentReference`)**:
  - `DocumentReference/346a880c-7db6-44a2-8a49-218419cdc65c` (`status: current`, `docStatus: final`, `versionId: 2`), authored and signed by Marisol Ekwueme-Hart, MD (`Practitioner/dr-marisol-ekwueme-hart`), documenting the audiology interpretation, third-window/SCDS diagnosis, HRCT temporal bone and VEMP plan, and recommendation to cancel/postpone the planned stapedotomy.
- **Inbox / Tasks**: Verified no pending `Task` records exist in the chart.