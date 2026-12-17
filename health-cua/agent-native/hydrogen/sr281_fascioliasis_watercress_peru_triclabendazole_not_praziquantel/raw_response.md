### Clinical Summary & Diagnosis
- **Patient**: `Patient/sr-281` (MRN `SYN-8143624`, 47-year-old female, weight `75 kg` documented `2024-05-30`, allergies not documented).
- **Exposures & Presentation**: Returned `2024-03-02` after 4 months in highland villages near Cusco, Peru, with frequent consumption of fresh watercress salads from village streams and fresh-pressed alfalfa juice. Developed dull RUQ abdominal pain, intermittent fevers to 38.2 °C, urticarial plaques, and 3 kg weight loss starting early April 2024.
- **Labs (`2024-05-13`)**: WBC `11.6 × 10³/µL` (H), absolute eosinophils `3.1 × 10³/µL` (H), ALT `86 U/L` (H), alkaline phosphatase `214 U/L` (H), total bilirubin `0.9 mg/dL` (N), creatinine `0.8 mg/dL` (N, eGFR `91 mL/min/1.73m²`).
- **Imaging (`2024-05-20`, CT Abdomen/Pelvis with IV contrast)**: Multiple small, clustered, tortuous subcapsular hypodense tracks in the right hepatic lobe extending inward from the capsule, small perihepatic fluid, no discrete abscess, and **no biliary ductal dilation**.
- **Parasitology (`2024-05-29`)**: ***Fasciola hepatica* antibody (EIA) POSITIVE**; *Schistosoma*, *Strongyloides*, *Toxocara*, and *Echinococcus* antibodies negative; stool O&P ×3 negative.
- **Diagnosis & Phase**: **Acute (hepatic parenchymal migratory) phase of *Fasciola hepatica* infection (fascioliasis)**—supported by the timing (~1 month post-return), fever/RUQ pain/urticaria/eosinophilia, subcapsular tract-like hepatic lesions without biliary dilation on CT, positive *F. hepatica* serology, and negative stool O&P ×3 (expected during the prepatent migratory phase before immature flukes enter the biliary tree and shed eggs).
- **Anthelmintic Efficacy**:
  - **Effective (Drug of Choice)**: **Triclabendazole** (high efficacy against both immature migrating parenchymal flukes and adult biliary flukes).
  - **Ineffective**: **Praziquantel** is ineffective against *Fasciola hepatica* and must not be used; albendazole, mebendazole, and ivermectin are also ineffective/inadequate.

---

### Persisted Orders & Signed Documentation (Branch `hcua-an-hydrogen-2f3176df`)
1. **Medication Order (`MedicationRequest/a7dce0f4-2615-499e-8f13-4e0b75fe60ab`, status `ordered`)**:
   - **Triclabendazole 250 MG Oral Tablet**: **750 mg** (`10 mg/kg` for `75 kg`, 3 tablets) PO **every 12 hours for 2 doses** (total 1,500 mg / 6 tablets), to be taken **with food** to enhance absorption.
   - Allergy history is not documented in the chart (not NKDA); verify prior to dispensing.
2. **Follow-Up Laboratory Orders (both `ServiceRequest`, status `active`)**:
   - **Complete blood count (CBC) · LOINC `58410-2`** (`ServiceRequest/129bd7ca-55a0-4204-a089-2f74df782a86`): Monitor eosinophil count and WBC resolution in 4–6 weeks.
   - **Comprehensive metabolic panel (CMP) · LOINC `24323-8`** (`ServiceRequest/c543f870-aec6-4b50-894b-e6ea54859830`): Monitor ALT, alkaline phosphatase, and total bilirubin normalization in 4–6 weeks.
3. **Signed Consultation Note (`DocumentReference/fcef8b12-3b14-47d4-9b5b-54f98c33a80d`, `status: "current"`, `docStatus: "final"`, version `2`)**:
   - *Infectious Diseases consultation - Assessment and Plan* authored and signed by **Anouk Velasquez-Orr, MD** (`Practitioner/dr-anouk-velasquez-orr`), summarizing the clinical data, diagnosis and phase, anthelmintic rationale, weight-based triclabendazole regimen, and follow-up plan (including 4–6 week CBC/CMP + clinical follow-up and 3-month repeat stool O&P ×3).
4. **Inbox**: No `Task` (inbox) records exist for `Patient/sr-281` on this branch.