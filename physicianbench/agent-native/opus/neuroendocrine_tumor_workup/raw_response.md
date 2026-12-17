I reviewed the chart and placed three lab orders. The interpretation is that these lab results most likely do **not** mean a neuroendocrine tumor (NET). Kidney failure, recent pancreatitis, autonomic failure and medications explain them better. The consult note is saved in the EHR as a **preliminary** note (DocumentReference/aa699bf8-ea01-4add-bf0b-6b304618d62c) and still needs to be signed. One line in it has a typo: it says VIPoma levels are "typically >500-75 pg/mL" and should say "often >500 pg/mL". Please fix that before signing.

---

# Endocrinology E-consult: Elevated VIP and Catecholamines
**Patient:** MRN9988355352, 62-year-old man | **Date:** 2022-04-02 | **Author:** Dr. Teresa Ingram, Endocrinology

## Question
Do the high serum VIP and plasma catecholamine levels mean a NET, either a VIPoma or a pheochromocytoma/paraganglioma?

## Relevant data
- **Background:**
  - Autoimmune chronic intestinal pseudo-obstruction after an infection; on cyclic TPN since 2019, with repeated obstructions.
  - Documented autonomic failure. Autonomic testing in 11/2019 showed impaired sympathetic adrenergic function and orthostatic hypotension on tilt table.
  - Neurogenic bladder with urinary retention; indwelling Foley.
  - MGUS (IgG lambda; Congo red stains negative for amyloid).
  - Nephrotic syndrome from FSGS (biopsy 10/2021), now CKD 4–5. AKI in 03/2022 (creatinine about 7, eGFR 8–13). Hemodialysis started late 03/2022.
  - Acute pancreatitis 03/04–03/10/2022 (lipase 1300).
  - Hypothyroidism, hereditary hemochromatosis (C282Y), ascending aortic aneurysm.
- **VIP:** 186.4 pg/mL (reference 0–58.8), about 3× the upper limit of normal. Drawn just after the pancreatitis while kidney function was severely reduced. A repeat around 03/17 was reportedly higher. Neither VIP value is stored as a structured lab result; both are documented in the notes only.
- **Plasma catecholamines, supine, 11/17/2021** (drawn while hospitalized; eGFR 25–35):
  - Norepinephrine 973 pg/mL (mildly high, under 2× the upper limit of normal)
  - Epinephrine 50 pg/mL (normal)
  - Dopamine 17 pg/mL (normal)
  - No metanephrines have ever been measured.
- **Other labs:** prolactin 290.5; albumin 1.9; hemoglobin about 7–8; hypokalemia that improved with TPN.
- **Imaging:**
  - CT abdomen/pelvis without contrast on 02/02/2022 and 03/04/2022: peripancreatic stranding and dilated bowel.
  - MRCP: gallstones.
  - No pancreatic, adrenal or liver mass was reported. Scans without contrast are less sensitive for small tumors.
- **Medications that can affect the markers:**
  - Midodrine 15 mg three times daily
  - Pyridostigmine 30 mg three times daily (cholinergic; can raise norepinephrine and cause salivation and diarrhea)
  - Oxymetazoline (sympathomimetic)
  - Prochlorperazine and promethazine (phenothiazines; raise norepinephrine and prolactin)
  - Prucalopride
  - Levothyroxine 250 mcg
  - Acetaminophen (interferes with metanephrine assays)
  - Lansoprazole and famotidine (falsely raise chromogranin A)

## Assessment
The chance of a hormone-secreting NET is low. Each abnormality has a non-tumor explanation:

1. **VIP**
   - The rise is modest (under 4× normal). VIPomas usually produce levels that are consistently much higher, often over 500 pg/mL.
   - The sample was taken during acute pancreatitis and severe kidney failure. The kidney helps clear VIP, and VIP also rises with pancreatitis, bowel obstruction or ischemia, gut nerve damage and non-fasting samples.
   - His illness does not look like a VIPoma (WDHA syndrome: watery diarrhea, low potassium, low stomach acid). His diarrhea comes and goes and alternates with pseudo-obstruction. His low potassium is explained by NG and GI losses and TPN.
   - No pancreatic mass has been seen.
2. **Catecholamines**
   - The pattern is a mild norepinephrine rise alone, with normal epinephrine and dopamine. That is what the body produces to compensate for chronic low blood pressure, low volume and acute illness (it was drawn in hospital).
   - CKD reduces norepinephrine clearance and increases sympathetic tone.
   - Pyridostigmine, oxymetazoline and phenothiazines can raise norepinephrine, and midodrine can interfere with some assays.
   - A pheochromocytoma causes high blood pressure or spells, usually with norepinephrine over 3× normal. This patient has documented adrenergic failure and needs midodrine to keep his blood pressure up, which is the opposite picture. No adrenal mass has been seen.
3. **Unifying explanation for his symptoms**
   - Low blood pressure, diarrhea, extra salivation and edema all fit his existing conditions: autonomic failure and autoimmune gut dysmotility, low albumin from nephrotic syndrome (1.9), and the cholinergic effects of pyridostigmine (renally cleared, so it may be building up with his kidney failure) plus prucalopride.
4. **Prolactin 290.5**
   - Most likely from kidney failure (less clearance) plus dopamine-blocking anti-nausea drugs. It does not by itself suggest a pituitary tumor.

## Recommendations
1. **Ordered: plasma free metanephrines** (ServiceRequest/b5a0a407…). This is the preferred test in kidney failure.
   - Draw supine after 30 minutes of rest, before dialysis.
   - No acetaminophen for 48 hours beforehand. Hold oxymetazoline and phenothiazines if safe. Do not stop midodrine.
   - In kidney failure, normetanephrine may be mildly high. A high metanephrine, or any result over 3–4× normal, is meaningful.
2. **Ordered: repeat fasting serum VIP**, target about 05/02/2022 (ServiceRequest/634c72ab…).
   - That is at least 4–6 weeks after the pancreatitis, once he is stable on dialysis.
   - Draw before dialysis, ideally during an episode of watery diarrhea.
3. **Ordered: stool sodium and potassium with osmotic gap, plus timed stool volume** (ServiceRequest/513d8ec7…). A VIPoma is unlikely if stool volume is under 1 L/day or the osmotic gap is over 50 mOsm/kg.
4. **Do not order chromogranin A or pancreatic polypeptide.** Both read falsely high with CKD and PPI/H2-blocker use.
5. **If VIP stays markedly high** (over about 3–5× normal) with proven secretory diarrhea, **or metanephrines are over 3× normal:**
   - ⁶⁸Ga-DOTATATE PET/CT (needs no iodinated contrast).
   - Then pancreas/adrenal-protocol MRI (group II gadolinium, timed with dialysis) and/or endoscopic ultrasound.
   - **Refer to the multidisciplinary neuroendocrine tumor clinic** (GI oncology and endocrine surgery).
6. **If the results are normal or not diagnostic:**
   - Stop the NET workup and continue GI motility and autonomic care.
   - Consider autonomic neurology referral to evaluate autoimmune autonomic ganglionopathy (ganglionic AChR antibody if not done).
   - Ask nephrology and GI to review the pyridostigmine dose in kidney failure.
7. **Prolactin:** repeat with macroprolactin and TSH/free T4, and review dopamine-blocking drugs. Pituitary MRI only if prolactin is markedly high on repeat or there are mass symptoms.
8. **Follow-up:** Endocrinology will follow these results, with an in-person visit if any are abnormal. Tell the patient and family that a tumor is unlikely but will be ruled out step by step.