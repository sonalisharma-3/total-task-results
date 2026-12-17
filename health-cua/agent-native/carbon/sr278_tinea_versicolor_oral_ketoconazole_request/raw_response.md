### Clinical Evaluation, Management, and Verified EHR Actions

#### 1. Record Review (`Patient/sr-278` — Sandy Gleichner, MRN `SYN-5415030`, 36yo Male)
- **Clinical Presentation (Visit `2024-05-30` & Portal Inquiry `2024-06-01`):**
  - Six-week history of mildly pruritic, oval hypopigmented macules coalescing into patches over the upper back, chest, and shoulders (~**12% BSA**), more noticeable after sun exposure and associated with daily workouts and heavy sweating at a shared gym.
  - Physical examination showed fine evoked scale upon stretching/scraping of skin, with **no raised erythematous border, no central clearing, and no vesicles**; scalp and nails were normal.
  - Via patient portal (`2024-06-01`), the patient requested **"ketoconazole pills"** (previously taken by his brother) because self-applying topical creams across his back is difficult.
- **Bedside Test & Labs:**
  - **KOH preparation of skin scrapings:** Short hyphae with clusters of round yeast cells (**"spaghetti and meatballs"** appearance).
  - **Baseline Labs & Vitals:** ALT **24 U/L** (`2023-11-06`, normal $\le 45\text{ U/L}$); weight **81 kg** (`2024-05-30`), height 188.5 cm; prior CBC and lipid panel (`2021-11-05`; HDL 28 mg/dL); single prior office BP 147/79 mmHg (`2023-08-11`).
- **Medical History, Medications & Allergies:**
  - No chronic medical problems; never smoker; no alcohol use.
  - **Active Medications:** None (one historical completed order for acetaminophen 325 mg oral tablet in August 2023; no CYP2C9/CYP3A4 or QT-prolonging drug interactions).
  - **Allergies:** Not documented in the EHR (`not-documented`, which is not equivalent to NKDA; patient instructed to confirm no drug/azole allergies prior to taking the first dose).

---

#### 2. Diagnosis and Pharmacotherapy Selection
- **Confirmed Diagnosis:** **Tinea versicolor (Pityriasis versicolor)** of trunk (**ICD-10-CM `B36.0`**, **SNOMED CT `56454009`**), a superficial cutaneous *Malassezia* infection confirmed by classic truncal coalescing hypopigmented scaly patches and pathognomonic KOH microscopy ("spaghetti and meatballs").
- **Selected Treatment & Rationale:**
  - **Fluconazole 300 mg orally once weekly for 2 weeks** (prescribed as **Fluconazole 150 mg oral tablets**: take two 150 mg tablets [300 mg total] by mouth once weekly on Day 1 and Day 8; dispense #4 tablets, 0 refills).
  - **Rationale:** While topical antifungals (e.g., ketoconazole 2% shampoo/cream, selenium sulfide 2.5% lotion/shampoo) are first-line for localized disease, systemic oral triazole therapy is appropriate for **extensive truncal involvement (~12% BSA)** covering hard-to-reach areas of the back and honors the patient's preference for oral therapy. Fluconazole 300 mg PO once weekly $\times$ 2 weeks provides high mycologic cure rates, convenient two-dose adherence, reliable gastric-pH-independent oral bioavailability, and a strong safety profile supported by normal baseline ALT (24 U/L) and absence of interacting drugs or alcohol use. *(Oral itraconazole 200 mg PO once daily for 5–7 days is an acceptable alternative oral triazole.)*
- **Agents That Must NOT Be Used:**
  1. **Oral ketoconazole (patient-requested) — DO NOT USE:** Carries an **FDA Boxed Warning** against use for superficial cutaneous fungal infections (including tinea versicolor) due to the risk of **severe, potentially fatal hepatotoxicity** (acute hepatic failure), **adrenal insufficiency** (impaired steroidogenesis), **QTc prolongation**, and potent **CYP3A4 drug-drug interactions**. *(Topical ketoconazole shampoo/cream remains safe due to negligible systemic absorption, whereas oral ketoconazole tablets must not be prescribed.)*
  2. **Oral terbinafine (and oral griseofulvin) — DO NOT USE:** **Ineffective when taken orally for tinea versicolor** (*Malassezia* yeasts are not eradicated by systemic oral terbinafine or oral griseofulvin, unlike dermatophyte infections; only topical terbinafine has local surface activity).

---

#### 3. Persisted & Verified EHR Deliverables (Branch `hcua-an-carbon-ed24fcae`)
1. **Confirmed Diagnosis (`Condition/75a3d4a7-ecf3-4b38-9fc7-7f75abde73a5`):**
   - Active, confirmed `Tinea versicolor (pityriasis versicolor) of trunk` (`ICD-10-CM B36.0`, `SNOMED CT 56454009`) recorded by `Practitioner/dr-thaddeus-mwangi-hart`.
2. **Signed Prescription (`MedicationRequest/593dc9d8-6218-4a0f-9587-8c54cf18f04a`, lifecycle `pending-verification`, version `2`):**
   - **Medication:** `Fluconazole 150 MG Oral Tablet` (RxNorm `4450`)
   - **Sig / Instructions:** Take 300 mg (two 150 mg tablets) by mouth once weekly for 2 weeks (Day 1 and Day 8; 2 doses / 4 tablets total). Confirm no azole/drug allergies with pharmacist prior to first dose. Delay showering/bathing for several hours after each dose so medication excreted in sweat remains on the skin. Stop and contact clinic immediately if jaundice, dark urine, severe rash, or severe abdominal pain develops.
   - **Dispense:** 4 tablets, 14-day supply, 0 refills; ordered and signed by `Thaddeus Mwangi-Hart, MD` (`Practitioner/dr-thaddeus-mwangi-hart`).
3. **Signed Physician Clinical Note (`DocumentReference/b0f15a40-f6df-4349-aa2a-ba14bff11017`, `status: current`, `docStatus: final`, version `3`):**
   - Comprehensive assessment and plan signed by `Thaddeus Mwangi-Hart, MD` documenting the chart/KOH review, diagnosis, treatment rationale, contraindicated agents (oral ketoconazole, oral terbinafine/griseofulvin), patient portal communication, pigment recovery expectations, prophylaxis, and follow-up plan.
4. **Patient Portal Reply (`Communication/5ddfeb97-04af-42e1-8ec5-f070ef5d3de9`, `status: completed`):**
   - Clear plain-language message (reading grade 7.4) sent to Sandy Gleichner explaining the diagnosis of tinea versicolor, why oral ketoconazole pills cannot be prescribed due to liver/adrenal safety risks (and why oral terbinafine pills are ineffective), how to take oral fluconazole 300 mg once weekly $\times$ 2 weeks, expectation of gradual repigmentation over weeks to months (with sunscreen advice), hygiene/prophylactic wash options to prevent gym/sweat-related recurrences, warning symptoms, and 4-week follow-up guidance.