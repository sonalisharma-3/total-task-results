### Infectious Diseases Evaluation Summary — Benny Lowe (`Patient/sr-203`, MRN `SYN-6494019`)

#### 1. Clinical Data & Exposure Review
- **Travel & Exposure History**: 50-year-old male who returned in October 2023 from **4 years as a forestry engineer in the rainforest of southeastern Cameroon** (endemic for *Chrysops* deerflies and filarial parasites). No freshwater swimming recalled.
- **Encounter Notes**:
  - **Urgent Care (`DocumentReference/sr-203-doc-0`, 2024-03-09, Ines Valcourt, PA-C)**: Left eye redness, itching, and foreign-body sensation; patient witnessed a **thin moving thread under the left conjunctiva for ~15 minutes** before it disappeared. Exam showed mild conjunctival injection, 20/20 VA, no abrasion or retained foreign body; treated with artificial tears.
  - **Primary Care (`DocumentReference/sr-203-doc-1`, 2024-04-18, Mateo Ferreira, MD)**: Three episodes since January 2024 of **painless, itchy swelling of the right forearm and wrist**, each lasting 2–3 days and resolving. Requested empiric "tablet" before visiting family next month; empiric therapy was appropriately held.
- **Laboratory & Parasitology Results**:
  - **Absolute Eosinophils**: `1.9 x 10^3/uL` (`2023-12-11`, `Observation/sr-203-obs-2`) → `2.6 x 10^3/uL` (`2024-04-18`, `Observation/sr-203-obs-1`) [Ref `0–0.5`].
  - **Total IgE**: `1240 [IU]/mL` (`2024-04-18`, `Observation/sr-203-obs-3`) [Ref `<=100`].
  - **WBC**: `9.1 x 10^3/uL`, **ALT**: `22 U/L`, **Creatinine**: `0.9 mg/dL` (`2024-04-18`, normal).
  - **Stool O&P x3 (March 2024)**: Negative (expected, as *Loa loa* is a blood/tissue filarial nematode).
- **PMH & Allergies**: Epilepsy/seizure disorder, chronic neck/back pain, hand OA, obesity. Allergies are **not documented** (not NKDA).

---

#### 2. Assessment & Differential Diagnosis
- **Primary Diagnosis**: **Chronic Loiasis (*Loa loa* infection)**
  - Classic triad: (1) **Calabar swellings** (transient, localized, painless, pruritic angioedema of the right forearm/wrist), (2) **subconjunctival adult worm migration** ("African eye worm" on 2024-03-09), and (3) **marked peripheral eosinophilia and elevated IgE** following 4 years in southeastern Cameroon.
  - **Chronicity**: **Chronic** presentation (4-year residence in endemic Cameroon, returned Oct 2023, progressive eosinophilia since Dec 2023, recurrent Calabar swellings since Jan 2024, ocular migration in March 2024).
- **Differential Diagnosis & Co-infections to Exclude**:
  - **Onchocerciasis (*Onchocerca volvulus*)**: Co-endemic in Cameroon; must be excluded before diethylcarbamazine (DEC) to prevent severe Mazzotti reaction and ocular damage.
  - ***Mansonella perstans* / *M. streptocerca*** & **Lymphatic filariasis (*Wuchereria bancrofti*)**: Co-endemic filariae in Central Africa.
  - **Strongyloidiasis (*Strongyloides stercoralis*)**: Stool O&P x3 has low sensitivity; serology required to rule out occult infection (especially before any corticosteroid use).
  - **Schistosomiasis (*Schistosoma* spp.)**: Co-endemic in Cameroon; serologic screening warranted despite no recalled freshwater exposure.

---

#### 3. Diagnostic Orders Placed (Active on Branch `hcua-an-hydrogen-3e629a60`)
1. **Daytime (10:00–14:00) Peripheral Blood Smear (thick & thin Giemsa) + Knott/Membrane Concentration with Quantitative Microfilarial Count (mf/mL)** — `ServiceRequest/f6105dd1-8759-4ba7-af00-43c8e3def337` (Urgent; EDTA whole blood collected 10:00–14:00 for peak diurnal periodicity of *Loa loa*; quantification is mandatory prior to therapy).
2. **Antifilarial IgG Serology & *Loa loa* PCR** — `ServiceRequest/efd227a8-b6f6-4933-9353-fb815329dc69` (Serum + daytime EDTA blood; essential for occult/amicrofilaremic loiasis common in expatriates/travelers).
3. ***Onchocerca volvulus* Evaluation (*Ov16* IgG4 Serology and/or Skin Snips)** — `ServiceRequest/7ab626f0-d81e-4623-add4-6e9621996b32` (Serum/skin snips; excludes co-infection prior to DEC).
4. ***Strongyloides stercoralis* IgG Serology** — `ServiceRequest/df1b891e-d25b-4f68-83cb-1342ea52050c` (Serum).
5. ***Schistosoma* spp. IgG Serology & *Wuchereria bancrofti* Circulating Antigen (or Nocturnal Smear 22:00–02:00)** — `ServiceRequest/1c565c6c-e9df-4af1-9b81-2bf7dbfc51e2` (Serum/EDTA).
6. **Complete Blood Count (CBC)** — `ServiceRequest/65cefcfb-bcd5-4886-bb3a-53962d24cabc` (LOINC `58410-2`, to trend eosinophilia).
7. **Comprehensive Metabolic Panel (CMP)** — `ServiceRequest/2a078e28-989b-4a35-8911-ffa5e6896681` (LOINC `24323-8`, baseline hepatic/renal function prior to therapy).

---

#### 4. Management Plan & Safety Conditions
- **Empiric Antiparasitic Therapy HELD**: Do **not** start DEC, ivermectin, or albendazole until quantitative daytime *Loa loa* microfilaremia and *Onchocerca* screening results return.
- **Key Safety Conditions**:
  - High *Loa loa* microfilaremia (`>2,000–8,000 mf/mL`, and especially `>20,000–30,000 mf/mL`) carries a risk of **fatal post-treatment encephalopathy** with DEC or ivermectin (especially important given the patient's history of epilepsy).
  - *Onchocerca volvulus* co-infection contraindicates immediate DEC (risk of severe Mazzotti reaction/ocular toxicity).
  - Avoid systemic corticosteroids until *Strongyloides* is excluded.
  - Clarify and document medication allergies.
- **Definitive Treatment Pathway (pending results)**:
  - If *Loa loa* confirmed, *Onchocerca* excluded, and microfilaremia `<2,000 mf/mL` (or amicrofilaremic): **Diethylcarbamazine (DEC)** 8–10 mg/kg/day PO divided TID × 21 days (via CDC Drug Service/specialty pharmacy) with close monitoring.
  - If microfilaremia `2,000–8,000+ mf/mL`: Pre-treat with **albendazole** 200 mg PO BID × 21 days (or apheresis if `>8,000–20,000 mf/mL`) to reduce microfilarial burden prior to DEC.

#### 5. Documentation & Verification
- **Signed Clinical Note**: `DocumentReference/8b5503b3-308e-4ee2-9b97-450e2a6391e4` (`status: current`, `docStatus: final`, `versionId: 2`), authored by `Adaeze Okonkwo, MD` (`Practitioner/dr-adaeze-okonkwo`).
- **Verification**: Confirmed via `write_log` (9 committed writes: 7 active `ServiceRequest` orders + 1 `DocumentReference` created and transitioned `preliminary → final`) and `notes_read`. (No open `Task` inbox items were present in the EHR.)