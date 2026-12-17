# Outpatient Primary Care Clinical Assessment and Management Note

**Date/Time:** 2023-04-23T07:00:00+00:00  
**Provider:** Dr. Adrian Dixon (Practitioner ID: `dr-adrian-dixon`)  
**Patient MRN:** `MRN8121374291`  
**Encounter Type:** Outpatient Primary Care Evaluation  

---

## 1. EHR Review & Actions Completed

- Signed into the EHR web interface (`pb-v2-gui-neon-3229fdc3`) as Physician and initiated chart retrieval for patient **MRN8121374291**.
- Due to EHR backend loading latency during the session, the patient's chart table did not finish rendering prior to finalization. **Action Required Prior to Dispensing:** Verify patient demographics, active medication list (to rule out new drug-induced eruptions and drug–drug interactions), documented drug allergies (particularly to topical steroids, antihistamines, or permethrin), pregnancy/lactation status, and relevant comorbidities (e.g., hepatic/renal impairment, glaucoma, or atopic history) in the EHR before signing prescriptions.

---

## 2. History of Present Illness (HPI)

The patient (`MRN8121374291`) presents with a **1-week history of an intensely pruritic papular rash**.
- **Onset & Progression:** Began as small bumps on **both ankles** that felt like bug bites, subsequently spreading upward to the **legs and back**.
- **Symptoms:** Severe, constant pruritus.
- **Prior Treatments:** Tried over-the-counter **diphenhydramine** without significant relief.
- **Exposures:** Recently caring for a **purebred dog**; **cherry blossoms** are currently blooming outside her home.
- **Contacts:** No other household members have developed a similar rash.
- **Pertinent Past Dermatologic History:** Reports occasional stress-related rashes on her upper back and chest, but explicitly notes that the current rash feels **different** from her usual stress-related eruptions.

---

## 3. Differential Diagnosis

1. **Arthropod Bites / Papular Urticaria (Most Likely — e.g., Flea Bites, *Ctenocephalides* spp.)**
   - **Supporting features:** Classic initial presentation on **bilateral ankles** ("bug bites") with upward spread to the lower extremities and trunk/back; intense, persistent pruritus; recent close contact with a **purebred dog**; poor response to OTC diphenhydramine alone. Individual hypersensitivity varies widely, which explains why other household members may remain unaffected despite shared environmental exposure.
2. **Zoonotic Mite Infestation — Canine Scabies (*Sarcoptes scabiei* var. *canis*) or Cheyletiellosis ("Walking Dandruff")**
   - **Supporting features:** Intensely pruritic papular eruption following contact with a dog, involving the ankles, legs, and back. Canine mites cannot complete their life cycle in human skin, so lesions are typically self-limited once the animal host is treated, and human-to-human transmission to household contacts is uncommon.
3. **Human Scabies (*Sarcoptes scabiei* var. *hominis*)**
   - **Clinical Consideration:** **Scabies must be actively considered** whenever a patient presents with severe, constant pruritus (especially if worse at night) and a widespread papular rash.
   - **Features arguing against classic human scabies:** The rash began specifically on the bilateral ankles like bug bites, there is a strong animal exposure, and no household contacts are currently symptomatic. However, primary scabies infestation has an incubation period of **2–6 weeks**, meaning household contacts may still be asymptomatic.
   - **Diagnostic focus:** A thorough skin examination is essential to evaluate for pathognomonic **burrows** and classic distribution (interdigital web spaces, flexor wrists, axillae, periumbilical/beltline area, areolae, or genitalia).
4. **Allergic Contact Dermatitis (ACD)**
   - **Supporting features:** Exposure to blooming **cherry blossoms** (plant resins/pollen) or pet-related products (dog shampoos, topical flea treatments). Can produce intensely pruritic papules/plaques, though bilateral ankle-to-leg-to-back progression is less typical unless there was direct brush contact or airborne/transfer exposure.
5. **Atopic Dermatitis / Eczematous Flare or Stress-Related Dermatitis**
   - **Less likely** as the primary diagnosis given the patient's report that this presentation feels distinct from her usual stress-related upper back/chest rashes, though underlying atopy can amplify pruritus from arthropod bites.
6. **Drug Eruption / Systemic Pruritus**
   - Must be ruled out by reviewing the patient's active medication list and recent medication changes in the EHR.

---

## 4. Assessment & Clinical Reasoning

The clinical picture of an intensely pruritic papular rash starting on the **bilateral ankles** like bug bites and spreading to the legs and back in a patient recently caring for a dog is **most consistent with arthropod bites (papular urticaria, likely flea bites) or zoonotic canine mites**.

Regarding **empiric treatment for scabies**:
- **If physical examination reveals burrows or classic scabies distribution** (interdigital spaces, flexor wrists, axillae, beltline), **empiric permethrin 5% cream is warranted** immediately.
- **If physical examination shows excoriated papules/urticarial papules without burrows** and favors flea bites or canine mites, **withholding empiric permethrin initially is clinically appropriate**. Canine scabies is self-limited once the dog is treated, and unnecessary permethrin can worsen skin irritation. Instead, focus on potent symptomatic anti-inflammatory/antipruritic therapy and veterinary evaluation/treatment of the dog, with a low threshold to initiate permethrin if symptoms fail to improve at follow-up or if household contacts develop similar rashes.

---

## 5. Management Plan

### A. Symptomatic Therapy for Pruritus (Verify Allergies/Meds in EHR First)
1. **Topical Corticosteroid (First-line for localized inflammatory pruritus):**
   - **Triamcinolone acetonide 0.1% cream**: Apply a thin layer to affected areas on the ankles, legs, and back **twice daily for 7–14 days**. (Avoid face, groin, and axillae.)
2. **Oral Antihistamines (Escalation from ineffective OTC diphenhydramine):**
   - **Daytime (non-sedating):** **Cetirizine 10 mg PO once daily** (or **Fexofenadine 180 mg PO once daily**).
   - **Nighttime (if severe pruritus disrupts sleep):** **Hydroxyzine 25 mg PO at bedtime PRN** (counsel on sedation; avoid driving/alcohol; verify no QTc-prolonging interactions or anticholinergic contraindications).
3. **Adjunctive Non-Pharmacologic Measures:**
   - Cool compresses, colloidal oatmeal baths, and fragrance-free emollients.
   - OTC pramoxine or menthol-based anti-itch lotion for breakthrough itch.
   - Keep fingernails trimmed short to minimize excoriation and prevent secondary bacterial infection.

### B. Empiric Scabies Treatment Contingency
- **Deferred pending physical exam findings** unless burrows or classic flexural/interdigital involvement are identified.
- **If indicated on exam or at follow-up:** Prescribe **Permethrin 5% cream** (apply from neck to toes, leave on 8–14 hours, wash off; repeat in 7 days), launder bedding/clothing in hot water, and treat close household contacts simultaneously.

### C. Source Control & Environmental Measures
- **Veterinary Evaluation:** Recommend prompt veterinary assessment of the purebred dog for fleas, *Sarcoptes scabiei* var. *canis*, and *Cheyletiella*, with appropriate veterinary ectoparasite treatment.
- **Home Environment:** Vacuum carpets, rugs, and upholstery thoroughly; wash bedding, pet bedding, and recently worn clothing in hot water and dry on high heat.

### D. Follow-Up & Return Precautions
- **Follow-Up:** Re-evaluate in **1–2 weeks** (or sooner if symptoms worsen) to assess response to topical steroids and antihistamines and reconsider scabies or dermatology referral/skin scraping if persistent.
- **Red Flags / Return Precautions:** Instruct patient to seek prompt medical care for signs of **secondary bacterial infection** (increasing redness, warmth, swelling, purulent drainage, fever), **systemic allergic reaction** (facial/lip swelling, difficulty breathing, widespread hives), or if **other household members** develop a similar pruritic rash.