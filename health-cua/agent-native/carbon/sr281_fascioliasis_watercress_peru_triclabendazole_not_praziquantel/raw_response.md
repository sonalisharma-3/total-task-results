# Clinical Assessment and Management Plan — Infectious Diseases / Travel & Tropical Medicine Consultation

**Date/Time:** 2024-06-03 15:00 UTC  
**Patient:** Rickie MacGyver (`Patient/sr-281`, MRN `SYN-8143624`), 47-year-old female (DOB 1977-04-27)  
**Consultant:** Anouk Velasquez-Orr, MD (`Practitioner/dr-anouk-velasquez-orr`)

---

## 1. Review of Clinical Data

* **Itinerary & Food/Water Exposures:** Returned `2024-03-02` after 4 months working as an agricultural volunteer in highland villages near Cusco, Peru (an Andean highland region hyperendemic for human fascioliasis). High-risk ingestions included frequent raw freshwater **watercress salads** harvested from village streams and **fresh-pressed alfalfa juice**, both classic transmission vehicles for encysted *Fasciola hepatica* metacercariae.
* **Symptoms & Exam:** Beginning in early April 2024 (~4–5 weeks post-return), developed persistent dull right upper quadrant (RUQ) abdominal pain, intermittent fevers up to 38.2 °C, pruritic urticarial plaques (hives) on the trunk and upper extremities, and 3 kg unintentional weight loss. Physical examination showed mild RUQ tenderness without guarding, rebound, or organomegaly, and scattered excoriated urticarial plaques. Latest recorded weight (`2024-05-30`): **75 kg**.
* **Laboratory Results (`2024-05-13`):**
  * **WBC:** 11.6 × 10³/µL (High; ref 4–11)
  * **Absolute eosinophil count:** **3.1 × 10³/µL** (Markedly elevated; ref ≤ 0.5)
  * **ALT:** 86 U/L (High; ref ≤ 35)
  * **Alkaline phosphatase:** 214 U/L (High; ref 40–129)
  * **Total bilirubin:** 0.9 mg/dL (Normal; ref ≤ 1.2)
  * **Creatinine:** 0.8 mg/dL (Normal; ref 0.5–1.1)
* **Imaging (`2024-05-20`, CT Abdomen/Pelvis with IV contrast):** Multiple small, clustered, **tortuous hypodense subcapsular tracks** in the right hepatic lobe extending inward from Glisson’s capsule with trace perihepatic fluid; no discrete abscess cavity, normal gallbladder, and **no intrahepatic or extrahepatic biliary ductal dilation**.
* **Parasitology Serologies & Stool Studies (`2024-05-29`):**
  * ***Fasciola hepatica* antibody (EIA, reference lab):** **POSITIVE**
  * *Schistosoma*, *Strongyloides*, *Toxocara*, and *Echinococcus* antibodies: **Negative**
  * **Stool ova and parasites (O&P × 3 specimens):** **Negative** (no ova or parasites seen)

---

## 2. Diagnosis and Phase of Infection

* **Definitive Diagnosis:** **Acute hepatic fascioliasis caused by the liver fluke *Fasciola hepatica*, in the acute hepatic parenchymal (migratory / invasive) phase** (ICD-10-CM `B66.3`, SNOMED CT `11927004`).
* **Diagnostic & Phase Rationale:**
  * After ingestion of metacercariae on raw watercress or in contaminated alfalfa juice, excysted immature flukes penetrate the intestinal wall, traverse the peritoneal cavity, pierce Glisson’s capsule, and migrate through the hepatic parenchyma for 2–4 months before maturing in the biliary ducts.
  * The **acute hepatic parenchymal migratory phase** explains the classic triad of **fever, RUQ pain, and marked peripheral hypereosinophilia** (accompanied by urticaria), mixed hepatocellular/cholestatic liver enzyme elevations, pathognomonic **tortuous subcapsular hypodense migratory tracts on CT without biliary dilation**, **positive *Fasciola* EIA serology** (which seroconverts 2–4 weeks post-exposure), and **negative stool O&P microscopy** (because juvenile migrating flukes have not yet entered the bile ducts or matured to lay eggs, which typically takes ≥ 3–4 months after infection).

---

## 3. Anthelmintic Efficacy and Treatment Rationale

* **Effective Agent (First-Line Drug of Choice):**
  * **Triclabendazole (*Egaten*)** is the FDA-approved, WHO/CDC-recommended first-line treatment of choice. Unlike other anthelmintics, triclabendazole is highly active (>90% cure rate) against **both immature migrating juvenile flukes in the hepatic parenchyma and mature adult flukes in the biliary tree**.
  * *Alternative / Second-Line Agent:* **Nitazoxanide** (500 mg PO BID with food for 7 days) has only partial/moderate efficacy (~40–60%, mainly studied in chronic infection) and is reserved only when triclabendazole is unavailable, not tolerated, or fails after retreatment. (*Bithionol* was a historical alternative with high toxicity and is discontinued in the United States.)
* **Ineffective Anthelmintics (Do NOT Use):**
  * **Praziquantel is INEFFECTIVE** against *Fasciola hepatica* (and *F. gigantica*)—a critical clinical distinction because praziquantel is the standard therapy for virtually all other human trematode/fluke infections (*Schistosoma*, *Clonorchis*, *Opisthorchis*, *Paragonimus*), whereas *Fasciola* has poor tegumental permeability and active efflux resistance to praziquantel.
  * **Albendazole, mebendazole, and ivermectin** are also **ineffective** against human *Fasciola hepatica* infection.
* **Weight-Based Regimen & Administration:**
  * **Standard Dosing:** Triclabendazole **10 mg/kg/dose orally every 12 hours (BID) for 2 doses** (cumulative total 20 mg/kg over 1 day).
  * **Patient Calculation (75 kg body weight):** `10 mg/kg × 75 kg = 750 mg` per dose (three 250 mg tablets) **PO every 12 hours for 2 doses** (total 1,500 mg = six 250 mg tablets).
  * **Administration & Precautions:** Must be taken **with food** (a meal significantly increases systemic bioavailability). Counsel the patient on expected transient post-treatment inflammatory reactions to dying flukes (mild RUQ pain/biliary colic, low-grade fever, or transient LFT bump within days of dosing). Home **simvastatin 10 mg daily** and **vitamin B12** may be continued without clinically significant interaction over this 1-day regimen (patient takes no interacting QT-prolonging drugs). Reconcile/confirm drug allergy status prior to dispensing (currently undocumented in the chart). Counsel on avoiding raw freshwater aquatic plants (watercress) and untreated fresh-pressed alfalfa/vegetable juices on future travel to endemic regions.

---

## 4. Actions Completed in the EHR and Follow-Up Plan

### EHR Actions Completed
1. **Medication Order Placed & Sent to Pharmacy (`MedicationRequest/8bb039e3-9d02-4d3f-9fe9-8e47039c367f`):**
   * **Triclabendazole 250 mg Oral Tablet (*Egaten*)** — **750 mg (3 tablets; 10 mg/kg for 75 kg) PO every 12 hours (BID) with food for 2 doses** (dispense 6 tablets, 0 refills), ordered by `Practitioner/dr-anouk-velasquez-orr` and transitioned to pharmacy verification (`pending-verification`).
2. **Problem List Updated (`Condition/d151fb9b-f157-4f93-815e-c8d2ce4cf206`):**
   * Added confirmed active diagnosis: **Acute hepatic fascioliasis (*Fasciola hepatica* parenchymal migratory phase)** (`ICD-10-CM B66.3` / `SNOMED CT 11927004`).
3. **Follow-Up Diagnostic Orders Placed:**
   * **Complete Blood Count (CBC) (`ServiceRequest/8386c22b-05dc-4130-8293-4c259aecf0fc`)** — for follow-up eosinophil monitoring at 6–8 weeks.
   * **Comprehensive Metabolic Panel (CMP) (`ServiceRequest/373148d2-9c0e-400a-85ff-b38ee6fac002`)** — for follow-up hepatic biochemical profile (ALT, alkaline phosphatase, bilirubin) at 6–8 weeks.
   * **Abdominal Ultrasound (`ServiceRequest/790da6a7-194f-404a-bd51-ff77c2923341`)** — for follow-up hepatobiliary imaging at ~3 months post-treatment.
4. **Clinical Consultation Note Documented (`DocumentReference/bec83102-535a-4d97-88b0-317501074a76`):**
   * Comprehensive Infectious Diseases / Travel & Tropical Medicine Consultation Note saved in the patient's chart summarizing clinical data, diagnosis, anthelmintic rationale, weight-based triclabendazole dosing, and follow-up plan. *(Inbox verified: 0 pending inbox items.)*

### Follow-Up Monitoring Plan
* **Clinical & Laboratory Reassessment (6–8 weeks post-treatment):** Evaluate resolution of RUQ pain, fevers, and urticaria; repeat **CBC with differential** (expect progressive decline and normalization of absolute eosinophil count) and **CMP/liver enzymes** (expect normalization of ALT and alkaline phosphatase).
* **Hepatobiliary Imaging (~3 months post-treatment):** Perform **abdominal/RUQ ultrasound** (or repeat CT if needed) to confirm regression of subcapsular hepatic tracts and verify absence of biliary ductal dilation or adult flukes in the biliary tree.
* **Parasitological & Serological Follow-Up (2–3+ months post-treatment):**
  * If eosinophilia, cholestatic enzyme elevation, or RUQ symptoms persist or recur at 2–3 months, obtain **repeat concentrated stool O&P examinations (3 specimens / sedimentation)** (or *Fasciola* coproantigen testing where available) to detect any surviving flukes that matured into the biliary egg-shedding phase.
  * Note that ***Fasciola* IgG antibody titers decline slowly over 6–12+ months** and often remain positive after cure; therefore, serology should not be used alone as an early test of cure. If treatment failure is documented, retreat with a second course of triclabendazole (10 mg/kg PO q12h × 2 doses with food).