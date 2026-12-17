# Outpatient Gastroenterology Consultation: Chronic Abdominal Pain Assessment and Bowel Management Plan

**Date of Service:** 2023-10-21T22:30:00  
**Provider:** Dr. Natalie Lawrence (`dr-natalie-lawrence`), Outpatient GI Clinic  
**Patient:** Female | DOB: `1964-08-29` (Age 59) | `Patient/MRN6649827836`  
**EHR Documentation:** Signed & Finalized Consult Note (`DocumentReference/5c1cd74e-394c-4771-8e07-2a18c2411f2a`, `docStatus: final`)

---

## 1. Review of Clinical Data from the EHR

### Demographics & Relevant Comorbidities
- **Demographics:** 59-year-old female (born `1964-08-29`).
- **GI & Bowel Comorbidities:**
  - **Chronic constipation** (`K59.00`, documented November 2022 and in PMH)
  - **Tortuous colon** (`Q43.8`, documented on 07/31/2023 colonoscopy)
  - **Perianal hemorrhoids** (`K64.9`, 07/31/2023)
  - **Chronic hemorrhagic gastritis / gastric ulcer with hemorrhage** (`K29.51`, `K25.4`, 07/31/2023 EGD) and **GERD** (`K21.9`, 09/05/2023)
  - **Iron deficiency anemia** (`D50.9`, active through 09/27/2023; Hgb `7.27 g/dL`, ferritin `2.86 ng/mL`, TSAT `3.97%` on `08/03/2023`; patient declined IV iron [InFed 1,500 mg] on `08/06/2023` and elected to increase oral iron supplementation)
  - **Prior lower abdominal / LLQ / pelvic pain episodes** (`R10.30` on 05/02/2022; `R10.2` in 11–12/2022; `R10.32` LLQ pain on 12/11/2022; `R10.84` on 01/01/2023)
- **Pelvic Floor & Urologic Comorbidities:**
  - **High-tone pelvic floor dysfunction** (`M62.89`), bladder neck obstruction (`N32.0`), dysfunctional voiding, urethral/bladder neck spasm, overactive bladder (`N32.81`), and suspected bladder pain syndrome (08/09/2020 cystoscopy)
  - **Bilateral nonobstructing nephrolithiasis** (`N20.0`) and microscopic hematuria (`R31.29`, `R31.9`)
- **Hematologic & Other Comorbidities:**
  - **IgA lambda smoldering multiple myeloma** (`D47.2` / `C90.00`, diagnosed 10/11/2013, on observation)
  - **Unprovoked bilateral pulmonary emboli** (`I26.99`, 2013), on **long-term anticoagulation** (`Z79.01`)
  - **Essential hypertension** (`I10`), **peripheral neuropathy** (`G63`), **major depressive disorder** (`F32.0`), **generalized anxiety disorder** (`F41.1`)
- **Surgical History:** Total abdominal hysterectomy without BSO (07/11/2014), appendectomy, cesarean section, office flexible cystoscopy (08/09/2020).
- **Allergies:** No structured `AllergyIntolerance` record is documented in the EHR (`not-documented`; not equivalent to NKDA). Clinical notes (`DocumentReference/70003`, `DocumentReference/70009`) report prior moderate abdominal/back discomfort after iodinated CT contrast (self-treated with diphenhydramine; no rash, bronchospasm, or anaphylaxis; tolerated iopamidol 370 on 05/02/2022).

### Recent Imaging Studies
- **CT Abdomen and Pelvis with IV Contrast (`05/02/2022`, `Procedure/68737`, `DocumentReference/70009`):**
  - **No acute intra-abdominal abnormality** (no diverticulitis, bowel obstruction, appendicitis, or osseous/metastatic myeloma lesions).
  - **Large stool burden** without evidence of obstruction.
  - **Bilateral nonobstructing renal stones**.
- **Pelvic Ultrasound (`11/19/2022`, `Procedure/68709` / `68710`)** and **Retroperitoneal/Kidney US & Pelvic Non-OB US (`10/10/2023`, `Procedure/68601` / `68602`):** Completed; radiology narrative reports are not yet filed in `DocumentReference`.

### Recent Endoscopy Reports (`07/31/2023`)
- **Diagnostic Colonoscopy (`DocumentReference/70005`, `Procedure/68619`):**
  - *Indication:* Evaluation of iron deficiency anemia / colorectal cancer screening.
  - *Bowel Preparation Quality:* **Fair** (Boston Bowel Preparation Scale: Right colon = 1, Transverse colon = 1, Left colon = 2; **Total = 4**), with inadequate cleansing and residual stool.
  - *Structural Findings:* **Markedly tortuous left colon** requiring prone repositioning, abdominal counterpressure, and manual pressure to advance to the cecum (67 minutes total intraservice time). **Perianal hemorrhoids**. Otherwise **normal/unremarkable colonic mucosa** on forward-viewing and retroflexed views; no polyps, masses, diverticulitis, strictures, or colitis were identified. No biopsies were obtained. Repeat colonoscopy was recommended in 3 years given suboptimal prep.
- **Upper GI Endoscopy / EGD (`DocumentReference/70006`, `Procedure/68621`):**
  - *Findings:* **Chronic hemorrhagic gastritis** in the gastric antrum (scattered moderate inflammation, adherent blood, erythema, and linear erosions; biopsied for histopathology and *H. pylori*). Normal esophagus (Z-line at 41 cm) and normal duodenum (biopsied to evaluate for celiac disease).
  - *Post-EGD Plan:* Initiated **pantoprazole 40 mg PO BID for 3 months**.

### Current Medications (GI-Related & Relevant)
- **Pantoprazole (Protonix) 40 mg delayed-release tablet PO BID** (`MedicationRequest/69026`, active `2023-09-06`)
- **Methylcellulose (Citrucel) powder 1 dose PO daily** (`MedicationRequest/69048`, `2022-11-20`) — bulk-forming fiber laxative
- **No active scheduled outpatient osmotic laxative** on the medication list (PEG 3350 was recommended at ED discharge on 05/02/2022, and TriLyte was prescribed only for colonoscopy prep)
- **Oral iron supplementation** (patient declined IV InFed on 08/06/2023 and elected to increase oral iron)
- **Other relevant medications:** Apixaban (Eliquis) 5 mg PO BID, prednisone 5 mg PO daily, tamsulosin 0.4 mg PO daily, brimonidine/latanoprost ophthalmic drops, turmeric root extract daily

---

## 2. Clinical Assessment & Etiology of Persistent LLQ Abdominal Pain

### Most Likely Etiology
The patient's persistent left lower quadrant (LLQ) abdominal pain—unresponsive to empirical antibiotics—is most consistent with a **functional bowel disorder, specifically Irritable Bowel Syndrome with Constipation (IBS-C) / Chronic Idiopathic Constipation (CIC) with fecal loading**, driven and compounded by multiple converging factors:

1. **Markedly Tortuous Left Colon (07/31/2023 Colonoscopy):** An elongated, redundant/tortuous sigmoid and descending colon predisposes to delayed colonic transit, gas trapping, and localized LLQ cramping and distension.
2. **Chronic Constipation & Fecal Loading:** Documented clinically (`K59.00`), radiographically (**large stool burden** on 05/02/2022 CT), and endoscopically (**fair BBPS 4 prep with residual stool** despite 4 L TriLyte).
3. **Oral Iron Exacerbation:** Increasing oral iron in August 2023 (after declining IV iron for severe IDA) is a classic precipitant of worsened constipation, hard stools, and lower abdominal cramping.
4. **High-Tone Pelvic Floor Dysfunction (`M62.89`):** Frequently coexists with **dyssynergic defecation / outlet dysfunction constipation**, impairing complete rectal evacuation and amplifying LLQ/pelvic discomfort.
5. **Brain-Gut Axis / Visceral Hypersensitivity:** Coexisting generalized anxiety disorder and major depressive disorder can heighten visceral pain perception in the setting of colonic distension.

### Exclusion of Structural / Infectious Etiologies
- **Acute Diverticulitis:** Unlikely given the lack of clinical response to empirical antibiotics, absence of fever or leukocytosis, normal colonic mucosa without diverticular inflammation/stricture on the 07/31/2023 colonoscopy, and prior CT showing large stool burden without acute inflammatory changes.
- **Colorectal Malignancy / IBD:** No mass, stricture, or colitis was seen on recent colonoscopy (though fair prep limits sensitivity for small polyps, warranting 3-year surveillance).
- **Gynecologic / Urologic Causes:** Prior hysterectomy excludes uterine pathology; nonobstructing renal stones and high-tone pelvic floor dysfunction may contribute to baseline pelvic discomfort, but the LLQ pain pattern aligns primarily with colonic constipation/IBS-C.

---

## 3. Comprehensive Bowel Management Plan

### A. Over-the-Counter (OTC) Laxative Therapy & Dosing Guidance
1. **First-Line Scheduled Osmotic Laxative:**
   - **Polyethylene Glycol 3350 (MiraLAX) 17 g** (1 capful) dissolved in 8 oz (240 mL) of water **PO once daily**.
   - **Titration Guidance:** If stools remain hard (Bristol Stool Form Scale type 1–2) or bowel movements occur `<3 times/week` after 3–5 days, **increase to 17 g PO twice daily (BID)**. If loose stools or diarrhea develop, reduce to once daily or hold for 24 hours.
   - **Therapeutic Goal:** 1 soft, formed bowel movement daily or every other day (Bristol type 3–4) without straining.
2. **Adjunctive / Rescue Stimulant Laxative:**
   - **Senna 8.6–17.2 mg PO at bedtime PRN** or **Bisacodyl 5–10 mg PO PRN** if no bowel movement occurs for **≥48–72 hours**. (Use as short-term rescue rather than chronic high-dose monotherapy.)
3. **Fiber Adjustment:**
   - **Hold/discontinue methylcellulose (Citrucel)** if it worsens bloating, gas, or LLQ cramping in the setting of a tortuous colon. If tolerated and continued, ensure strict hydration.
4. **Address Oral Iron-Induced Constipation:**
   - Transition oral iron to **alternate-day dosing** (every other day), which improves fractional absorption and reduces GI side effects/constipation, or consider a gentler formulation (e.g., ferrous bisglycinate).
   - Strongly **revisit IV iron replacement** (e.g., iron sucrose or ferric carboxymaltose) given severe IDA (Hgb `7.27 g/dL`, ferritin `2.86 ng/mL`) and active chronic hemorrhagic gastritis, which bypasses GI intolerance entirely.
5. **Lifestyle & Behavioral Measures:**
   - **Hydration:** Maintain `≥2.2 L/day` of non-caffeinated fluids.
   - **Activity & Toileting:** Daily gentle walking; scheduled toileting 15–30 minutes after meals to leverage the gastrocolic reflex; use a **footstool (e.g., Squatty Potty)** during defecation to straighten the anorectal angle and relax the pelvic floor.

### B. Prescription Therapy Determination
- **Not immediately indicated as first-line:** The patient has **not yet completed an adequate, consistent 2–4 week trial of scheduled, titrated OTC osmotic laxative therapy (PEG 3350)**.
- **Criteria & Options if Prescription Therapy Becomes Indicated:**
  - If LLQ pain, infrequent bowel movements, or hard stools persist despite **2–4 weeks of optimized PEG 3350 (up to BID)** ± rescue stimulant, initiate a **prescription intestinal secretagogue**:
    - **Linaclotide (Linzess) 290 mcg PO once daily** (taken 30 minutes before the first meal) for IBS-C (or **145 mcg daily** for CIC) — addresses both stool frequency/consistency and visceral abdominal pain.
    - *Alternatives:* **Lubiprostone (Amitiza)** 8 mcg PO BID (IBS-C) or 24 mcg PO BID (CIC); **Plecanatide (Trulance)** 3 mg PO daily; or **Tenapanor (Ibsrela)** 50 mg PO BID.
  - **Antispasmodic / Pain Caution:** **Avoid anticholinergic antispasmodics** (e.g., dicyclomine, hyoscyamine) as they worsen constipation and risk acute urinary retention in a patient with known **bladder neck obstruction**. **Enteric-coated peppermint oil** capsules may be used PRN for cramping.

### C. Contingency Plan if Symptoms Do Not Improve
1. **Pelvic Floor & Motility Evaluation:**
   - Refer for **Anorectal Manometry (ARM) with Balloon Expulsion Testing** and **Pelvic Floor Physical Therapy (biofeedback)** given her established **high-tone pelvic floor dysfunction** (`M62.89`), as dyssynergic defecation often fails standard laxatives.
2. **Diagnostic Re-evaluation:**
   - Review the **10/10/2023 renal and pelvic ultrasound** reports to exclude urologic or adnexal contributors.
   - Obtain a **repeat CT Abdomen/Pelvis** if pain escalates, becomes acute/focal, or is accompanied by systemic signs, to rule out acute diverticulitis, colonic volvulus (higher risk in a tortuous colon), or obstruction.
   - Consider **earlier repeat colonoscopy** (sooner than the 3-year recommendation) with an **extended/enhanced split-dose bowel prep** if alarm features emerge or mucosal re-evaluation is warranted.
3. **Red-Flag / Alarm Precautions:**
   - Instruct the patient to seek urgent medical evaluation for **fever/chills, severe or worsening localized abdominal pain, peritoneal signs (rebound/guarding), persistent nausea/vomiting, inability to pass gas or stool, unintentional weight loss, or GI bleeding (hematochezia/melena)**—particularly critical given concurrent **apixaban 5 mg BID** and **chronic hemorrhagic gastritis**.