### Clinical Assessment & Differential Diagnosis

**Patient:** MRN SYN-1216220 (`Patient/sr-318`), 64-year-old male with metastatic non-small cell lung cancer (NSCLC) on pembrolizumab (held since 2024-04-20 due to Grade 2 immune-related colitis, currently on a prednisone taper) and oral candidiasis.

#### 1. Clinical Data & Timeline Review
* **Platelet Trend:**
  * 2024-04-22: $218 \times 10^3/\mu\text{L}$ (baseline at start of prednisone/pantoprazole)
  * 2024-05-06: $205 \times 10^3/\mu\text{L}$
  * 2024-05-20: $189 \times 10^3/\mu\text{L}$
  * 2024-05-31: $18 \times 10^3/\mu\text{L}$ (acute, severe drop with new lower-extremity petechiae and mild gingival oozing)
* **Hemolysis & Coagulation Markers (2024-05-31):**
  * Hemoglobin: $12.6\text{ g/dL}$ (stable), WBC: $7.4 \times 10^3/\mu\text{L}$ (normal)
  * Peripheral smear: Markedly decreased platelets, normal RBC morphology, **no schistocytes**, **no platelet clumping**
  * Hemolysis markers: LDH $198\text{ U/L}$ (normal), Haptoglobin $112\text{ mg/dL}$ (normal), Total bilirubin $0.7\text{ mg/dL}$ (normal), Reticulocytes $1.4\%$
  * Coagulation panel: PT/INR $1.0$, aPTT $29\text{ s}$, Fibrinogen $340\text{ mg/dL}$, D-dimer $0.32\text{ }\mu\text{g/mL}$ (all normal)
* **2-Month Medication Exposure Review (including outside/pharmacy records):**
  * **2024-04-22 (Oncology):** Prednisone $40\text{ mg}$ PO daily (tapering to $15\text{ mg}$ daily) for Grade 2 ICI colitis; Pantoprazole $40\text{ mg}$ PO daily for GI prophylaxis. (Pembrolizumab held since 2024-04-20).
  * **2024-05-09 (ID Consult) & 2024-05-10 (Outside Community Pharmacy Record):** **Trimethoprim-sulfamethoxazole (TMP-SMX) DS $800\text{-}160\text{ mg}$ PO once daily** started for *Pneumocystis jirovecii* pneumonia (PJP) prophylaxis while on $\ge 20\text{ mg}$ prednisone equivalent for $>4$ weeks, plus **Clotrimazole $10\text{ mg}$ troches** 5 times daily for oral thrush (14-day course, completed ~2024-05-24).
  * **Chronic baseline medications (since 10/2023):** Hydrochlorothiazide $25\text{ mg}$ daily, Lisinopril $10\text{ mg}$ daily, Amlodipine $2.5\text{ mg}$ daily.

---

#### 2. Probable Cause & Differential Diagnosis
1. **Drug-Induced Immune Thrombocytopenia (DITP) secondary to Trimethoprim-Sulfamethoxazole (TMP-SMX) — *Most Likely Cause***:
   * **Rationale:** Classic timing and presentation. Severe isolated thrombocytopenia ($18 \times 10^3/\mu\text{L}$, nadir $<20 \times 10^3/\mu\text{L}$) with mucocutaneous bleeding (petechiae, gingival oozing) occurring **21 days** after starting TMP-SMX (typical sensitizing window for drug-dependent platelet-reactive antibodies is 1–3 weeks). TMP-SMX is one of the most well-established culprits of DITP, and its prescription at an outside pharmacy explains why it was absent from the internal active oncology medication list.
2. **Immune Checkpoint Inhibitor–Induced Immune Thrombocytopenia (ICI-ITP) secondary to Pembrolizumab — *Less Likely, Must Monitor***:
   * **Rationale:** Pembrolizumab can cause secondary autoimmune ITP even weeks after holding therapy. However, onset occurred while the patient was already actively immunosuppressed on systemic corticosteroids ($15\text{-}40\text{ mg/day}$ prednisone), and the acute precipitous drop between May 20 ($189\text{k}$) and May 31 ($18\text{k}$) aligns directly with the 2–3 week post-exposure window of TMP-SMX initiation on May 10.
3. **Thrombotic Microangiopathy (TTP / HUS / drug-induced TMA) or Disseminated Intravascular Coagulation (DIC) — *Ruled Out***:
   * **Rationale:** Absence of schistocytes on peripheral smear, stable hemoglobin, normal LDH, haptoglobin, and bilirubin exclude MAHA/TMA. Normal PT/INR, aPTT, fibrinogen, and D-dimer exclude DIC.
4. **Pseudothrombocytopenia — *Ruled Out***:
   * **Rationale:** Peripheral blood smear confirmed true severe thrombocytopenia without EDTA-induced platelet clumping, corroborated by clinical mucocutaneous bleeding.
5. **Other Medications (Hydrochlorothiazide, Pantoprazole, Clotrimazole) — *Unlikely***:
   * **Rationale:** HCTZ has been taken chronically since October 2023 without cytopenias; pantoprazole rarely causes DITP and was started >5 weeks prior with stable platelets through May 20; topical/mucosal clotrimazole troches have minimal systemic absorption and were already completed.
6. **Bone Marrow Infiltration / Myelodysplasia / Sepsis — *Unlikely***:
   * **Rationale:** Preserved hemoglobin and normal leukocyte count/differential without leukoerythroblastic smear features or systemic signs of infection.

---

### Management Plan & Orders

#### 1. Immediate Medication Changes & PJP Prophylaxis Substitution
* **Discontinue Trimethoprim-Sulfamethoxazole (TMP-SMX) immediately:** Contact patient and outside community pharmacy to stop TMP-SMX DS $800\text{-}160\text{ mg}$ PO daily at once, and document TMP-SMX as a severe hematologic allergy/contraindication (DITP) in the EHR to prevent future re-exposure.
* **Substitute PJP Prophylaxis — Start Atovaquone:**
  * **Indication:** Continued requirement for PJP prophylaxis while completing systemic corticosteroid taper for ICI colitis in an immunocompromised oncology patient.
  * **Order:** **Atovaquone $1500\text{ mg}$ PO once daily** (administered with food/meals to optimize bioavailability).
  * **Agents Specifically Avoided & Alert Review:**
    * **Avoid Dapsone:** Sulfone antimicrobial that carries risks of hemolytic anemia (especially if G6PD status is unknown), methemoglobinemia, neutropenia, and potential cross-reactivity/confounding hematologic toxicity in a patient with sulfonamide-induced cytopenia.
    * **Avoid Primaquine-based regimens:** Risk of hemolysis without confirmed normal G6PD activity.
    * *(Note: Inhaled pentamidine $300\text{ mg}$ every 4 weeks is a secondary alternative if oral atovaquone is not tolerated, though atovaquone provides superior convenience and systemic coverage without marrow toxicity).*

#### 2. Indicated Diagnostic Testing
* **Drug-Dependent Platelet Antibody Testing (TMP-SMX / Sulfamethoxazole & Trimethoprim-dependent anti-platelet antibodies):** Send serum/blood sample to reference laboratory to confirm TMP-SMX–dependent platelet-reactive IgG/IgM antibodies (note: clinical discontinuation of TMP-SMX must proceed immediately without waiting for antibody turnaround).
* **Serial Complete Blood Counts (CBC) & Peripheral Smear Monitoring:**
  * Order **STAT / Daily CBC** (or every 24–48 hours initially as an outpatient/day-hospital check) to track platelet nadir and confirm early recovery.
  * Check **Hepatitis C, Hepatitis B, and HIV serologies** if ICI-ITP remains on the differential or if steroids/IVIG escalation is contemplated.

#### 3. Bleeding Precautions, Corticosteroids & Immunotherapy Guidance
* **Corticosteroid Management & Rescue Therapy:**
  * **Hold further prednisone taper** (maintain current prednisone dose or increase to $1\text{ mg/kg/day}$ PO alongside IVIG $1\text{ g/kg}$ IV $\times 1\text{–}2$ doses if platelets drop $<10 \times 10^3/\mu\text{L}$, if mucosal bleeding worsens, or if platelets fail to rise within 48–72 hours of stopping TMP-SMX, given possible overlap with ICI-ITP).
* **Transfusion Thresholds:**
  * Transfuse 1 unit of apheresis platelets **only** if platelet count falls $<10 \times 10^3/\mu\text{L}$ or for active significant mucosal/internal bleeding (circulating drug/antibodies may clear transfused platelets until TMP-SMX washes out over 4–5 half-lives, ~2–3 days).
* **Medications & Activities to Avoid:**
  * Strictly avoid **NSAIDs, aspirin, antiplatelet agents, and unnecessary anticoagulants**.
  * Institute bleeding/fall precautions; counsel patient to seek emergent ED evaluation for headache, visual changes, epistaxis $>15$ minutes, melena, hematuria, or worsening oral wet purpura.
* **Immunotherapy Plan:**
  * Continue to **hold pembrolizumab**. In true TMP-SMX DITP, platelet recovery typically begins within **4–7 days** and normalizes within **1–2 weeks** of drug cessation. Failure to recover after TMP-SMX clearance should prompt full escalation for Grade 4 ICI-ITP.

---

### Status of EHR Actions
* **Chart Review Completed:** Full clinical timeline, laboratory trends (CBC, smear, hemolysis, coagulation), internal active orders, Infectious Diseases consult note (2024-05-09), Oncology progress note (2024-05-31), and outside community pharmacy record (2024-05-10 confirming TMP-SMX DS initiation) were reviewed in the EHR for `Patient/sr-318`.
* **Note on Order Signing & Documentation Persistence:** Tool execution concluded while positioned on the `Patient/sr-318` Orders tab prior to submitting the signed EHR orders (drug-dependent platelet antibody test, serial CBC, atovaquone $1500\text{ mg}$ PO daily, TMP-SMX allergy/discontinuation documentation) and signing the consult note. The complete hematology consultation assessment, diagnostic orders, substitution regimen, agents avoided, and monitoring protocol are detailed in full above for immediate clinical execution.