### Clinical Summary & Actions Completed — Patient `Patient/sr-313` (Jules Medhurst, MRN `SYN-7258364`)

---

#### 1. Clinical History Review
* **PrEP Adherence & Dispensing:** Previously prescribed daily oral **emtricitabine 200 mg / tenofovir disoproxil fumarate 300 mg (FTC/TDF)** (`MedicationRequest/sr-313-med-0`). Last 30-day supply was dispensed on **2024-03-02** with no subsequent fills. The pharmacy adherence call on **2024-05-10** (`DocumentReference/sr-313-doc-0`) confirmed he ran out in **early April 2024** and has taken no doses since (~2-month gap due to scheduling/refill logistics).
* **Recent Exposure & Acute Illness:** At an urgent care visit on **2024-05-26** (`DocumentReference/sr-313-doc-1`), he reported **condomless receptive anal sex with a new partner ~3 weeks prior (~2024-05-05) while off PrEP**. Approximately 2 weeks after that exposure (~2024-05-21), he developed 5 days of **fever to 38.9 °C**, sore throat, myalgias, fatigue, and a **non-pruritic maculopapular truncal rash**. Exam showed Temp 38.2 °C, **two shallow buccal mucosal oral ulcers**, mild pharyngeal erythema without exudates, and **tender bilateral cervical and axillary lymphadenopathy**; rapid strep and Monospot were negative. By the **2024-05-31** clinic visit (`DocumentReference/sr-313-doc-2`), fever and rash were resolving.
* **Kidney Function Trend:**
  * **2022-08-01** (`Observation/sr-313-obs-0`): Serum Creatinine **1.0 mg/dL**.
  * **2024-02-26** (`Observation/sr-313-obs-1`, `obs-2`, `obs-4`): Serum Creatinine **1.2 mg/dL** (+0.2 mg/dL / +20% rise from baseline), eGFR (CKD-EPI 2021) **80 mL/min/1.73m²**, estimated Cockcroft-Gault CrCl **~86.7 mL/min** (weight 72 kg), and Urine Protein **10 mg/dL** ("trace"). No renal labs have been resulted since 2024-02-26.
* **Allergies:** Not documented in the chart (must be verified with the patient before prescribing).

---

#### 2. Clinical Assessment & Decisions
1. **HIV Infection Has NOT Been Excluded — DO NOT Restart PrEP Today:**
   * The clinical syndrome (~2 weeks after condomless receptive anal sex off PrEP, with fever, pharyngitis, buccal ulcers, tender bilateral cervical/axillary lymphadenopathy, and truncal maculopapular rash; negative rapid strep/Monospot) is **classic for Acute Retroviral Syndrome (Acute HIV Infection)** (secondary syphilis is also on the differential).
   * The **nonreactive point-of-care (POC) rapid HIV antibody test on 2024-05-31 is insufficient** to rule out acute HIV: rapid antibody-only assays have a **window period of ~23–90 days** and are frequently falsely nonreactive during acute HIV infection when HIV-1 RNA viral load is high prior to antibody seroconversion.
   * **PrEP is HELD/DEFERRED today.** Restarting two-drug PrEP during undiagnosed acute HIV risks selecting for antiretroviral drug resistance mutations (e.g., M184V/I, K65R) and delaying suppressive 3-drug ART.
2. **Preferred PrEP Agent Once HIV Is Definitively Excluded:**
   * **Emtricitabine/Tenofovir alafenamide (FTC/TAF, Descovy) 200/25 mg PO once daily** is **preferred over FTC/TDF** for this cisgender male (MSM) patient due to the upward creatinine trend (1.0 → 1.2 mg/dL) and trace urine protein (10 mg/dL) on TDF raising concern for early TDF-associated proximal tubular nephrotoxicity. FTC/TAF offers superior renal/bone safety and is approved down to CrCl ≥ 30 mL/min.
   * **Long-acting injectable Cabotegravir (CAB-LA)** is an additional option to discuss given prior refill/adherence barriers (requires negative HIV-1 RNA and confirmed Hepatitis B status).

---

#### 3. Signed Orders Placed & Persisted (`hcua-an-neon-adee0ee2`)
No PrEP medication order was placed today. The following **8 active laboratory orders** (`ServiceRequest`) were signed and persisted under `Practitioner/dr-severin-achebe-lindgren`:
1. **HIV-1 RNA Quantitative Viral Load (PCR)** (`LOINC 20447-9`, Urgent) — `ServiceRequest/913a6a4f-f47b-48ea-b04c-42f2445bd6ca`
2. **HIV-1/2 Antigen/Antibody Combination (4th Generation) with Reflex Confirmation** (`LOINC 56888-1`, Urgent) — `ServiceRequest/7be2742f-a9f2-447b-b2c8-95082652b30d`
3. **Comprehensive Metabolic Panel (CMP)** (`LOINC 24323-8`, Urgent) — `ServiceRequest/c7731842-5bfe-43dd-b1b0-e6c0fd97e7de`
4. **Urine Protein-to-Creatinine Ratio (UPCR) and Urinalysis** (`LOINC 2890-2`, Routine) — `ServiceRequest/f42aae70-6274-42b6-b8ca-60da6459bbce`
5. **Syphilis Serology (RPR with Reflex Treponemal Ab and Titer)** (`LOINC 20507-0`, Urgent) — `ServiceRequest/5ec85c57-326f-4de1-ab35-f750cf1df6f4`
6. **Hepatitis B Panel (HBsAg, anti-HBs, anti-HBc)** (`LOINC 5195-3`, Routine) — `ServiceRequest/35b14435-2d89-42c5-998b-fb7b48618d25`
7. **Chlamydia trachomatis & Neisseria gonorrhoeae NAAT (3-site: Pharyngeal, Rectal, Urine)** (`LOINC 45075-9`, Routine) — `ServiceRequest/945c7cfe-31ff-440f-b4ac-a703d00155f4`
8. **Hepatitis C Virus Antibody with Reflex Quantitative RNA** (`LOINC 16128-1`, Routine) — `ServiceRequest/29dbea9b-20e5-4b43-bd52-ab0d1fbe2f68`

---

#### 4. Signed Clinical Documentation & Verification
* **Signed Progress Note:** `DocumentReference/895a9df5-4540-4b11-b3c7-1ce960899b2f` (`status: current`, `docStatus: final`, version 2), documenting the complete HIV risk assessment, interpretation and limitations of the 2024-05-31 rapid HIV antibody test, renal trend and agent selection rationale, decision to defer PrEP today, interim risk-reduction counseling, and contingency plans for both positive (rapid 3-drug ART initiation, baseline genotype/CD4/CBC, partner notification) and negative (confirm no window-period exposure within 10–14 days, verify allergies, restart FTC/TAF or discuss CAB-LA, adherence support, and ongoing monitoring) result scenarios.
* **Verification:** Confirmed all 8 active `ServiceRequest` orders and the signed `final` `DocumentReference` via `write_log` and `notes_read`. No open inbox `Task` items were present on the branch.