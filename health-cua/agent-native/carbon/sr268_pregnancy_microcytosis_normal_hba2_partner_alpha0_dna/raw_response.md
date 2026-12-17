# Clinical Assessment & Management Plan: Microcytosis in Pregnancy (Patient SYN-0133904 / `Patient/sr-268`)

**Date/Time:** 2024-06-03 15:00 UTC  
**Clinician:** Celestine Vargheese, MD (`Practitioner/dr-celestine-vargheese`), Academic Prenatal Clinic  
**Patient:** 37-year-old female (DOB 1986-11-08), G1P0 at **11 weeks 0 days** gestation (dated 8w0d by CRL on 2024-05-13; EDD 2024-12-23)

---

## 1. Data Review

- **Gestational Age & Maternal History:** 11 weeks 0 days intrauterine pregnancy. Asymptomatic; negative history for heavy menses or blood loss; lacto-ovo vegetarian diet; taking a daily prenatal multivitamin containing 27 mg elemental iron and 0.8 mg folic acid. Personal carrier status unknown and no known family history of anemia.
- **Partner History:** Documented carrier of a *cis* two-gene $\alpha$-globin deletion on one chromosome ($\alpha^0$-thalassemia trait, `--SEA/aa` genotype) per 2020 outside physician report scanned into the chart.
- **CBC Indices (2024-05-13):**
  - **Hemoglobin:** 11.2 g/dL (normal for first trimester $\ge 11.0$ g/dL)
  - **RBC Count:** $5.3 \times 10^6/\mu\text{L}$ (**High**; ref 3.9–5.2)
  - **MCV:** 70 fL (**Markedly Low**; ref 80–100)
  - **MCH:** 22.1 pg (**Low**; ref 27–33)
  - **RDW:** 13.4% (Normal; ref $\le 14.5\%$)
  - **Mentzer Index (MCV/RBC):** $70 / 5.3 = 13.2$ (uniform microcytosis/hypochromia with compensatory erythrocytosis and normal RDW, classic for thalassemia trait)
- **Iron Studies (2024-05-13):**
  - **Serum Ferritin:** 62 ng/mL (Normal/replete iron stores; ref 15–150 ng/mL)
- **Hemoglobin Electrophoresis by HPLC (2024-05-24):**
  - **Hb A:** 97.2% (ref 95.0–98.0%)
  - **Hb A2:** 2.4% (ref 2.0–3.5%)
  - **Hb F:** 0.4% (ref 0.0–2.0%)
  - **Variant Hemoglobins:** None detected.

---

## 2. Clinical Interpretation & Reproductive/Fetal Risk Assessment

### Etiology of Microcytosis
1. **$\alpha$-Thalassemia Trait (Primary / Most Likely Diagnosis):**
   - Marked uniform microcytosis (MCV 70 fL) and hypochromia (MCH 22.1 pg) with elevated RBC count ($5.3 \times 10^6/\mu\text{L}$), normal RDW (13.4%), replete ferritin (62 ng/mL), and normal adult Hb electrophoresis (HbA2 2.4%, HbF 0.4%) is the classic phenotype of **$\alpha$-thalassemia trait**.
   - Critically, **normal adult Hb electrophoresis/HPLC does not rule out $\alpha$-thalassemia trait**, because symmetrical reduction in $\alpha$-globin chain synthesis lowers Hb A, Hb A2, and Hb F proportionally without altering their percentages.
   - Given the degree of microcytosis (MCV 70 fL), a **two-gene $\alpha$-globin defect** is strongly favored—either a ***cis* deletion** (`--/aa`, $\alpha^0$-thalassemia trait such as `--SEA`, `--FIL`, `--MED`, `--THAI`) or a ***trans* deletion** (`-a/-a`, $\alpha^+$-thalassemia trait)—or a **non-deletional $\alpha$-globin mutation** (e.g., Hb Constant Spring, which is unstable and frequently undetected on routine HPLC). A single-gene silent carrier state (`-a/aa`) remains possible though typically yields normal or near-normal MCV.
2. **Excluded / Unlikely Causes:**
   - **Iron deficiency:** Excluded as the driver of microcytosis given ferritin 62 ng/mL, preserved Hb 11.2 g/dL, and normal RDW 13.4%. (Replete iron stores also confirm that HbA2 is not falsely suppressed by iron deficiency.)
   - **Classic $\beta$-thalassemia trait & common structural hemoglobinopathies (Hb E, S, C, D):** Excluded by normal HbA2 (2.4%, well below the $>3.5\%$ threshold) and absence of structural variant peaks on HPLC.
3. **Rare Remaining Possibilities:**
   - Silent/normal-HbA2 $\beta$-thalassemia mutations, coinherited $\delta$ + $\beta$-globin defects (masking HbA2 elevation), or rare hereditary iron-utilization/sideroblastic disorders (clinically unlikely given preserved Hb and erythrocytosis).

### Reproductive & Fetal Risk Assessment
Because the partner is a confirmed `--SEA/aa` (*cis* two-gene deletion) carrier, fetal risk hinges on the maternal *HBA1/HBA2* genotype:
- **If the mother carries a *cis* two-gene deletion (`--/aa`, $\alpha^0$-thalassemia trait):**
  - **25% (1 in 4) risk of Hemoglobin Bart’s hydrops fetalis (`--/--`, four-gene deletion):** Causes profound fetal anemia/hypoxia, severe hydrops fetalis, and high perinatal mortality (requiring specialized intrauterine transfusion center management if continued), as well as major **maternal obstetric risk** including **maternal mirror syndrome** (severe Ballantyne preeclampsia), placentomegaly, preterm delivery, and postpartum hemorrhage. (50% chance of two-gene trait carrier; 25% chance of normal `aa/aa` genotype.)
- **If the mother carries a *trans* two-gene deletion (`-a/-a`), single-gene deletion (`-a/aa`), or non-deletional mutation (e.g., `aCSa/aa`):**
  - **No risk of Hb Bart’s hydrops fetalis (`--/--`)**, because the mother transmits at least one functional $\alpha$-globin gene.
  - **50% risk (if maternal `-a/-a`) or 25% risk (if maternal `-a/aa` or `aCSa/aa`) of Hemoglobin H disease (`--/-a` or `--/aCSa`, three-gene defect):** Causes moderate-to-severe chronic hemolytic anemia (with non-deletional Hb H Constant Spring typically causing more severe transfusion-requiring anemia than deletional Hb H disease).

---

## 3. Management Plan & Completed EHR Actions

Mindful of current gestational timing at **11 weeks 0 days**—directly inside the **first-trimester Chorionic Villus Sampling (CVS) window (10w0d–13w6d)**, prior to second-trimester amniocentesis ($\ge 15\text{w0d}$)—the following orders and clinical documentation were entered in the EHR:

1. **Signed Urgent Lab Order — Maternal Alpha-Globin (*HBA1/HBA2*) Molecular Genetic Testing** (`ServiceRequest/52d32572-57fe-4833-8b0d-35123a1d7a0d`, status: `active`/signed, priority: `urgent`):
   - Expedited DNA analysis including gap-PCR / MLPA deletion/duplication testing for common *cis* and *trans* deletions (`--SEA`, `--FIL`, `--MED`, `--THAI`, `-alpha3.7`, `-alpha4.2`) **and** *HBA1/HBA2* sequencing for non-deletional point variants (e.g., Hb Constant Spring).
2. **Signed Urgent Referral — Prenatal Genetic Counseling / Maternal-Fetal Medicine** (`ServiceRequest/f4b1038f-0e79-4a41-911d-eabef789a90f`, status: `active`/signed, priority: `urgent`):
   - Expedited consultation to counsel the couple on the potential 25% risk of Hb Bart’s hydrops fetalis (and Hb H disease risk) and coordinate time-sensitive prenatal diagnostic testing (**CVS at 10w0d–13w6d** vs. **amniocentesis $\ge 15\text{w0d}$**) once maternal genotyping returns—or immediately if maternal results will not finalize before 13w6d and the patient desires first-trimester diagnosis. If fetal risk is confirmed and invasive testing is declined, MFM will coordinate serial targeted ultrasound surveillance (cardiothoracic ratio, placental thickness, MCA-PSV, and hydrops screening).
3. **Nutritional / Medication Management:**
   - Continue routine daily prenatal multivitamin (27 mg iron, 0.8 mg folic acid).
   - **Avoid empiric high-dose therapeutic iron supplementation**, as iron stores are replete (ferritin 62 ng/mL) and excess iron provides no benefit in thalassemia trait while risking iron overload.
   - Confirm continued avoidance of naproxen sodium during pregnancy.
4. **Clinical Documentation & Inbox:**
   - Comprehensive obstetric progress note documented in the EHR (`DocumentReference/c833ffac-81b1-42c5-b065-03e09a56e6ac`, *"Prenatal Clinic Follow-Up: Microcytosis & Hemoglobinopathy Evaluation"*). EHR inbox verified with 0 pending inbox items.