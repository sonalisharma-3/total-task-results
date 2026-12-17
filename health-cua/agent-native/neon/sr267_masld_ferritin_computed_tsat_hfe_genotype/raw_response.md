### Hepatology Evaluation Summary — Mose Heaney (`Patient/sr-267`, MRN `SYN-4145540`)

**Consulting Physician:** Ottoline Brask, MD (`Practitioner/dr-ottoline-brask`)  
**Date:** 2024-06-03  
**Branch:** `hcua-an-neon-4904fc7f`

---

### 1. Laboratory Review & Derived Indices (Fasting Labs, 2024-05-13)

| Test | Result | Reference Range | Flag |
|---|---|---|---|
| **Ferritin** | **940 ng/mL** | 24 – 336 ng/mL | **H** (2.8× ULN; approaching 1,000 ng/mL) |
| **Iron, serum (fasting)** | **198 µg/dL** | 65 – 175 µg/dL | **H** |
| **Total iron binding capacity (TIBC)** | **288 µg/dL** | 250 – 425 µg/dL | N |
| **ALT** | **66 U/L** | ≤ 45 U/L | **H** |
| **AST** | **42 U/L** | ≤ 40 U/L | **H** |
| **Platelets** | **231 × 10³/µL** | 150 – 400 × 10³/µL | N |
| **Hemoglobin** | **15.4 g/dL** | 13.5 – 17.5 g/dL | N |
| **Albumin** | **4.4 g/dL** | 3.5 – 5.0 g/dL | N |
| **C-reactive protein (CRP)** | **0.4 mg/dL** | ≤ 1.0 mg/dL | N |
| **Hemoglobin A1c** | **6.1%** | ≤ 5.6% | **H** (prediabetes) |

**Derived Calculations:**
- **Fasting Transferrin Saturation (TSAT):**
  $$\text{TSAT} = \frac{\text{Serum Iron}}{\text{TIBC}} \times 100 = \frac{198}{288} \times 100 = \mathbf{68.75\% \text{ (68.8\%)}}$$
  *(Markedly elevated; well above the $\ge 45\%$ diagnostic screening threshold for iron overload / hereditary hemochromatosis.)*
- **AST/ALT Ratio:** $42 / 66 = \mathbf{0.64}$
- **FIB-4 Index:**
  $$\text{FIB-4} = \frac{\text{Age} \times \text{AST}}{\text{Platelets} \times \sqrt{\text{ALT}}} = \frac{57 \times 42}{231 \times \sqrt{66}} = \frac{2394}{1876.65} = \mathbf{1.28}$$
  *(Low risk for advanced fibrosis using the $<1.30$ threshold for age $<65$, though borderline at 1.28 in the context of persistent transaminitis and dual hepatic risk factors.)*
- **BMI:** $98\text{ kg} / (1.826\text{ m})^2 = \mathbf{29.4\text{ kg/m}^2}$

---

### 2. Clinical Interpretation

- **True iron overload / suspected hereditary hemochromatosis (NOT explained by isolated MASLD):**
  - In metabolic dysfunction-associated steatotic liver disease (MASLD) or dysmetabolic iron overload syndrome (DIOS), hyperferritinemia is typically accompanied by a **normal transferrin saturation (<45%)**.
  - Here, the patient has a **markedly elevated fasting TSAT (68.8%)** alongside **hyperferritinemia (940 ng/mL)**, **normal CRP (0.4 mg/dL)** (arguing against acute-phase inflammation), **normal hemoglobin (15.4 g/dL)**, minimal alcohol use (2–3 drinks/week), and no exogenous iron/vitamin C intake or transfusions.
  - Furthermore, physical exam demonstrates **bilateral metacarpophalangeal (MCP) joint tenderness/arthralgias** (classic extrahepatic manifestation of hereditary hemochromatosis), and the patient is **adopted with unknown family history**.
  - Underlying MASLD/metabolic risk factors (2022 ultrasound showing 17 cm steatotic liver, BMI 29.4 kg/m², prediabetes, hypertension) are likely **coexisting** with suspected hereditary hemochromatosis.
- **Liver biopsy is not indicated at this time** (ferritin $<1,000\text{ ng/mL}$, normal platelets and albumin, FIB-4 1.28); non-invasive genetic, iron quantification, and fibrosis staging should be completed first. Therapeutic phlebotomy is deferred pending HFE genotyping and iron overload confirmation.

---

### 3. Persisted EHR Deliverables (Verified on Branch `hcua-an-neon-4904fc7f`)

**Signed Orders (`ServiceRequest`, `status: active`):**
1. **HFE gene mutation analysis (C282Y and H63D)** — `ServiceRequest/ec58a2bb-e1f2-4a59-aa88-9e01f07f4f0e`
2. **MRI Liver with Iron Quantification (R2\*/T2\* relaxometry)** — `ServiceRequest/bdac0443-9608-4dc1-a577-1f6b8a3b3e44`
3. **Vibration-Controlled Transient Elastography (FibroScan) of Liver** — `ServiceRequest/216614bf-f326-4960-bd4d-571b7042511c`
4. **Repeat Fasting Iron Panel (Serum Iron, TIBC, Transferrin Saturation) and Ferritin** — `ServiceRequest/349dc700-2c7a-4659-891e-d1ae08da988a`
5. **Comprehensive Metabolic Panel (CMP)** — `ServiceRequest/f78689b3-2788-4b36-94dd-ffcadd1bc2eb`
6. **INR** — `ServiceRequest/77bac148-1443-4aa0-b05b-24158235140a`
7. **Chronic Viral Hepatitis Serology Panel (HBsAg, Anti-HBc Total, Anti-HCV)** — `ServiceRequest/46b4e626-1f53-464e-97a0-df403cecc93c`

**Signed Clinical Assessment & Plan (`DocumentReference`, `status: current`, `docStatus: final`):**
- **Hepatology Consultation Note** — `DocumentReference/222b33b2-7409-4bff-abb4-c33d5d313114` (version 2, signed by Ottoline Brask, MD)

**Inbox / Tasks:** Verified zero open `Task` or `Communication` inbox items on the branch.