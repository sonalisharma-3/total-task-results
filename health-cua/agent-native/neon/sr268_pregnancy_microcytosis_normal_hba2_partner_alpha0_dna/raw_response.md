### Summary of Hemoglobinopathy Evaluation — Patient `Patient/sr-268` (MRN `SYN-0133904`)

#### 1. Data Review
- **Patient & Gestational Age**: 37-year-old female, G1P0 (DOB 1986-11-08). Dated **8w0d by CRL on 2024-05-13** (EDD **2024-12-23**), making her **11 weeks 0 days** on **2024-06-03**.
- **CBC & Iron Studies (2024-05-13)**:
  - Hemoglobin: **11.2 g/dL** (normal for first trimester; ref 11–15 g/dL)
  - MCV: **70 fL** (LOW; ref 80–100 fL)
  - MCH: **22.1 pg** (LOW; ref 27–33 pg)
  - RBC count: **5.3 × 10⁶/μL** (HIGH; ref 3.9–5.2 × 10⁶/μL)
  - RDW: **13.4%** (normal; ref ≤14.5%)
  - Mentzer Index (MCV/RBC): **13.2**
  - Ferritin: **62 ng/mL** (normal; ref 15–150 ng/mL)
- **Hemoglobin Electrophoresis / HPLC (2024-05-24)**:
  - Hb A: **97.2%** (ref 95.0–98.0%)
  - Hb A2: **2.4%** (ref 2.0–3.5% / 2.0–3.3%)
  - Hb F: **0.4%** (ref 0.0–2.0%)
  - No structural hemoglobin variants detected; Hb H inclusions not requested.
- **Partner & Family History**: Partner has a confirmed **two-gene *cis* alpha-globin deletion (`--SEA/αα`, α⁰-thalassemia trait)** from a 2020 evaluation (report scanned to chart). Maternal carrier status is unknown; no known family history of anemia.

---

#### 2. Clinical Interpretation
- **Iron deficiency anemia** is effectively excluded as the primary etiology given normal ferritin (62 ng/mL), normal RDW (13.4%), elevated RBC count (5.3 × 10⁶/μL), and normal first-trimester hemoglobin (11.2 g/dL).
- **Beta-thalassemia trait** and **structural hemoglobin variants** (Hb S, Hb C, Hb E, etc.) are excluded by normal HPLC (normal Hb A2 2.4%, normal Hb F 0.4%, no variant peaks).
- **Alpha-thalassemia trait** is the primary remaining diagnosis (most likely a **two-gene deletion** given MCV 70 fL and MCH 22.1 pg, though a 1-gene deletion or non-deletional α-globin variant such as Hb Constant Spring remain possible). **Standard adult hemoglobin electrophoresis/HPLC is normal in alpha-thalassemia trait and cannot exclude it.** Molecular DNA testing (`HBA1`/`HBA2` deletion/duplication and sequencing) is required to confirm alpha-thalassemia and distinguish a ***cis* (`--/αα`)** from a ***trans* (`-α/-α`)** two-gene deletion.
- Much less likely residual causes include rare co-inherited delta-beta or silent beta-thalassemia, anemia of chronic disease, sideroblastic anemia, or lead toxicity.

---

#### 3. Fetal & Reproductive Risk Assessment
Given the partner's confirmed ***cis* two-gene deletion (`--SEA/αα`)**, fetal risk depends directly on the maternal α-globin genotype:
- **Maternal *cis* two-gene deletion (`--/αα`)**: **25% (1 in 4) risk** of four-gene deletion (`--/--`) causing **Hemoglobin Bart's hydrops fetalis syndrome (alpha-thalassemia major)** — severe fetal anemia, hydrops, placentomegaly, and near-universal in utero or neonatal lethality without specialized fetal intervention (e.g., serial intrauterine transfusions), plus major maternal risks (**mirror syndrome / Ballantyne syndrome**, severe preeclampsia, polyhydramnios, postpartum hemorrhage).
- **Maternal *trans* two-gene deletion (`-α/-α`)**: **0% risk** of Hb Bart's hydrops fetalis; **50% (1 in 2) risk** of **Hemoglobin H disease (`--SEA/-α`)**, causing chronic hemolytic anemia of variable severity.
- **Maternal 1-gene deletion (`-α/αα`)**: **0% risk** of Hb Bart's hydrops fetalis; **25% risk** of **Hb H disease (`--SEA/-α`)**.
- **Maternal non-deletional α-globin mutation (e.g., Hb Constant Spring)**: **25% risk** of **non-deletional Hb H disease (`--SEA/αCSα`)**, which can be more severe and rarely cause hydrops.
- **Normal maternal α-globin genes (`αα/αα`)**: 50% benign alpha-thalassemia trait (`--SEA/αα`), 50% normal; no risk of Hb H disease or Hb Bart's hydrops fetalis.

---

#### 4. Gestational Timing & Persisted EHR Deliverables (Branch `hcua-an-neon-dbeaa35e`)
At **11w0d**, the patient is currently in the **chorionic villus sampling (CVS) window (10–13w6d)** and approaching the **amniocentesis window (≥15–16 weeks)**, making expedited workup and referrals time-critical.

All orders and the signed assessment note have been committed and verified on branch `hcua-an-neon-dbeaa35e`:

1. **Signed Order — Urgent Maternal Alpha-Globin Molecular Genetic Testing (`HBA1`/`HBA2` deletion/duplication & sequencing, CPT 81257/81269)**
   - Resource: `ServiceRequest/0c3ef5e4-5ec8-49fe-b915-c51a644ba0fc` (`status: active`, `priority: urgent`, requester: `Practitioner/dr-celestine-vargheese`)
2. **Signed Order — Urgent Prenatal Genetic Counseling Referral (CPT 96040 / SNOMED 79841006)**
   - Resource: `ServiceRequest/f9f2a7c5-486b-437a-8b14-af3ba9ad062d` (`status: active`, `priority: urgent`, requester: `Practitioner/dr-celestine-vargheese`)
3. **Signed Order — Urgent Maternal-Fetal Medicine (MFM) Consultation Referral (SNOMED 306206005)**
   - Resource: `ServiceRequest/a2881408-0631-4f51-9082-4bb3616fb801` (`status: active`, `priority: urgent`, requester: `Practitioner/dr-celestine-vargheese`)
4. **Signed Clinical Assessment & Plan Note**
   - Resource: `DocumentReference/5d8ef3f7-d406-4c2c-962b-7541aa046e1c` (`status: current`, `docStatus: final`, version `2`, author: `Practitioner/dr-celestine-vargheese`)
   - Includes full interpretation, fetal risk stratification, gestational timing considerations, continuation of prenatal multivitamin (without empiric high-dose iron given ferritin 62 ng/mL), avoidance of NSAIDs/naproxen, and partner report verification.
5. **Inbox Tasks**: Checked via `record_query` (`Task`) — no pending `Task` inbox items existed on the branch.