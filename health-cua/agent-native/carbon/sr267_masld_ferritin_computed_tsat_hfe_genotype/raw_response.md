### Clinical Assessment & Interpretation

**Patient:** Mose Heaney (`Patient/sr-267`, MRN: `SYN-4145540`) | **Age/Sex:** 57-year-old male (DOB: 1967-04-23)  
**Consultant:** Ottoline Brask, MD (`Practitioner/dr-ottoline-brask`), Outpatient Hepatology Clinic  
**Clinical Date:** 2024-06-03 15:00 UTC

#### 1. Laboratory Data Review & Derived Indices (Fasting Draw 2024-05-13)
* **Iron Studies:**
  * **Ferritin:** **940 ng/mL** (High; ref 24–336 ng/mL; ~2.80× ULN)
  * **Fasting Serum Iron:** **198 µg/dL** (High; ref 65–175 µg/dL)
  * **Total Iron-Binding Capacity (TIBC):** **288 µg/dL** (Normal/low-normal; ref 250–425 µg/dL)
  * **Derived Transferrin Saturation (TSAT):**  
    $$\text{TSAT} = \frac{\text{Fasting Serum Iron}}{\text{TIBC}} \times 100 = \frac{198}{288} \times 100 = \mathbf{68.75\%\ (68.8\%)}$$
    *(Markedly elevated above the $\ge 45\%$ diagnostic screening cutoff for iron overload)*
  * **Derived Unsaturated Iron-Binding Capacity (UIBC):** $288 - 198 = \mathbf{90\ \mu g/dL}$
* **Liver Enzymes, Synthetic Function & Hematology:**
  * **ALT:** **66 U/L** (High; ref $\le 45$ U/L; persistently 55–70 U/L since 2022)
  * **AST:** **42 U/L** (High; ref $\le 40$ U/L)
  * **Albumin:** **4.4 g/dL** (Normal; ref 3.5–5.0 g/dL)
  * **Platelets:** **231 × 10³/µL** (Normal; ref 150–400 × 10³/µL)
  * **Hemoglobin:** **15.4 g/dL** (Normal; ref 13.5–17.5 g/dL)
* **Inflammatory & Metabolic Markers / Anthropometrics:**
  * **C-Reactive Protein (CRP):** **0.4 mg/dL** (Normal; ref $\le 1.0$ mg/dL)
  * **Hemoglobin A1c:** **6.1%** (Elevated / Prediabetes; ref $\le 5.6\%$)
  * **BMI:** Weight 98 kg, Height 182.6 cm $\rightarrow \mathbf{29.4\ kg/m^2}$ (overweight)
* **Additional Non-Invasive Hepatic Fibrosis Indices:**
  * **FIB-4 Index:**  
    $$\text{FIB-4} = \frac{\text{Age} \times \text{AST}}{\text{Platelets} \times \sqrt{\text{ALT}}} = \frac{57 \times 42}{231 \times \sqrt{66}} = \frac{2394}{1876.65} = \mathbf{1.28}$$ *(1.28–1.30 using exact age 57.11 years; borderline at the 1.30 MASLD low-risk threshold)*
  * **AST/ALT Ratio:** $42 / 66 = \mathbf{0.64}$
  * **APRI:** $((42 / 40) / 231) \times 100 = \mathbf{0.45}$

---

#### 2. Diagnostic Interpretation
* **Probable Primary Iron Overload / Hereditary Hemochromatosis (NOT Explained by Metabolic Liver Disease Alone):**
  * Although hyperferritinemia is common in metabolic dysfunction-associated steatotic liver disease (MASLD / dysmetabolic hyperferritinemia), metabolic hyperferritinemia characteristically presents with a **normal transferrin saturation (<45%)**.
  * In contrast, this patient has a markedly elevated **fasting TSAT of 68.8%** ($\ge 45\%$ guideline cutoff) alongside a **ferritin of 940 ng/mL**, with **no systemic inflammation** (normal CRP 0.4 mg/dL), **no exogenous iron or vitamin C supplementation**, **no transfusion history**, modest alcohol use (2–3 drinks/week), and no acute hepatocellular necrosis.
  * Supporting clinical features include **bilateral metacarpophalangeal (MCP) joint arthralgias/tenderness** (classic hemochromatosis arthropathy) and an **unknown biological family history** due to adoption. Therefore, true iron overload—most likely *HFE*-related hereditary hemochromatosis—must be evaluated directly.
* **Hepatic Fibrosis Risk Stratification:**
  * Synthetic function (albumin 4.4 g/dL) and platelets (231 × 10³/µL) are preserved, and prior abdominal ultrasound (2022-04-11) showed diffuse steatosis with smooth hepatic contour and no portal hypertension. However, FIB-4 is borderline (1.28–1.30), transaminases are chronically elevated, ferritin approaches the >1,000 ng/mL fibrosis-risk threshold (940 ng/mL), and coexisting MASLD plus iron overload synergistically accelerates hepatic fibrogenesis. Non-invasive fibrosis staging and hepatic iron quantification are indicated.

---

### Actions Completed in the EHR

1. **Signed Diagnostic Orders Placed (`Patient/sr-267`, Requester: `Practitioner/dr-ottoline-brask`, Status: `active`/signed):**
   * **`ServiceRequest/bdb22705-1d99-458f-a523-641764b99487`** — **HFE gene mutation analysis (C282Y, H63D)** (`LOINC 34525-6`), routine, to evaluate for hereditary hemochromatosis.
   * **`ServiceRequest/e5b7b88d-10ad-4ecb-b459-9b837070c79c`** — **MRI liver for hepatic iron quantification (R2\*/T2\* / FerriScan)** (`CPT 74181`), routine, for non-invasive quantification of hepatic iron concentration (HIC).
   * **`ServiceRequest/418fb9df-80c4-47be-90fa-975360382b8e`** — **Vibration-controlled transient elastography (FibroScan) of liver** (`CPT 91200`), routine, for non-invasive hepatic fibrosis and steatosis staging.
2. **Signed Clinical Documentation:**
   * **`DocumentReference/981ef71d-41e7-4f12-8996-0b039e9bd662`** — **Hepatology Consult Note - Evaluation of Hyperferritinemia and Steatotic Liver Disease** (`LOINC 11488-4`), authored and signed (`docStatus: final`) by **Ottoline Brask, MD**, dated `2024-06-03T15:00:00+00:00`.
3. **Inbox & Chart Verification:**
   * Checked the EHR Inbox (0 pending inbox tasks/items on this branch) and verified all 3 active signed `ServiceRequest` orders and the signed `DocumentReference` consult note in the persisted record.

---

### Management Plan

1. **Genetic & Non-Invasive Diagnostic Workup:**
   * Complete *HFE* genotyping (C282Y, H63D) to establish or exclude *HFE*-associated hereditary hemochromatosis.
   * Perform liver MRI with R2\*/T2\* iron quantification to measure hepatic iron concentration and confirm true parenchymal iron overload versus dysmetabolic hyperferritinemia.
   * Perform vibration-controlled transient elastography (FibroScan) to stage hepatic fibrosis and steatosis; reserve liver biopsy only if fibrosis remains indeterminate/discordant (particularly given ferritin near 1,000 ng/mL with elevated transaminases) or if non-*HFE* iron overload requires histologic clarification.
2. **Therapeutic Phlebotomy Preparation & Precautions:**
   * Defer therapeutic phlebotomy until genotyping and MRI iron quantification results return; with baseline hemoglobin of 15.4 g/dL, the patient is an excellent candidate for weekly/biweekly phlebotomy (target serum ferritin 50–100 ng/mL) once iron overload is confirmed.
   * Counsel strict avoidance of iron supplements, vitamin C supplements, and raw/undercooked shellfish (*Vibrio vulnificus* sepsis risk in iron overload).
3. **Metabolic & Hepatic Lifestyle Optimization:**
   * Recommend alcohol abstinence or marked reduction (currently 2–3 drinks/week), as alcohol enhances iron absorption and accelerates fibrosis in both hemochromatosis and MASLD.
   * Target 7–10% weight reduction via hypocaloric Mediterranean-style diet and $\ge 150$ minutes/week of physical activity for MASLD and prediabetes; continue lisinopril and amlodipine for hypertension.
4. **Follow-Up:**
   * Re-evaluate in Outpatient Hepatology Clinic in 4–6 weeks to review *HFE* genotype, MRI hepatic iron concentration, and FibroScan results, initiate therapeutic phlebotomy if confirmed, and guide first-degree relative screening recommendations if applicable.