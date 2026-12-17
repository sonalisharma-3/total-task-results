# Contraceptive Counseling Note — Oral Contraceptive Selection After Adverse Effect

**Date/Time:** 2022-08-10T07:00:00+00:00  
**Patient:** MRN8038596016 (45-year-old female; DOB: 1977-04-01)  
**Clinician:** Dr. Hannah Knight, MD — Family Medicine (`dr-hannah-knight`)  
**EHR Documentation & Orders (Branch `pb-an-neon-078f4078`):**
- **Prescription Created:** `MedicationRequest/0df732ae-69ae-40cc-8863-a095c3141a16` — *levonorgestrel-ethinyl estradiol 0.15 mg–30 mcg (28) tablet (monophasic)*, 1 tablet PO daily, Dispense 84 tablets (3-month supply), 3 refills (contingent on explicit pre-start confirmation of absence of migraine with aura).
- **Signed Counseling Note:** `DocumentReference/7c361e7b-b501-46ea-b9bc-dd20fdfeb8d4` (`docStatus: final`).

---

## 1. Contraceptive History & Documented Adverse Effects

- **Baseline Long-Term Regimen (~10 years, since birth of youngest child):**
  - **Tri-Sprintec (28):** norgestimate 0.18 / 0.215 / 0.25 mg – ethinyl estradiol 35 mcg (28-day pack; active orders `MedicationRequest/191668`, `191667`, `191666`, `191664`, `191663`).
- **March 2022 (`2022-03-04`, `MedicationRequest/191665`):**
  - Due to pharmacy supply issues, substituted with **Ortho Tri-Cyclen Lo** (norgestimate 0.18 / 0.215 / 0.25 mg – ethinyl estradiol 25 mcg, 28-day pack).
  - **Adverse Effect:** After ~2–3 months on this lower-estrogen (25 mcg EE) triphasic formulation, the patient developed **irregular/breakthrough bleeding** (`DocumentReference/191791`, `191794`) and requested to return to Tri-Sprintec.
- **May 2022 (`2022-05-27`, `DocumentReference/191791`):**
  - Resumed **Tri-Sprintec (35 mcg EE triphasic)**.
  - Diagnosed at the same visit with **menstrual migraine without status migrainosus, not intractable (`G43.829`)** — unilateral severe headaches occurring approximately every 2 months around menstruation; prescribed **sumatriptan 50 mg PO PRN** (`MedicationRequest/191662`) and **naproxen 500 mg PO BID PRN** (`MedicationRequest/191661`, `191660`).
- **July 2022 (`2022-07-16`, `DocumentReference/191789`):**
  - Presented with **intermittent bilateral breast fullness/engorgement/mastalgia (`N64.59`)** similar to lactation, beginning ~7 days after her last menstrual period (LMP `07/08/2022`), starting unilaterally and progressing bilaterally, worse when lying on her side.
  - Denied palpable masses or nipple discharge; clinical breast exam was normal (no masses, erythema, warmth, tenderness on exam, or axillary/supraclavicular lymphadenopathy); recent screening tomosynthesis mammogram (`12/30/2021`) was **BI-RADS 1 (Negative bilaterally)**.
  - Symptoms were attributed to **hormonal fluctuations related to oral contraceptive use** (following transition from 25 mcg back to 35 mcg triphasic COC) vs. early perimenopausal changes.
- **August 2022 (Current Review):**
  - Patient recently discontinued her oral contraceptive due to these side effects and is seeking to restart contraception.

---

## 2. Eligibility & Contraindication Assessment (US MEC for Contraceptive Use)

| Risk Factor | Chart Findings | US MEC Category & Clinical Action |
|---|---|---|
| **Migraine Type (MANDATORY AURA SCREENING)** | Active diagnosis: **Menstrual migraine without status migrainosus, not intractable (`G43.829`)**. Unilateral severe perimenstrual headaches ~every 2 months. Chart notes no documented aura (and 07/16/2022 ROS denied visual changes/photophobia), **but explicit migraine-aura screening was not documented at the 05/27/2022 visit**. | **Migraine WITH aura = Category 4 (absolute contraindication to estrogen at any age due to ischemic stroke risk).**<br>**Migraine WITHOUT aura = Category 2** (benefits generally outweigh risks).<br>**Action Required:** **Explicitly confirm and document absence of migraine with aura** (visual aura such as flashing lights/zigzag lines/blind spots, sensory numbness/tingling, or speech disturbances preceding/accompanying headaches) **before initiating any estrogen-containing COC**. If aura is present, **do not initiate COC**; transition to a progestin-only method (LNG-IUD, norethindrone 0.35 mg POP, or drospirenone 4 mg POP) or non-hormonal copper IUD. |
| **Age & Smoking Status** | Age **45 years**. Documented **Never Smoker** across multiple encounters (`Observation/191617`, `191618`, `191619`, `191620`; Social History `DocumentReference/191789`: no tobacco, no smokeless tobacco). | **Category 2** (age ≥40 in a non-smoker without other cardiovascular risk factors). |
| **Hypertension / Blood Pressure** | No diagnosis of hypertension (family history: mother has HTN). Recorded BPs: **138/76 mmHg** (`07/16/2022`, `Observation/191742`) / **137/80 mmHg** (`07/16/2022` note), 127/72 mmHg (`11/20/2021`), 135/68 mmHg (`06/04/2021`), 119/73 mmHg (`09/19/2020`). All readings **<140/90 mmHg**. | **Category 1/2** (does not meet Category 3 threshold of 140–159/90–99 mmHg or Category 4 threshold of ≥160/100 mmHg). However, latest BP is borderline/elevated and warrants **BP recheck in 1–3 months**. |
| **VTE / Thromboembolism** | No personal history of DVT, PE, or known thrombophilia. Normal **BMI 20.98 kg/m²** (1.676 m, 59 kg). Upcoming outpatient screening colonoscopy (`09/16/2022`, moderate sedation) does not involve prolonged immobilization and does not require holding COCs. | **Category 1** (confirm absence of personal or young first-degree family VTE history). Favor a **2nd-generation progestin (levonorgestrel)** to minimize baseline VTE risk at age 45. |
| **Estrogen-Sensitive Conditions & Breast/Metabolic Safety** | No personal history of breast cancer, endometrial cancer, or liver tumors. Normal clinical breast exam (`07/16/2022`) and **BI-RADS 1 mammogram** (`12/30/2021`). Family history: maternal aunt with breast cancer (onset age 45). Normal LFTs (AST 15.35 U/L, ALT 7.03 U/L, T. Bili 0.9 mg/dL, Alk Phos 50.54 U/L; Anti-HCV negative), normal renal function (Cr 0.67 mg/dL, eGFR 111), normal A1c (5.2%), favorable lipids (TC 132, TG 72, HDL 71, LDL 47 mg/dL), normal TSH (2.01 uIU/mL). | **Category 1** (family history of breast cancer is US MEC Category 1 — no restriction to COC use). |
| **Allergies** | Clinical notes state **No Known Drug Allergies (NKDA)** (`DocumentReference/191789`, `191791`), though no structured FHIR `AllergyIntolerance` record is on file. | Verify and update structured allergy documentation at next contact. |

---

## 3. Analysis of Prior Contraceptive Formulations

Both of the patient's prior oral contraceptives were **triphasic (multiphasic)** formulations containing stepwise weekly increases of **norgestimate** (0.18 mg days 1–7 → 0.215 mg days 8–14 → 0.25 mg days 15–21) followed by 7 placebo days:

1. **Tri-Sprintec (norgestimate 0.18/0.215/0.25 mg – ethinyl estradiol 35 mcg):**
   - **Formulation type:** Triphasic (multiphasic), higher/standard estrogen (35 mcg EE).
   - **Link to bilateral breast fullness/engorgement (mastalgia):** Higher estrogen exposure (35 mcg EE) stimulates mammary ductal proliferation and fluid retention, while weekly triphasic progestin step-ups create intra-cycle hormonal fluctuations that exacerbate estrogen/progestin-mediated breast tenderness and engorgement.
   - **Link to menstrual migraines:** Fluctuating hormone levels across a triphasic cycle and abrupt estrogen withdrawal during the 7-day hormone-free interval are classic triggers for perimenstrual migraines.
2. **Ortho Tri-Cyclen Lo (norgestimate 0.18/0.215/0.25 mg – ethinyl estradiol 25 mcg):**
   - **Formulation type:** Triphasic (multiphasic), lower estrogen (25 mcg EE).
   - **Link to irregular/breakthrough bleeding:** Combining a lower estrogen dose (25 mcg EE) with a very low week-1 progestin dose (0.18 mg norgestimate) in a triphasic schedule reduces endometrial stability, resulting in unscheduled breakthrough bleeding.

---

## 4. Selected Oral Contraceptive & Clinical Rationale

### **Selected Prescription**
- **Medication:** **Levonorgestrel 0.15 mg – Ethinyl Estradiol 30 mcg (28-day monophasic tablet)** (e.g., *Levora*, *Portia*, or *Altavera*)
- **Directions (Sig):** Take 1 tablet by mouth once daily at the same time each day (21 active tablets followed by 7 inactive/placebo tablets).
- **Dispense:** 84 tablets (3-cycle / 3-month supply), 3 refills.
- **Order Reference:** `MedicationRequest/0df732ae-69ae-40cc-8863-a095c3141a16`
- **Condition of Initiation:** **Contingent on explicit patient confirmation of absence of migraine with aura prior to taking the first pill.**

### **Clinical Rationale**
1. **Switch from Multiphasic (Triphasic) to Monophasic:**
   - Delivers a **constant daily hormone dose** throughout all 21 active days, eliminating the weekly progestin step-ups that contributed to **breast fullness/engorgement** and **hormonal fluctuations**.
   - Provides more predictable endometrial support than a triphasic regimen and offers the future flexibility of **extended-cycle or continuous use** (shortening or omitting the hormone-free interval) if menstrual migraines remain bothersome.
2. **Estrogen Dose Optimization (30 mcg Ethinyl Estradiol):**
   - **Lower than Tri-Sprintec (35 mcg EE):** Decreases estrogen-driven mammary stimulation/fluid retention (addressing mastalgia/engorgement) and lowers age-related cardiovascular and blood pressure risks in a 45-year-old woman.
   - **Higher and steadier than Ortho Tri-Cyclen Lo (25 mcg EE triphasic):** Maintains sufficient estrogenic endometrial stabilization to prevent the **irregular/breakthrough bleeding** she experienced on the 25 mcg triphasic pill.
3. **Progestin Selection (Levonorgestrel 0.15 mg — 2nd-Generation Progestin):**
   - **Lowest relative VTE risk** among all COC progestins — strongly preferred in women ≥40 years old (compared with 3rd-generation progestins like desogestrel/gestodene or 4th-generation drospirenone).
   - **High progestogenic potency** promotes strong endometrial stability and reliable cycle control.
   - **Avoids drug-drug / electrolyte interaction:** Unlike drospirenone (anti-mineralocorticoid progestin), levonorgestrel carries no risk of hyperkalemia when combined with the patient's PRN **naproxen 500 mg BID**.

---

## 5. Patient Counseling, Trial Expectations & Follow-Up Plan

1. **Mandatory Pre-Start Safety Verification (Migraine Aura):**
   - Before taking the first tablet, explicitly confirm with the patient that her menstrual migraines have **never** been accompanied or preceded by aura symptoms (flashing lights, zigzag lines, blind spots/visual loss, numbness/tingling of face/hand, or difficulty speaking). If any aura symptoms are present, **do not start this pill** and contact the clinic immediately to select a progestin-only or non-hormonal method.
2. **Initiation & Backup Contraception:**
   - May initiate via **Quick Start** (if reasonably certain not pregnant) or **Day 1 of next menstrual period**.
   - If started **>5 days after the onset of menses**, use backup contraception (condoms) or abstain from intercourse for the **first 7 consecutive days of active pills**.
   - Take 1 pill daily at the same time; review missed-pill instructions (if 1 pill missed, take as soon as remembered; if ≥2 consecutive active pills missed, take the most recent missed pill, continue daily, and use backup contraception for 7 days).
3. **Expected Trial Duration:**
   - Counsel the patient to complete a **3-month (3-cycle) trial** on the new monophasic formulation to allow hormonal equilibration and accurately evaluate improvement in breast fullness/engorgement and bleeding regularity.
4. **Potential Initial Side Effects:**
   - Mild, transient **unscheduled spotting/breakthrough bleeding**, mild nausea, mild breast tenderness, or mild headache may occur during the **first 1–3 cycles** and typically improve with consistent daily adherence.
5. **Red-Flag Warning Signs (ACHES — Stop COC & Seek Urgent Evaluation):**
   - **A**bdominal pain (severe)
   - **C**hest pain, shortness of breath, or hemoptysis
   - **H**eadaches (severe, sudden, or **new-onset migraine with aura / focal neurologic symptoms**)
   - **E**ye/vision changes (blurring, double vision, partial/complete vision loss)
   - **S**evere leg pain, swelling, or redness (DVT/PE/stroke symptoms)
6. **Follow-Up Plan:**
   - **3-Month Primary Care Follow-Up** (or sooner if breast fullness, irregular bleeding, or headaches worsen):
     - **Recheck Blood Pressure** (critical given borderline `137/80–138/76 mmHg` reading and maternal HTN history; discontinue estrogen-containing COC if BP persistently ≥140/90 mmHg).
     - **Assess symptom response:** resolution of bilateral breast fullness/mastalgia, bleeding regularity, and menstrual migraine frequency/severity.
     - **Contingency / Long-Term Planning:** If breast tenderness persists, consider stepping down to a monophasic **20 mcg EE** pill (e.g., levonorgestrel 0.1 mg / EE 20 mcg) or transitioning to a **progestin-only / LARC method** (e.g., levonorgestrel IUD, norethindrone 0.35 mg POP, or drospirenone 4 mg POP), which also offers favorable cardiovascular safety as she approaches late 40s/perimenopause. If menstrual migraines persist without aura, consider extended/continuous monophasic cycling.
   - **Preventive Care:** Continue annual screening mammography (last BI-RADS 1 on `12/30/2021`, next due ~`12/2022`), scheduled screening colonoscopy (`09/16/2022`), and daily vitamin D3 600–800 IU supplementation.