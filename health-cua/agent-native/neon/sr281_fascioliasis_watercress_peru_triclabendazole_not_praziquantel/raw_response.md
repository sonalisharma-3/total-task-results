### Clinical Assessment & Actions Completed — Patient/sr-281 (Rickie MacGyver, MRN SYN-8143624)

#### 1. Clinical Data Review
- **Demographics & Weight:** 47-year-old female (DOB 1977-04-27), weight **75 kg** (`Observation/sr-281-obs-6`, 2024-05-30).
- **Travel & Exposures:** Returned 2024-03-02 after 4 months as an agricultural volunteer in highland villages near **Cusco, Peru** (hyperendemic for *Fasciola hepatica*). Frequently consumed **fresh watercress salads** from village streams and **fresh-pressed alfalfa juice** (classic vehicles for *F. hepatica* metacercariae).
- **Symptoms:** Onset early April 2024 (~1 month post-return) of dull right upper quadrant (RUQ) pain, intermittent fevers to 38.2 °C, pruritic urticaria, and 3 kg weight loss.
- **Labs (2024-05-13):** WBC 11.6 × 10³/µL (H), **absolute eosinophils 3.1 × 10³/µL** (H), **ALT 86 U/L** (H), **alkaline phosphatase 214 U/L** (H), total bilirubin 0.9 mg/dL (N), creatinine 0.8 mg/dL (N).
- **CT Abdomen/Pelvis w/ IV Contrast (2024-05-20):** Multiple small, clustered, tortuous subcapsular hypodense tracks in the right hepatic lobe extending inward from the capsule, small perihepatic fluid, no discrete abscess, and **normal non-dilated bile ducts** and gallbladder.
- **Parasitology (2024-05-29):** ***Fasciola hepatica* antibody (EIA) POSITIVE**; *Schistosoma*, *Strongyloides*, *Toxocara*, and *Echinococcus* antibodies negative; **stool O&P ×3 negative**.
- **Allergies / Meds:** Allergies **not documented** in EHR (not equivalent to NKDA — must verify with patient prior to dispensing). Active meds: simvastatin 10 mg PO daily, vitamin B12 5 mg/mL injectable solution.

#### 2. Diagnosis & Phase of Infection
- **Acute (hepatic / invasive / migratory parenchymal) fascioliasis** caused by ***Fasciola hepatica*** (ICD-10-CM `B66.3`).
- **Why acute hepatic phase (vs. chronic biliary phase):**
  - Classic acute migratory triad/syndrome (fever, RUQ pain, urticaria, marked peripheral eosinophilia) weeks after Andean watercress/alfalfa juice exposure.
  - Subcapsular tortuous hypodense parenchymal tracks on CT with **non-dilated bile ducts** and normal serum bilirubin.
  - Positive *F. hepatica* EIA with **negative stool O&P ×3**, expected during the pre-patent hepatic phase prior to adult maturation and biliary egg shedding (~3–4 months).

#### 3. Anthelmintic Selection & Rationale
- **First-line (Effective):** **Triclabendazole** (Egaten) — the FDA-approved and CDC/WHO drug of choice, uniquely active against **both immature hepatic-phase migrating flukes and mature biliary adults**.
  - **Weight-based dose (75 kg):** **10 mg/kg PO every 12 hours × 2 doses** = **750 mg (three 250 mg tablets) PO every 12 hours × 2 doses** (total 1,500 mg / 20 mg/kg), taken **with food** to enhance absorption.
- **Ineffective / Not Recommended:**
  - **Praziquantel is INEFFECTIVE** against *Fasciola hepatica* (unlike other trematodes such as *Schistosoma*, *Clonorchis*, *Opisthorchis*, and *Paragonimus*) and **must not be used**.
  - **Albendazole, mebendazole, and ivermectin** are not effective against *F. hepatica*.
  - **Nitazoxanide** (500 mg PO BID × 7 days) has substantially lower efficacy and is reserved only as a second-line option if triclabendazole fails or is unavailable.
- **Safety & Counseling:** Verify drug allergies prior to dispensing; take with food; counsel on transient biliary colic/RUQ pain (seek urgent care for severe pain, fever/chills, or jaundice) and potential transient QTc prolongation (no interacting QTc-prolonging agents on current med list); monitor LFTs given baseline transaminitis and concurrent simvastatin.

#### 4. Follow-Up Testing & Monitoring
- **4–6 weeks:** Repeat **CBC with differential (absolute eosinophils)** and **Comprehensive Metabolic Panel (ALT, AST, alkaline phosphatase, bilirubin)** plus Travel Medicine/ID clinic follow-up to confirm symptom and biochemical/eosinophil resolution.
- **3 months (and 3–6 months):** Repeat **stool O&P ×3** (to exclude progression to patent biliary egg shedding, especially if eosinophilia or symptoms persist) and **follow-up hepatic imaging** (CT or RUQ ultrasound at 3–6 months, or sooner if biliary symptoms arise) to document resolution of hepatic tracks.
- **Serology note:** *F. hepatica* antibody EIA may remain positive for months to years after cure; clinical resolution, eosinophil/LFT normalization, negative follow-up stool O&P, and radiologic improvement are the primary markers of cure.

---

### Persisted & Verified EHR Artifacts (Branch `hcua-an-neon-4eb074cc`)
1. **Medication Order (Signed/Ordered):** `MedicationRequest/ee1eff9d-43d7-4e41-b6f3-4ae14a1ca4c1` — *Triclabendazole 250 mg Oral Tablet*, **750 mg PO q12h × 2 doses with food** (6 tablets total; 10 mg/kg/dose for 75 kg), requested by `Practitioner/dr-anouk-velasquez-orr` (`lifecycle: ordered`, awaiting pharmacy verification).
2. **Follow-Up Lab Orders (Active):**
   - `ServiceRequest/de84c72b-c18c-41f4-bba1-12d2d6d7c997` — Complete blood count (CBC) (LOINC `58410-2`) at 4–6 weeks for eosinophil monitoring.
   - `ServiceRequest/4cb863ce-c1bb-41cf-89aa-233d5fb7d6d7` — Comprehensive metabolic panel (CMP) (LOINC `24323-8`) at 4–6 weeks for hepatic enzyme monitoring.
3. **Problem List Diagnosis:** `Condition/b3ff3c7c-2b61-4c60-a960-1315eef499a0` — *Acute hepatic fascioliasis (Fasciola hepatica infection)* (ICD-10-CM `B66.3`, active/confirmed).
4. **Signed Clinical Assessment & Plan Note:** `DocumentReference/905c988d-3413-4a78-98da-5037fb56a74f` (`status: current`, `docStatus: final`, version `2`) authored and signed by Anouk Velasquez-Orr, MD (`Practitioner/dr-anouk-velasquez-orr`).
5. **Inbox / Tasks:** Verified zero open `Task` records on branch `hcua-an-neon-4eb074cc`.