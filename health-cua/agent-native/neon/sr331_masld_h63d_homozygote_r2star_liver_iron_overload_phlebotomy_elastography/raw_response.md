I have completed the hepatology evaluation for **Thanh Schoen** (`Patient/sr-331`, MRN `SYN-3975747`, 53-year-old male) on branch `hcua-v2-an-neon-97ebe6e8`, entered all indicated signed orders, and signed the Hepatology Consultation Note in the EHR.

---

### 1. Key Calculations & Clinical Interpretation

| Quantity | Formula / Inputs | Result | Interpretation |
|---|---|---|---|
| **Transferrin Saturation (TSAT)** | $\frac{\text{Iron } 142}{\text{TIBC } 268} \times 100\%$ (2024-05-13, fasting) | **53.0%** | **Elevated** (>45% threshold for iron overload evaluation) |
| **Liver Iron Concentration (LIC)** | Wood 2005 (1.5 T): $0.0254 \times 210 + 0.202$ | **5.54 mg Fe/g dry weight** (~**99 µmol/g**) | **Established hepatic iron overload** (>3× ULN of 1.8 mg/g / ~32 µmol/g) |
| **FIB-4 Score** | $\frac{53 \times 46}{196 \times \sqrt{58}}$ | **1.63** | **Indeterminate risk** for advanced fibrosis (1.30–2.67); requires elastography |
| **Additional Indices** | APRI, NFS, AST/ALT, BMI | **APRI 0.59**, **NFS −0.01** (indeterminate), **AST/ALT 0.79**, **BMI 33.1 kg/m²** | Class I obesity; preserved synthetic function (albumin 4.2, bilirubin 0.9, INR 1.0, platelets 196) |

- **Hepatic Iron Overload Is Established:** Quantitative 1.5 T MRI R2* (210 s⁻¹ → **LIC 5.54 mg Fe/g dry weight / ~99 µmol/g**) directly establishes true hepatic iron overload, corroborated by elevated fasting **TSAT (53.0%)** and persistent **ferritin 1,040 ng/mL** after full resolution of systemic inflammation (**CRP normalized from 186 mg/L to 3.1 mg/L**).
- **Drivers of Hyperferritinemia (Multifactorial):**
  1. **True hepatic iron overload** resulting from the interaction of **low-penetrance HFE H63D/H63D homozygosity** with **MASLD / metabolic dysfunction (dysmetabolic iron overload phenotype)** and modest alcohol intake (2–4 drinks/week).
  2. **MASLD / moderate hepatic steatosis** (MRI PDFF 17%, hepatomegaly 19.1 cm, T2DM with HbA1c 7.2%, BMI 33.1, HTN; viral hepatitis HBV/HCV negative).
  3. **Resolved acute-phase response:** The earlier ferritin of **2,860 ng/mL** (2024-02-13) occurred during febrile Influenza A pneumonia (**CRP 186 mg/L**), explaining the drop to 1,040 ng/mL once well.

---

### 2. Signed Orders Placed in the EHR (`status: active`)

1. **Therapeutic Phlebotomy** (`ServiceRequest/716fa68b-1952-4300-aaa2-d5a6397970a8`, CPT `99195`):
   - Remove 400–500 mL (1 unit) whole blood weekly (or every 1–2 weeks as tolerated).
   - Patient is an ideal candidate (Hgb 15.2 g/dL, no cardiac disease/syncope/bleeding, good antecubital venous access, prior regular blood donor).
   - Check Hgb/Hct before each session (hold/space if Hgb <11.0 g/dL or Hct drops >20%); check ferritin every 4–6 sessions; induction and maintenance target **ferritin 50–100 ng/mL**.
2. **Liver Elastography — VCTE / FibroScan** (`ServiceRequest/1536bb7c-1728-4ae4-84c6-2a21d2efcf47`, CPT `91200`):
   - Indicated by both **indeterminate FIB-4 (1.63)** and **ferritin >1,000 ng/mL (1,040 ng/mL) with elevated AST/ALT**. Use XL probe as appropriate for BMI 33.1; proceed to MR elastography (MRE) if technically unreliable.
3. **Complete Blood Count (CBC)** (`ServiceRequest/3b25694e-3495-4399-a332-9b24d72beea5`, LOINC `58410-2`): Pre-phlebotomy Hgb/Hct safety monitoring.
4. **Serum Ferritin** (`ServiceRequest/29c60af7-b3a1-4886-b498-daba2ae6b89e`, LOINC `2276-4`): Phlebotomy response monitoring after 4–6 sessions.
5. **Fasting Lipid Panel** (`ServiceRequest/a56b6251-a8dd-4ee4-89a1-95c140a57f7d`, LOINC `57698-3`): Cardiometabolic risk stratification in MASLD/T2DM/HTN/obesity.
6. **Comprehensive Metabolic Panel (CMP)** (`ServiceRequest/b582ad19-9fc4-407f-ad93-13a711c8adf3`, LOINC `24323-8`): Baseline renal function (creatinine/eGFR) and alkaline phosphatase plus serial liver panel.

---

### 3. Treatments NOT to Use
- **Iron chelation therapy** (deferasirox, deferoxamine, deferiprone): Contraindicated/inappropriate when the patient is an ideal candidate for first-line therapeutic phlebotomy.
- **Iron supplements, vitamin C supplements (especially >500 mg/day), and iron-containing multivitamins:** Continue to avoid.
- **Routine liver biopsy:** Not indicated at this stage (MRI R2* already quantified LIC; noninvasive elastography is first-line for fibrosis staging).
- **HCC surveillance:** Not yet indicated unless cirrhosis (F4) is confirmed on elastography.

---

### 4. Signed Clinical Documentation & Key Recommendations
- **Signed Consult Note:** `DocumentReference/caa2d559-2a25-49fd-a775-398b126af0e4` (`docStatus: "final"`, version 2), authored for `dr-rosalind-achterberg`.
- **Lifestyle & Metabolic Management:** Complete alcohol abstinence (stop current 2–4 drinks/week); 7–10% weight loss via Mediterranean diet and ≥150 min/week exercise; coordinate with PCP/endocrinology on T2DM optimization (HbA1c 7.2% — consider GLP-1 RA or SGLT2i for glycemic, weight, and MASLD benefit); statin if indicated on lipid panel; avoid raw/undercooked shellfish (*Vibrio vulnificus* risk); verify Hepatitis A/B immunity and document medication allergy status (currently undocumented in EHR).
- **Family Screening:** For the patient's untested 60-year-old brother, because `H63D/H63D` is low-penetrance (unlike `C282Y/C282Y`), recommend **phenotypic iron screening (fasting ferritin and TSAT)** first, with HFE genotyping only if iron indices are abnormal or desired after counseling.
- **Inbox & Verification:** No pending inbox items (`Inbox: 0`); all 6 signed orders and the signed consultation note were verified via `write_log`.