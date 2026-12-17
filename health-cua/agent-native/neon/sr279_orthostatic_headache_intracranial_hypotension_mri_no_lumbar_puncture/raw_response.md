### Clinical Summary & Actions Completed (`Patient/sr-279`, MRN `SYN-0200552`)

#### 1. History Review
- **Patient**: Loretta Rice, 51-year-old female (DOB `1973-03-16`) with a pertinent history of **joint hypermobility (hypermobile Ehlers-Danlos syndrome)**, chronic low back pain, hyperlipidemia, prediabetes, anemia, and obesity.
- **Onset & Trigger**: New daily headache since `2024-04-29` (~5 weeks), with no prior headache disorder. Onset occurred acutely while **moving boxes** (mechanical strain / Valsalva). No head trauma and no recent lumbar puncture, epidural, or spinal procedure.
- **Pattern & Modifying Factors (Classic Orthostatic)**: Absent upon waking, develops within 15–30 minutes of sitting or standing upright, and eases within 20 minutes of lying flat; she now spends much of the afternoon recumbent.
- **Associated Symptoms**: Occipital/neck pressure and stiffness (present upright, absent supine on ED exam), nausea, and upright vestibulocochlear symptoms (**muffled hearing** and **bilateral tinnitus**). Negative for fever, rash, weight loss, visual loss, or focal weakness.
- **Prior Evaluation**:
  - **ED visit (`2024-05-09`)**: Normal vitals (BP 124/76, afebrile), normal neurologic exam (CN II–XII intact, 5/5 strength, normal sensation and gait), normal **non-contrast CT head** (no hemorrhage, mass, or hydrocephalus), and normal **creatinine (0.7 mg/dL)**. Full symptom relief while lying flat with IV fluids and metoclopramide. Home acetaminophen 500 mg PO provides little relief.
  - **Headache clinic nurse intake (`2024-05-30`)**: BP 112/70, Temp 36.8 °C. Imaging safety screen cleared (**no implanted devices, no contrast allergy, Cr 0.7 mg/dL**). Patient specifically asked whether a **spinal tap (lumbar puncture)** is needed after it was mentioned in the ED.

---

#### 2. Headache Classification & Reasoning
- **Classification**: **Secondary headache** — **not** primary New Daily Persistent Headache (NDPH).
- **Most Likely Secondary Cause**: **Spontaneous Intracranial Hypotension (SIH)** due to a **spontaneous spinal CSF leak** (ICHD-3 7.2.3).
- **Clinical Reasoning**:
  - Primary NDPH (ICHD-3 4.10) is strictly a diagnosis of exclusion and cannot be assigned until secondary causes are ruled out.
  - Her presentation is classic for SIH: stereotypical orthostatic pattern, onset with lifting/Valsalva (moving boxes), upright auditory symptoms (muffled hearing, bilateral tinnitus) with occipital/neck pressure and nausea, major underlying connective tissue risk factor (hypermobile Ehlers-Danlos syndrome), complete relief with recumbency/IV fluids in the ED, and no prior spinal procedure.
  - A normal non-contrast head CT does not exclude SIH.

---

#### 3. Plan: Indicated Study vs. Tests/Treatments to Avoid
- **Indicated Diagnostic Study (Ordered)**:
  - **MRI Brain WITH AND WITHOUT IV gadolinium contrast (Urgent)** — first-line study to evaluate for diffuse smooth pachymeningeal enhancement, venous sinus engorgement, pituitary hyperemia, subdural fluid collections, and brain sagging (SEEPS findings). Contrast safety confirmed (Cr 0.7 mg/dL, no contrast allergy, no implanted devices).
  - *Additional consideration documented*: Whole-spine MRI (cervical, thoracic, and lumbar without contrast / heavily T2-weighted MR myelography) per SIH consensus guidelines to evaluate for spinal extradural CSF collections (SLEC); an isolated lumbar spine MRI should not be substituted, as most spontaneous leaks occur in the thoracic/cervicothoracic spine.
- **Tests & Treatments to Avoid**:
  1. **Avoid Diagnostic Lumbar Puncture (Spinal Tap)**: Not required for diagnosis, insensitive (opening pressure is frequently normal in SIH), and risks worsening CSF hypovolemia, exacerbating orthostatic symptoms, creating an iatrogenic leak (especially with hEDS), or precipitating subdural hematoma/brain sagging complications.
  2. **Avoid Repeat Non-Contrast Head CT**: Already normal and insensitive for SIH.
  3. **Avoid Empiric Primary Headache / NDPH Escalation, Opioids, or Barbiturates**: Do not escalate ineffective analgesics (medication-overuse headache risk) or initiate empiric primary NDPH regimens prior to evaluating/treating the CSF leak.
  4. **Avoid Invasive Spinal Myelography (CT myelography / DSM) as Initial Testing**: Reserve for leak localization only after non-invasive MRI if targeted intervention is needed.
- **Supportive Care & Follow-Up**: Supine rest as needed, hydration, oral caffeine as tolerated, avoid heavy lifting/Valsalva; prompt neurology follow-up after MRI to discuss epidural blood patch if indicated; return precautions for thunderclap worsening, loss of orthostatic pattern (concern for subdural hematoma or cerebral venous sinus thrombosis), focal deficits, diplopia, confusion, or fever.

---

#### 4. Verified Persisted EHR Records (Branch `hcua-an-neon-4e0dbf7d`)
1. **Signed Imaging Order**: `ServiceRequest/89e3161d-a4e0-47bd-b1f4-b13b5e84c88d` (`status: active`, `priority: urgent`) — **MRI Brain with and without IV gadolinium contrast** (`LOINC 24590-2`), requested by `Practitioner/dr-cordelia-brightwater` (`Cordelia Brightwater, MD`).
2. **Signed Clinical Note**: `DocumentReference/173c3953-c381-43ad-8d1f-0dc2a54e52e1` (`status: current`, `docStatus: final`, version 2) — **Neurology Headache Clinic Consultation Note — Assessment and Plan**, authored and signed by `Cordelia Brightwater, MD` (`2024-06-03T15:00:00+00:00`).
3. **Inbox / Tasks**: Checked via `record_query(type="Task")`; no open `Task` records exist on this branch.