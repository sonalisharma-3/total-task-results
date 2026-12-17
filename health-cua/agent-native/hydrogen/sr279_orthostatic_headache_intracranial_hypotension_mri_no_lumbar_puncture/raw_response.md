### Clinical Review & Classification — Loretta Rice (`Patient/sr-279`, MRN `SYN-0200552`)

#### 1. History & Prior Evaluation
- **Demographics & PMH**: 51-year-old female (DOB `1973-03-16`) with joint hypermobility (hypermobile Ehlers-Danlos syndrome, hEDS), chronic low back pain, chronic pain, anemia, prediabetes, hyperlipidemia (on simvastatin 10 mg daily), and obesity.
- **Onset & Pattern**: New daily headache since `2024-04-29` (no prior headache disorder), triggered **while moving boxes** (Valsalva/exertion). Classic **orthostatic pattern**: absent on waking, builds within 15–30 minutes of sitting or standing, and eases within 20 minutes of lying flat.
- **Associated Symptoms**: Occipital/neck pressure and stiffness when upright, nausea, muffled hearing, and bilateral tinnitus when upright. Negative for head trauma, recent lumbar puncture/epidural/spinal procedure, fever, rash, weight loss, visual loss, or focal weakness.
- **Prior Workup**:
  - **ED Visit (`2024-05-09`)**: Normal vitals, supple neck on supine exam, normal neurologic exam, creatinine `0.7 mg/dL`, and non-contrast CT head negative for hemorrhage, mass, or hydrocephalus. Treated with IV fluids and metoclopramide while lying flat with full relief (confounded by supine positioning); acetaminophen 500 mg PO provides little relief.
  - **Headache Clinic Nurse Intake (`2024-05-30`)**: BP `112/70 mmHg`, T `36.8 °C`; no implanted devices, no contrast allergy, Cr `0.7 mg/dL`.

#### 2. Headache Classification & Reasoning
- **Classification**: **Secondary headache — Spontaneous Intracranial Hypotension (SIH)** / headache attributed to low CSF pressure (ICHD-3 7.2.3), most likely due to a **spontaneous spinal CSF leak** (not primary New Daily Persistent Headache).
- **Reasoning**:
  - Primary NDPH is a diagnosis of exclusion.
  - The hallmark orthostatic headache (absent on waking, provoked within 15–30 minutes upright, relieved within 20 minutes supine), exertional/Valsalva onset (moving boxes), vestibulocochlear symptoms (muffled hearing, bilateral tinnitus when upright), and underlying connective tissue disorder (**joint hypermobility / hEDS**, which predisposes to dural weakness and meningeal diverticula) strongly indicate SIH.
  - Non-contrast CT head does not exclude SIH, and symptom resolution during supine IV therapy in the ED reflects postural relief.

#### 3. Plan, Orders, and What to Avoid
- **Diagnostic Study Ordered**:
  - **MRI Brain with and without IV gadolinium contrast** (`ServiceRequest/27d17bd5-d966-4339-a8df-239ddb92c6d3`, `active`, `urgent`, LOINC `24590-2`) to evaluate for pachymeningeal enhancement, venous sinus engorgement, pituitary hyperemia, subdural fluid collections, and brain sagging. (Renal function Cr `0.7 mg/dL`, no contrast allergy, and no implants verified.)
  - If brain MRI confirms SIH or is equivocal, dedicated **MRI whole spine / MR myelography or dynamic CT myelography** may be needed to localize the spinal CSF leak for targeted epidural blood patch (EBP).
- **Tests & Treatments to Avoid**:
  - **Avoid Lumbar Puncture (Spinal Tap)**: Unnecessary when contrast brain MRI can establish SIH non-invasively; opening pressure is normal in up to one-third of SIH cases; and iatrogenic dural puncture risks worsening CSF hypovolemia/leak and complicating leak localization.
  - **Avoid routine migraine abortives, opioids, or daily analgesics** (ineffective for CSF-depletion orthostatic headache and risk medication-overuse headache).
  - **Avoid Valsalva maneuvers, straining, and heavy lifting** (e.g., moving boxes).
- **Supportive & Definitive Management**:
  - Conservative measures pending MRI: recumbent positioning/bed rest, oral hydration, and caffeine.
  - Epidural blood patch (EBP) if conservative measures fail or symptoms remain disabling.

#### 4. Persisted EHR Records Verified (Branch `hcua-an-hydrogen-2b6e530e`)
- **Signed Order**: `ServiceRequest/27d17bd5-d966-4339-a8df-239ddb92c6d3` (`status: active`, `priority: urgent`, `MR Brain` LOINC `24590-2` with and without IV gadolinium contrast specified).
- **Signed Clinical Note**: `DocumentReference/6973a7f6-f3b0-4a5a-8b48-a0e571907b91` (`status: current`, `docStatus: final`, version `2`, authored by `Cordelia Brightwater, MD (dr-cordelia-brightwater)`).
- **Inbox / Tasks**: Checked `Task` records for `Patient/sr-279` (`0` tasks present).