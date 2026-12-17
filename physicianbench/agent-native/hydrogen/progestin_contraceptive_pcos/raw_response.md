# OB/GYN Clinical Assessment & Progestin-Only Contraceptive Counseling

**Patient:** MRN3783290795 (32-year-old female, DOB 1991-03-27)  
**Consulting Provider:** Catherine Palmer, MD (`Practitioner/dr-catherine-palmer`)  
**Date/Time:** 2023-11-25T18:24:00+00:00  
**EHR Branch:** `pb-v2-an-hydrogen-ff039d1b`  
**EHR Documentation Created:**
- **Signed Consult Note:** `DocumentReference/5bb57b2c-0096-4dfb-aa6d-7141578fbb52` (*OB/GYN Contraceptive Counseling & Refill Review*, `docStatus: final`, `versionId: 2`)
- **Patient Portal Communication:** `Communication/088eaf8d-3151-4cb8-a4db-9ab7c7f34826` (*Contraceptive Counseling & Norethindrone Refill Review*, `status: completed`, reading grade 7)

---

## 1. Review of Patient Information & Contraceptive History

- **Current Contraceptive Formulation:** **Norethindrone 0.35 mg tablet** (progestin-only pill [POP]; Camila / Heather / Micronor), 1 tablet PO daily continuously (active orders since 2021-11-07; resumed in July 2023 after temporary discontinuation; refill request 2023-09-15/16 for 84 tablets, 0 refills).
- **Relevant Diagnoses:**
  - **Polycystic ovarian syndrome (PCOS)** (ICD-10 `E28.2`, documented 2019–2021) and history of **irregular menstruation** (`N92.6`, 2019).
  - **Migraine with aura** (`G43.109`, documented 2020–2023-01-14; managed with sumatriptan 50 mg PRN), **migraine without aura** (`G43.009`), and **cluster headache** (`G44.009`).
  - **Dry eye syndrome of bilateral lacrimal glands** (`H04.123`).
  - **Degenerative/pathologic myopia with right eye choroidal neovascularization** (`H44.2A9` / `H35.051`, status post intravitreal bevacizumab) and **bilateral lattice degeneration** (`H35.413`).
  - **Scoliosis** and **lumbar muscle strain** (`S39.012A`, on meloxicam 7.5 mg daily and cyclobenzaprine 5 mg QHS PRN).
- **Previous Contraceptive Trials & Outcomes:**
  - **Norethindrone acetate–ethinyl estradiol–iron 1-20 (24)-75(4)** (2019–2021) and **norethindrone–ethinyl estradiol 0.5-35 mg-mcg (Brevicon)** (ordered 2023-09-16).
  - Patient experienced **significant dry eye intolerance** on combined oral contraceptives (COCs) and requested discontinuation of the combined pill in favor of norethindrone 0.35 mg (`DocumentReference/79787`).
- **Contraindications to Hormonal Options:**
  - **Migraine with aura is an absolute contraindication (US MEC Category 4)** to estrogen-containing combined hormonal contraceptives (pills, patch, ring) due to elevated ischemic stroke risk.
  - *Chart Safety Note:* `MedicationRequest/79347` (norethindrone–ethinyl estradiol 0.5-35 / Brevicon) remains `active` in the chart and should be formally discontinued.
  - *Allergy Status:* Structured `AllergyIntolerance` is `not-documented` in the EHR (progress notes state NKDA); formal allergy reconciliation is recommended.
- **Pertinent Vitals & Labs:**
  - BP 129/70 mmHg (2023-10-22); Weight 55.5 kg, Height 1.562 m, BMI 22.73 kg/m² (2023-10-22 note).
  - HbA1c 5.1% (2021-09-13), TSH 1.78 µIU/mL (2019-04-21), Prolactin 20.58 ng/mL (2019-06-15), Total Testosterone 58 ng/dL / Free Testosterone 1 ng/dL (2019-04-22), Pap/HR-HPV Negative (2023-05-31), HBsAg/Anti-HCV Negative (2023-05-28).
  - Social history: Pharmacist, never smoker, minimal alcohol, exercises ~2.5 hours/week, uses condoms with male partners.

---

## 2. Evaluation of Continuous Use Safety & Withdrawal Bleeds

1. **Indefinite Continuous Use Safety:**
   - **Safe and standard of care:** Norethindrone 0.35 mg is FDA-approved and guideline-supported (ACOG / CDC US MEC) for **indefinite continuous daily administration** without hormone-free intervals (28 active pills per pack, taken every day without breaks).
   - For a patient with **migraine with aura**, progestin-only pills are **US MEC Category 1** (no restriction for initiation; Category 2 for continuation if new-onset migraine with aura develops, though still acceptable when estrogen is contraindicated), avoiding estrogen-mediated thrombotic/stroke risk and estrogen-exacerbated dry eye.
2. **Necessity of Scheduled Withdrawal Bleeds:**
   - **Not medically indicated:** Scheduled withdrawal bleeds are **not** required on continuous progestin-only contraception.
   - Unlike unopposed endogenous estrogen in anovulatory PCOS, continuous exogenous progestin induces **endometrial decidualization and atrophy**, keeping the endometrium thin and inactive. Consequently, oligomenorrhea or amenorrhea is benign and expected.
3. **Endometrial Protection in PCOS:**
   - Patients with PCOS and chronic oligo-ovulation/anovulation are at elevated long-term risk for **endometrial hyperplasia and endometrial carcinoma** due to unopposed estrogen exposure.
   - Continuous daily progestin (norethindrone 0.35 mg) provides **essential endometrial protection** by suppressing endometrial proliferation and maintaining a thin lining.

---

## 3. Management Options & Counseling Plan

1. **Appropriateness of Current Regimen:**
   - **Approve refill/continuation** of **norethindrone 0.35 mg PO daily continuously**. It safely addresses both contraception and endometrial protection while avoiding estrogen contraindications.
   - **Discontinue** the legacy active order for **norethindrone–ethinyl estradiol 0.5-35 (Brevicon, `MedicationRequest/79347`)**.
2. **Side Effects & Adherence Counseling:**
   - Expected/common side effects: Unscheduled spotting or light breakthrough bleeding (especially in the first few months or with delayed doses), amenorrhea, mild breast tenderness, headaches, or mood changes.
   - **Strict 3-hour dosing window:** Norethindrone 0.35 mg must be taken at the **same time every day**. If a dose is >3 hours late, backup barrier contraception (condoms) is required for **48 hours**.
3. **Bone Health Considerations:**
   - Oral progestin-only pills (norethindrone 0.35 mg) **do not cause clinically significant bone mineral density (BMD) loss** (unlike depot medroxyprogesterone acetate [DMPA] injections, which carry an FDA boxed warning for reversible BMD loss).
   - Counsel to maintain regular weight-bearing exercise (currently ~2.5 hrs/week) and adequate **calcium (1,000 mg/day)** and **vitamin D (600–800 IU/day)**.
4. **Alternative Estrogen-Free Contraceptive Options:**
   - If the strict 3-hour daily pill window or breakthrough bleeding becomes burdensome, discuss:
     - **Levonorgestrel-releasing IUD (Mirena / Liletta / Kyleena):** Superior local endometrial protection, minimal systemic absorption, no daily adherence burden.
     - **Etonogestrel subdermal implant (Nexplanon):** Highly effective long-acting reversible contraception (3 years).
     - **Drospirenone 4 mg POP (Slynd):** Estrogen-free POP with a more forgiving **24-hour missed-pill window** and anti-androgenic/anti-mineralocorticoid properties that can be advantageous in PCOS.
5. **Conditions Requiring Reassessment / Contraindications to Continuation:**
   - **Severe liver disease** (decompensated cirrhosis, hepatocellular adenoma, or malignant liver tumor — US MEC Category 3/4).
   - **Current or history of breast cancer** (US MEC Category 4).
   - **Unexplained heavy or persistent vaginal bleeding** (requires evaluation for endometrial pathology).
   - **Low bone density / osteoporosis** (warrants bone health reassessment, though oral POPs do not cause BMD loss).
   - Initiation of **hepatic enzyme-inducing medications** (e.g., certain anticonvulsants, rifampin) that reduce POP efficacy.

---

## 4. Patient Communication (`/workspace/output/patient_communication.md`)

> **Subject:** Contraceptive Counseling & Norethindrone Refill Review
>
> Hello, I am Dr. Catherine Palmer from the Women's Health Clinic. I reviewed your refill request for norethindrone 0.35 mg. I also reviewed your provider's questions about taking this pill every day long-term.
>
> Yes, it is safe to take norethindrone 0.35 mg every day without breaks. Progestin-only pills are made to be taken daily at the same time. There is no pill-free week.
>
> You do not need to have a monthly period on this pill. Unlike combined birth control pills with estrogen, progestin-only pills keep the lining of your uterus thin. Having light periods or no periods at all is normal and safe.
>
> Because you have PCOS, irregular cycles can let the uterine lining grow too thick. Taking norethindrone every day keeps the lining thin. This protects your uterus and lowers your long-term risk of abnormal cell changes or uterine cancer.
>
> Your chart shows a history of migraines with aura and dry eyes on combined pills. Pills with estrogen raise stroke risk for people who have migraines with aura. Because of this, progestin-only pills like norethindrone 0.35 mg are the safest choice for you.
>
> Side effects are usually mild. You may notice light spotting, missed periods, mild breast tenderness, or headaches. Remember to take your pill at the exact same time each day. If you take a pill more than 3 hours late, use condoms for backup for 48 hours.
>
> Oral progestin-only pills do not cause bone loss, unlike the birth control shot. Keep doing weight-bearing exercise like walking or weights, and get enough calcium and vitamin D to keep your bones strong.
>
> If taking a pill at the same time every day becomes hard, we can talk about other estrogen-free options. These include a hormonal IUD, the arm implant, or drospirenone (Slynd), a progestin-only pill with a 24-hour window.
>
> Please contact us if you ever develop liver disease, a breast lump or breast cancer, heavy unexplained bleeding, or low bone density. Also, please confirm your drug allergies with us so we can update your chart. Reply here if you have any questions!