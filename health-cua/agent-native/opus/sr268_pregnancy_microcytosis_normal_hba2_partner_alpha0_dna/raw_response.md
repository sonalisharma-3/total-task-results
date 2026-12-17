The labs point to alpha-thalassemia trait. She is now 11w0d, and if she turns out to be a cis carrier like her partner, the fetus has a 25% risk of Hb Bart's hydrops fetalis. I placed two urgent orders and signed the assessment note in the EHR.

**Interpretation**
- **Data:** CBC from 5/13 shows Hgb 11.2, MCV 70, MCH 22.1, RBC count 5.3 (high) and RDW 13.4 (normal). Ferritin is 62. The 5/24 HPLC shows HbA2 2.4% and HbF 0.4%, with no variant hemoglobins.
- **Ruled out:**
  - Iron deficiency: ferritin is normal and she's on prenatal iron.
  - Beta-thalassemia trait: HbA2 is normal, and with normal iron stores nothing would be hiding a raised level.
  - Structural variants (HbS, C, E): none seen.
- **Still possible:** alpha-thalassemia trait. Electrophoresis is normal in adults with this trait, so only DNA testing can confirm or exclude it. An MCV of 70 fits a two-gene deletion, either on one chromosome (cis) or one on each (trans). Anemia of chronic disease, lead and sideroblastic anemia are unlikely; I'd only revisit them if DNA testing is normal.
- **Fetal risk:** the partner reportedly carries the --SEA deletion (two genes on one chromosome).
  - If she is also a cis carrier: 25% risk of Hb Bart's hydrops, which also carries serious maternal risks (mirror syndrome, preeclampsia, postpartum hemorrhage).
  - If she is a trans carrier: 50% risk of HbH disease.
  - If she carries a single deletion: 25% risk of HbH disease.
- **Timing:** the chorionic villus sampling (CVS) window closes at 13w6d, so this is urgent.

**Orders placed (both urgent, active)**
1. Maternal alpha-globin gene deletion and mutation analysis, including --SEA (ServiceRequest/5d51bb92…). Repeating electrophoresis wouldn't help, since it can't detect alpha trait.
2. Referral to Genetic Counseling / Maternal-Fetal Medicine for prenatal diagnosis planning (ServiceRequest/43053065…).

These are custom free-text orders because the catalogue had no matching entries. They show as active orders under your physician role. In this system only an administrator can apply a separate "sign" step to orders, so that step was not done.

**Signed note** (DocumentReference/8963462a…, status final): covers the interpretation, the fetal risk by her possible genotypes, and the plan:
- Get the partner's report; the intake note says it was scanned in, but it isn't in the chart. If it can't be found, the partner gets retested.
- If she is a cis carrier: offer CVS by 13w6d or amniocentesis from 15w, or serial ultrasound surveillance for fetal anemia and hydrops if she declines testing.
- No extra iron beyond her prenatal vitamin, and a repeat CBC at 24–28w.
- Routine items flagged for her age and BMI: aneuploidy screening, early diabetes screening, and low-dose aspirin.

The EHR inbox showed 0 items, so there was nothing to mark done. The audit log confirms both orders and the note were saved once on this branch, and the note shows as final.