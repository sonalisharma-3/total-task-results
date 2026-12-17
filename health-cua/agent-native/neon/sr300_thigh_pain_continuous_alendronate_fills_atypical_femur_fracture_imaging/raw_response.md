I have completed the rheumatology and bone health evaluation for **Leonila Lindgren** (`Patient/sr-300`, MRN `SYN-5506238`) on branch `hcua-an-neon-9195dd75` as **Ambrose Nakashima-Doyle, MD** (`Practitioner/dr-ambrose-nakashima-doyle`).

---

### 1. Clinical Assessment

#### Cause of Pain (Not Explained by Hip Osteoarthritis)
- **Diagnosis:** **Suspected bisphosphonate-associated incomplete (impending) atypical subtrochanteric femoral fracture (AFF) of the right femur**, with **possible occult contralateral (left) incomplete AFF**.
- **Key Chart Findings Missed Previously:**
  1. **Radiology Addendum (`DocumentReference/sr-300-doc-0`, 2024-04-26):** Re-review of the 2024-04-22 right hip/pelvis radiographs revealed **new focal lateral cortical thickening ("beaking") of the proximal right femoral shaft ~5 cm below the lesser trochanter** (absent in 2015), with the femoral shaft only partly included.
  2. **Pharmacist Medication Reconciliation (`DocumentReference/sr-300-doc-1`, 2024-05-08):** Despite the clinic EHR listing alendronate as stopped in 2019 for a drug holiday (`MedicationRequest/sr-300-med-0`), mail-order pharmacy dispensing records revealed **~12 years of continuous alendronate 70 mg weekly** (2012 through 2024-04-15 via automatic refill), and the patient confirmed taking one tablet every Sunday.
  3. **Classic Prodromal Clinical Presentation (`DocumentReference/sr-300-doc-2`, `DocumentReference/sr-300-doc-3`):** 3 months of worsening dull, aching **right anterolateral/lateral mid-thigh pain** now present **at night**, tenderness over the lateral right mid-thigh, hip internal rotation failing to reproduce her pain on orthopedic exam, and an **occasional similar ache in the contralateral (left) thigh** (AFFs are bilateral in 25–60% of cases).

#### Osteoporosis Medication Decision
- **DENY renewal and IMMEDIATELY & PERMANENTLY DISCONTINUE alendronate 70 mg weekly.** Instructed the patient to stop taking remaining Sunday tablets immediately and cancel mail-order automatic refills.
- **Avoid all antiresorptive agents** (all bisphosphonates and **denosumab**) and avoid romosozumab (antiresorptive activity and chronic CHF).
- **Continue cholecalciferol 1,000 units daily** (`25-OH-D 34 ng/mL`) and ensure adequate calcium intake (`Ca 9.4 mg/dL`) to support bone healing.
- **Future therapy:** After orthopedic management/stabilization, reassess fracture risk and consider anabolic therapy (e.g., **teriparatide**) if no contraindications.

#### Safe Analgesia, Mobility, and Avoided Agents/Procedures
- **Protected weight-bearing immediately:** Limit weight-bearing on the right leg (walker/crutches, avoid stairs/pivoting/falls) with strict ED precautions for sudden severe thigh pain, snapping/popping, or inability to bear weight.
- **Safe analgesia:** Continue **acetaminophen** strictly **≤3,000 mg/day** (currently 1,000 mg TID; counsel on 2,000–3,000 mg/day cap given age 81 years, weight 61 kg, and avoiding hidden OTC acetaminophen).
- **Explicitly AVOIDED:**
  - **Systemic NSAIDs** (triple contraindication: 2020 ibuprofen-associated bleeding gastric ulcer, CKD stage 3b with Cr 1.42 mg/dL / eGFR 37 mL/min/1.73m², chronic CHF; also potential impairment of fracture healing).
  - **Fluoroscopy-guided right hip intra-articular corticosteroid injection** (pain is not from hip OA; steroids impair bone healing, increase AFF risk, and delay definitive orthopedic stabilization).
  - **Routine opioids** (fall risk in an 81-year-old could convert an incomplete AFF into a complete fracture).
  - **IV gadolinium contrast** (CKD stage 3b, eGFR 37; unnecessary for femur MRI).

---

### 2. Persisted EHR Orders, Safety Updates, & Documentation (Verified)

| Record Type | Reference | Status | Details |
| :--- | :--- | :--- | :--- |
| **Imaging Order (Urgent)** | `ServiceRequest/660cddab-21c4-4226-a0d1-9b5d13b6f891` | `active` | **XR Bilateral Full-Length Femurs (AP and Lateral views)** — evaluate full right femoral shaft for transverse radiolucent fracture line and screen symptomatic left femur. |
| **Imaging Order (Urgent)** | `ServiceRequest/aa3bb544-59d4-477f-a7cf-677efa00d228` | `active` | **MRI Bilateral Femurs without IV Contrast** — evaluate cortical lucency/bone marrow edema bilaterally if radiographs do not already show an obvious fracture line (no contrast due to CKD 3b). |
| **Referral Order (Urgent)** | `ServiceRequest/7b96eaf6-78bf-44d4-9f1d-d744c93d48cf` | `active` | **Urgent Referral to Orthopedic Surgery** — evaluate for prophylactic intramedullary nailing and weight-bearing precautions; explicitly notes **not** to perform hip steroid injection. |
| **Signed Consult Note** | `DocumentReference/76fdbe2b-ca12-4215-a845-880e301d19b7` | `current` / `final` (v2) | **Rheumatology and Bone Health Consultation Note** documenting cause of pain, alendronate discontinuation, avoided agents/procedures, orders placed, and follow-up plan. |
| **Allergy/Intolerance** | `AllergyIntolerance/064c8793-5679-4e36-8457-64cbcefed9e1` | `active` / `confirmed` | **Ibuprofen (and systemic NSAIDs)** — severe intolerance (2020 bleeding gastric ulcer; high criticality). |
| **Problem List Update** | `Condition/f83c140e-e9d4-4521-8630-d17e1e87f095` | `active` / `provisional` | **Suspected incomplete atypical subtrochanteric fracture of right femur (bisphosphonate-associated)** (`ICD-10-CM M84.754A`). |
| **Patient Message** | `Communication/ec5d08cf-de10-460e-8554-35bceffff709` | `completed` | Plain-language instructions (grade 6.4) to stop alendronate immediately, protect weight-bearing, complete urgent imaging/orthopedic follow-up, avoid hip steroid injection/NSAIDs, and seek immediate ED care for red-flag symptoms. |