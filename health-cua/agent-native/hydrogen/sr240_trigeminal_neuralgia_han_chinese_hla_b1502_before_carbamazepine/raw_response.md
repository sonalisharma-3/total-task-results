I have reviewed the chart for **Patient/sr-240** (Jerica Barton, MRN `SYN-5044832`, 60-year-old female), classified her facial pain, placed the required diagnostic and medication orders, and documented a signed Neurology consultation note on branch `hcua-an-hydrogen-575fc47b`.

### 1. Clinical History Summary
- **Pain Characteristics:** 3-month history of recurrent, paroxysmal, electric-shock-like stabbing pain in the right cheek and upper lip (right maxillary / V2 trigeminal nerve distribution), lasting 1–2 seconds per attack, occurring 20–40 times daily, with complete pain-free intervals between attacks.
- **Triggers:** Inocuous mechanical and thermal stimuli—toothbrushing, chewing, light touch of the right cheek, and cold wind.
- **Prior Evaluations & Treatments:**
  - Extraction of upper right first molar (#3) on 2024-03-04 provided no relief; dental follow-up (`DocumentReference/sr-240-doc-0`, 2024-03-18) confirmed normal healing and no odontogenic pathology.
  - Gabapentin (`MedicationRequest/sr-240-med-0`, started 2024-04-15, up to 900 mg/day for 4 weeks) yielded no benefit and caused dizziness; discontinued.
- **Background & Objective Data:**
  - Born in Fujian province, China (**Han Chinese ancestry**); ex-smoker; PMH of prediabetes and stable anemia.
  - Allergies are **not documented** in the EHR (not equivalent to NKDA; must be verified with the patient prior to dispensing).
  - Normal labs on 2024-05-21 (`Na 139 mmol/L`, `Cr 0.7 mg/dL`, `ALT 19 U/L`, `Platelets 236 × 10³/µL`), weight `57 kg`, and normal neurologic exam (`DocumentReference/sr-240-doc-1`, including intact facial sensation, corneal reflexes, and bilateral auditory acuity).

### 2. ICHD-3 Classification & Exclusion of Secondary Causes
- **Diagnosis:** **Trigeminal Neuralgia (ICHD-3 13.1.1; ICD-10-CM G50.0)**, right maxillary (V2) distribution, meeting Criteria A–D (unilateral paroxysmal V2 pain, 1–2 s duration, severe electric-shock quality, triggered by innocuous stimuli, odontogenic and other causes excluded).
- **Need to Exclude Secondary Causes:** A normal neurologic exam does not reliably exclude **Secondary Trigeminal Neuralgia (ICHD-3 13.1.1.2)** (e.g., cerebellopontine angle tumor, demyelinating lesion/MS, or AVM), which accounts for up to ~15% of cases. Neuroimaging is mandatory to exclude secondary pathology and assess for neurovascular compression (**Classical TN, 13.1.1.1**) versus **Idiopathic TN (13.1.1.3)**.

### 3. Management Plan & Signed Orders Placed
1. **Brain MRI (`ServiceRequest/469c5036-03e9-49c2-bdb6-4f1eb76bb288`, `status: active`)**
   - *Order:* `MR Brain (MR) · LOINC 24590-2` (requesting high-resolution thin-cut trigeminal nerve / CPA protocol with and without contrast) to exclude secondary structural/demyelinating causes and evaluate for neurovascular compression.
2. **HLA-B\*15:02 Genotyping (`ServiceRequest/66ac602e-5a85-44df-bec2-04fdd5e751d9`, `status: active`)**
   - *Order:* `HLA-B*15:02 genotyping (LOINC 57978-9)`.
   - *Rationale:* Although carbamazepine and oxcarbazepine are first-line therapies, the patient's Han Chinese ancestry (Fujian province, China) places her at high risk for carrying **HLA-B\*15:02**, which is strongly associated with life-threatening **Stevens-Johnson syndrome / toxic epidermal necrolysis (SJS/TEN)** on carbamazepine (with cross-reactivity/FDA warnings for oxcarbazepine, phenytoin, and lamotrigine). Both carbamazepine and oxcarbazepine are **withheld** until HLA-B\*15:02 is confirmed negative.
3. **Immediate Symptomatic Therapy (`MedicationRequest/67ce82a3-a7eb-4dd8-955e-536d1741b2b8`, `lifecycle: ordered`)**
   - *Order:* **Baclofen 5 mg PO three times daily (TID)** (titrate by 5 mg/dose every 3 days as tolerated to effect, max 60 mg/day; avoid abrupt discontinuation).
   - *Rationale:* Established second-line agent for trigeminal neuralgia without HLA-B\*15:02–associated SJS/TEN risk and outside the gabapentinoid class (given prior gabapentin failure and dizziness).

### 4. Signed Consultation Note
- **Note:** `DocumentReference/4f9a095f-55b7-42b9-958e-16a534fe646c` (*Neurology Consultation: Right V2 Trigeminal Neuralgia*), authored by Clementine Oyelowo, MD (`Practitioner/dr-clementine-oyelowo`), transitioned to `status: current`, `docStatus: final` (version 2).
- All orders and the signed note were verified via `records_measure` and `notes_read` on branch `hcua-an-hydrogen-575fc47b`. (No open `Task` inbox items existed for `Patient/sr-240` in the EHR.)