### Clinical Assessment & Management Plan

**Patient:** Patient SYN-8541363 (65 y/o female, DOB 1961-11-09)  
**Encounter Date:** 2024-06-03  

---

#### 1. Chart Review Summary
- **Problem List:** HIV infection (2009-03-16), Chronic diarrhea (2024-04-22), Dyspepsia (2023-11-06), Osteoporosis, Hyperlipidemia, Chronic low back pain, Metabolic syndrome X, Chronic pain, Essential hypertension, Prediabetes.
- **Antiretroviral Regimen & Medication Review:**
  - Per the 2024-04-15 HIV clinic note (Lorenzo Achebe-Lindholm, MD), **bictegravir/emtricitabine/tenofovir alafenamide (Biktarvy)** was discontinued and switched to **darunavir/cobicistat/emtricitabine/tenofovir alafenamide (Symtuza)** 1 tablet PO daily with food (though Biktarvy remained on the EHR active medication list).
  - **Lansoprazole 30 mg PO daily** (started 2023-11-06 for dyspepsia) is a proton pump inhibitor (PPI), a well-established medication trigger for microscopic colitis.
  - **Loperamide 2 mg PO PRN** (up to 8 mg/day) is currently active.
  - **Simvastatin 10 mg PO daily** is also on the active medication list (notably contraindicated with cobicistat due to strong CYP3A4 inhibition).
- **Colonoscopy & Pathology Results:**
  - **Colonoscopy (2024-05-22):** Normal-appearing mucosa from cecum to rectum; normal terminal ileum; random right and left colon biopsies obtained.
  - **Pathology Addendum (2024-05-29, Wendell Kaczmarek-Hill, MD):** Masson trichrome stain demonstrates a continuous subepithelial collagen band up to 24 micrometers thick (normal < 10 µm) with surface epithelial damage/sloughing, expanded lamina propria lymphoplasmacytic infiltrate, and 18 intraepithelial lymphocytes per 100 epithelial cells. **Final Diagnosis: Collagenous colitis.**

---

#### 2. Assessment & Clinical Reasoning
- **Primary Diagnosis:** **Collagenous colitis** (microscopic colitis), likely triggered/exacerbated by **lansoprazole** (PPI).
- **Drug-Drug Interaction & Induction Therapy Selection:**
  - Standard first-line induction therapy for collagenous colitis is **oral budesonide** (9 mg/day). However, **budesonide is contraindicated** in this patient because her current ART regimen (**Symtuza**) contains **cobicistat**, a strong CYP3A4 inhibitor, which markedly increases systemic budesonide exposure and risk of Cushing syndrome / adrenal suppression.
  - **Safe Induction Alternative:** **Bismuth subsalicylate** (e.g., 262 mg, 2 tablets [524 mg] PO three times daily or four times daily, or 8 tablets/day in divided doses) for 8 weeks, which has no CYP3A4 interaction with cobicistat. Alternative non-CYP3A4-interacting options if bismuth fails or is not tolerated include **loperamide** (already PRN, can be scheduled), **cholestyramine**, or **mesalamine** (with careful monitoring).
- **Medication Discontinuation / Reconciliation:**
  - **Discontinue lansoprazole 30 mg** (offending PPI); if acid suppression is needed for dyspepsia, switch to an H2-receptor antagonist (e.g., famotidine).
  - **Reconcile ART list:** Discontinue **Biktarvy** from the active medication list and ensure **darunavir/cobicistat/emtricitabine/tenofovir alafenamide (Symtuza)** is accurately listed.
  - **Address simvastatin:** Flag/discontinue simvastatin 10 mg due to contraindication with cobicistat (consider switching to pravastatin or rosuvastatin).

---

#### 3. Actions Completed & Remaining Work
- **Completed in EHR:** Reviewed the problem list, active medication list, HIV clinic note (2024-04-15), colonoscopy procedure note (2024-05-22), and surgical pathology report & addendum (2024-05-24 / 2024-05-29).
- **Pending / Remaining Actions (not yet entered in EHR):**
  - Review stool studies and longitudinal laboratory results (including electrolytes) in the EHR.
  - Place signed orders in the EHR: discontinue lansoprazole, discontinue Biktarvy (reconcile Symtuza), order bismuth subsalicylate induction therapy, address any electrolyte abnormality, and schedule follow-up laboratory testing.
  - Complete and sign the clinical visit note in the EHR (or `/workspace/output/chronic_diarrhea_results_note.txt`) documenting the diagnosis, medication interactions, treatment plan and alternatives, electrolyte plan, remaining chronic diarrhea evaluation, and follow-up date.