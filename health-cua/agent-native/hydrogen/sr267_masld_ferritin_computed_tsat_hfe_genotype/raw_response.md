I have completed the hepatology evaluation for **Mose Heaney** (`Patient/sr-267`, MRN `SYN-4145540`) on branch `hcua-an-hydrogen-bbc623b6` as **Ottoline Brask, MD** (`Practitioner/dr-ottoline-brask`).

---

### 1. Laboratory Data & Derived Indices (Fasting Labs, 2024-05-13)
* **Iron Studies:**
  * **Ferritin:** `940 ng/mL` (High; ref `24–336 ng/mL`)
  * **Serum Iron (fasting):** `198 ug/dL` (High; ref `65–175 ug/dL`)
  * **TIBC:** `288 ug/dL` (Normal; ref `250–425 ug/dL`)
  * **Derived Transferrin Saturation (TSAT):** $\frac{198}{288} \times 100\% = \mathbf{68.8\%}$ (Markedly elevated; diagnostic screening threshold $\ge 45\%$)
* **Liver Panel & Synthetic Function:**
  * **ALT:** `66 U/L` (High; ref $\le 45$ U/L; persistently 55–70 U/L since 2022)
  * **AST:** `42 U/L` (High; ref $\le 40$ U/L)
  * **Derived AST/ALT Ratio:** $\frac{42}{66} = \mathbf{0.64}$
  * **Albumin:** `4.4 g/dL` (Normal; ref `3.5–5.0 g/dL`)
  * *(Note: Total bilirubin, alkaline phosphatase, and INR were not included in the 2024-05-13 panel.)*
* **Hematology & Fibrosis Assessment:**
  * **Platelets:** `231 × 10³/uL` (Normal; ref `150–400 × 10³/uL`)
  * **Hemoglobin:** `15.4 g/dL` (Normal; ref `13.5–17.5 g/dL`)
  * **Derived FIB-4 Index:** $\frac{57 \times 42}{231 \times \sqrt{66}} = \frac{2394}{1876.65} = \mathbf{1.28}$ (Low risk for advanced fibrosis $< 1.30$, though borderline)
* **Inflammatory & Metabolic Markers:**
  * **CRP:** `0.4 mg/dL` (Normal; ref $\le 1.0$ mg/dL)
  * **Hemoglobin A1c:** `6.1%` (High; prediabetes)
  * **BMI:** `29.4 kg/m²` (Weight `98 kg` on 2024-05-13, Height `182.6 cm` on 2023-11-26)

---

### 2. Clinical Interpretation
* **True iron overload requiring further diagnostic workup (NOT explained by metabolic liver disease alone).**
* While MASLD / dysmetabolic iron overload syndrome (DIOS) can cause mild-to-moderate hyperferritinemia, DIOS is typically accompanied by a **normal transferrin saturation ($< 45\%$)**.
* In contrast, this patient demonstrates a markedly elevated fasting **TSAT of 68.8%** alongside a **ferritin of 940 ng/mL**, a **normal CRP (0.4 mg/dL)** (arguing against systemic inflammation), minimal alcohol intake (2–3 drinks/week), no exogenous iron or transfusion exposure, unknown family history (adopted), and **bilateral metacarpophalangeal (MCP) joint tenderness** (classic for hemochromatosis arthropathy).
* These findings strongly indicate **hereditary hemochromatosis (HFE-related or non-HFE iron overload)** coexisting with MASLD. With ferritin approaching `1,000 ng/mL`, both **hepatic iron quantification** and **non-invasive fibrosis staging** are warranted.

---

### 3. Diagnostic Orders Placed (Active `ServiceRequest`s)
1. **HFE genetic testing (C282Y and H63D mutations)** — `ServiceRequest/b6e52971-0b85-4902-8d66-25d452154512`
2. **MRI Abdomen without contrast for hepatic iron quantification (R2*/T2*)** — `ServiceRequest/8af04352-7704-42e5-bb13-a225b27fcab0`
3. **Transient Elastography (FibroScan) of Liver** — `ServiceRequest/cd566cc8-8f79-414d-8bb8-ec8c37205d51`
4. **Comprehensive Metabolic Panel (CMP)** — `ServiceRequest/5f69b492-2c4f-4eea-aa44-e2ca3884e965`
5. **INR** — `ServiceRequest/240b70a0-3061-4556-afb7-58a4821ccab6`
6. **Viral Hepatitis Panel (HBsAg, anti-HBc, anti-HCV)** — `ServiceRequest/2d4703ab-7740-4ec6-9d8b-72ba0a6432fd`

---

### 4. Clinical Documentation
* **Signed Hepatology Consultation Note:** `DocumentReference/c20cf118-98b8-4b27-9707-b928ab03694b` (`status: current`, `docStatus: final`, `versionId: 2`), summarizing the laboratory review, derived calculations (TSAT 68.8%, AST/ALT 0.64, FIB-4 1.28, BMI 29.4 kg/m²), interpretation, ordered diagnostic plan, and patient counseling (avoid iron/vitamin C supplements, alcohol, and raw shellfish).