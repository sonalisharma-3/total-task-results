# Hemolysis evaluation: MRN1189536311

The note and four orders are saved in the EHR on the practice branch, and I re-read them from the record to confirm. The note is still an **unsigned draft** (`DocumentReference/65e89d40-ad4c-433d-87b4-ae6e9413e638`, Consult note) and needs your sign-off. Below is the full text of the note for `/workspace/output/hemolysis_evaluation_note.txt`.

---

```
HEMATOLOGY CONSULT NOTE – HEMOLYTIC ANEMIA EVALUATION
Date: 2023-09-26 07:00 UTC | Author: Jessica Edwards, MD, Hematology (Practitioner/dr-jessica-edwards)
Patient: MRN1189536311, 50-year-old male | Referred by primary care after a hemolysis lab panel was flagged

HISTORY (from chart review; primary care note 2023-09-21)
- Preventive visit, no complaints. Denies chest pain and shortness of breath.
- ENDURANCE RUNNER: ran 8 miles just before the 9/21 visit. Does long runs about every
  other day, plus 30-minute runs 5 days a week.
- Past history: anemia (07/2011); a short-lived bilirubin rise (07/2011) that was normal
  on repeat; hyperlipidemia; high lipoprotein(a); raised blood pressure readings without
  a hypertension diagnosis; overweight; anxiety; insomnia.
- Colonoscopy 06/2022: 3 adenomatous polyps removed. Next colonoscopy due 07/2025.
- Medications: atorvastatin 40 mg daily, cetirizine. No oxidant drugs, no new drugs.
- Allergy: penicillins (reaction unknown), per the primary care note. This is NOT in the
  structured allergy list and needs to be reconciled.
- Alcohol about 1–3 drinks a week. Never smoked. No drug use.
- Exam (9/21): no jaundice of the eyes, no pallor, no enlarged liver or spleen.
  BP 118/80 (149/69 also recorded), HR 71, SpO2 98%.

LABS (the record stores no reference ranges; standard adult male ranges used)
- CBC 9/22: Hgb 12.75 g/dL (mildly low), Hct 37.9%, MCV 98 (high-normal), MCH 33.3,
  MCHC 33.85 (normal), RDW 11.7% (normal), WBC 6.18, Plt 236, nucleated RBCs 0.
- Haptoglobin <30 (LOW)
- LDH 270 U/L (upper-normal to slightly high)
- Total bilirubin 2.8 / unconjugated 2.5 / conjugated 0.28 mg/dL. Fasting sample.
- DAT (Coombs, IgG + C3): NEGATIVE; saline control negative.
- Iron 16.6 (low), TIBC 320, transferrin saturation 4.8% (low), ferritin 375 (high),
  B12 464 (normal). Folate not tested.
- AST 48.6 and ALT 50 (mildly high), ALP 82, albumin 5.46, creatinine 1.0 (eGFR 88).
- Not done: reticulocyte count, blood smear, urinalysis, CK, CRP, folate, earlier CBCs.

ASSESSMENT
1. Mild hemolysis pattern with a negative DAT: low haptoglobin, raised unconjugated
   bilirubin, borderline LDH, and mild anemia (Hgb 12.75). Not severe; no transfusion
   needed.
   - Immune vs non-immune: the DAT is negative for both IgG and C3, so warm autoimmune
     hemolysis and cold agglutinin disease are unlikely. Most likely NON-IMMUNE.
     DAT-negative autoimmune hemolysis is possible but unlikely.
   - Intravascular vs extravascular: a near-normal LDH argues against fast intravascular
     destruction such as PNH, TTP/HUS or DIC. Normal platelets and creatinine make
     microangiopathic hemolysis very unlikely.
   - Most likely cause: low-grade intravascular MECHANICAL hemolysis from running
     (foot-strike hemolysis). The labs were drawn about a day after an 8-mile run, and
     near-daily running can keep haptoglobin suppressed.
   - Probable Gilbert syndrome alongside it. The bilirubin is high relative to the LDH
     and about 90% unconjugated, there was a similar short-lived rise in 2011, and the
     sample was drawn fasting (fasting raises bilirubin in Gilbert syndrome).
   - Endurance training expands plasma volume ("sports anemia"), which may also lower
     the Hgb.
2. Iron results don't fit together: transferrin saturation 4.8% and low iron, but
   ferritin 375.
   - A ferritin above 100 argues against true iron deficiency.
   - More likely causes: low blood iron from inflammation or from the hepcidin rise that
     follows endurance exercise, and/or ferritin released by the liver as an
     inflammation marker.
   - Ongoing intravascular hemolysis can still drain iron over time, so repeat after
     rest. No iron for now.
3. Mildly high AST/ALT. Possible causes: statin, fatty liver, alcohol, muscle from
   running (check CK), or viral hepatitis (hepatitis B screening was never done).
4. High-normal MCV: could reflect raised reticulocytes, alcohol, liver disease, or low
   folate (not yet measured).

DIFFERENTIAL DIAGNOSIS
- Acquired, non-immune: foot-strike hemolysis (most likely). Less likely: PNH;
  oxidant or drug-induced hemolysis; liver disease; enlarged overactive spleen;
  TTP/HUS/DIC; infection.
- Immune: DAT-negative warm autoimmune hemolysis, cold agglutinin disease,
  drug-induced immune hemolysis (all unlikely).
- Inherited: mild hereditary spherocytosis, G6PD deficiency, pyruvate kinase
  deficiency, unstable hemoglobin. Thalassemia trait is unlikely with an MCV of 98.
- Look-alikes that are not hemolysis: Gilbert syndrome; inherited low haptoglobin;
  LDH/AST from muscle; poor red cell production (folate deficiency, early MDS – both
  unlikely).

PLAN
A. Orders placed:
   1. Reticulocyte count (ServiceRequest/690dd7b1-051c-40a4-9a55-368a55bc06a8)
   2. Peripheral blood smear for pathologist review: spherocytes, fragmented cells,
      bite/blister cells, young red cells (ServiceRequest/1d82e2d5-325c-43b6-97b7-b96a5473eb9a)
   3. Urinalysis with microscopy, looking for hemoglobin in the urine
      (ServiceRequest/b3e9417c-b91e-48a5-a970-00739a751b3e)
   4. ABDOMINAL ULTRASOUND: spleen size, gallstones from chronic hemolysis, fatty liver
      (ServiceRequest/dd18c6c0-6900-4a70-88f5-fff36e2a025b)
B. Repeat labs AT REST: at least 72 hours (ideally 5–7 days) with no running; morning,
   not fasting.
   - CBC with differential, reticulocyte count, LDH, haptoglobin, fractionated
     bilirubin, CK, CRP, folate, iron studies with ferritin, urinalysis.
   - Optional: a matched sample 1–3 hours after a long run (plasma free hemoglobin,
     haptoglobin, LDH, urinalysis).
C. Next steps depend on the repeat results:
   - Results normal at rest: diagnose foot-strike hemolysis plus Gilbert syndrome and
     reassure. Gilbert gene testing (UGT1A1) is optional.
   - Hemolysis still present at rest:
     - PNH flow cytometry
     - quantitative G6PD (repeat in 2–3 months if normal while reticulocytes are high)
     - EMA binding test / osmotic fragility (for hereditary spherocytosis)
     - hemoglobin electrophoresis and unstable hemoglobin testing
     - pyruvate kinase activity
     - reference-lab testing for DAT-negative autoimmune hemolysis
     - urine hemosiderin
   - Haptoglobin undetectable but other results normal: consider inherited low
     haptoglobin.
   - Fragmented red cells on the smear, with falling platelets or rising creatinine:
     urgent ADAMTS13 testing and workup for TTP/HUS.
D. Iron: no supplements while ferritin is high. If saturation stays below 15–20% and
   ferritin falls, look for iron loss through the gut or urine.
E. If ongoing hemolysis is confirmed, folic acid 1 mg daily. Running advice: cushioned
   shoes, softer surfaces, gradual training increases, hydration.
F. For primary care:
   - hepatitis B and C tests
   - review statin and alcohol use
   - follow up the ultrasound for fatty liver
   - add the penicillin allergy to the structured allergy list
G. Seek care promptly for:
   - dark or cola-colored urine, yellow skin or eyes
   - worsening tiredness, shortness of breath, palpitations
   - pain under the right ribs, fever, bleeding
H. Follow-up:
   - Hematology visit in 2–4 weeks to review the rested labs, smear and ultrasound.
   - Sooner if any warning signs appear or Hgb falls below 11.
   - Letter to the referring primary care physician.

SUMMARY: Mild, DAT-negative, low-grade hemolysis in a 50-year-old endurance runner.
Most consistent with foot-strike intravascular hemolysis plus probable Gilbert
syndrome, and low blood iron from exercise or inflammation. Immune hemolysis and
TTP/HUS are unlikely. Reticulocyte count, smear, urinalysis and abdominal ultrasound
are ordered. Labs will be repeated after rest, with further testing only if hemolysis
persists.
— Jessica Edwards, MD, Hematology
```

---

**Points to know about this work:**
- **No reference ranges in the record:** the lab results carry no reference ranges or abnormal flags. I read them against standard adult male ranges, and the note says so.
- **Unordered labs:** CK, CRP, folate and the repeat hemolysis and iron panel are recommendations in the note only. CK was not in the order catalogue. I didn't order the others because they should be drawn after the rest period.
- **Penicillin allergy:** I did not add it to the structured allergy list. The note flags it for reconciliation.