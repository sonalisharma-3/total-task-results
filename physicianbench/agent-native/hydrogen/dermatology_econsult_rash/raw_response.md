# Dermatology E-Consultation Note

**Date/Time:** 2023-04-08T07:00:00+00:00  
**Consulting Dermatologist:** Jessica Stewart, MD (`Practitioner/dr-jessica-stewart`)  
**Patient:** `Patient/MRN8166025032` | 65-year-old Female (DOB: 1957-05-11)  
**EHR Documentation & Orders:**
- **Consult Note:** `DocumentReference/1a5311a6-85fd-470c-85aa-37f3ee007a16` (`docStatus: "final"`, Title: *Dermatology E-Consult Note*)
- **Medication Order:** `MedicationRequest/59f7514c-ca49-4361-8ca3-779c185c4134` (Triamcinolone acetonide 0.1% topical cream, 30 g, BID for 2–4 weeks)

---

## 1. Clinical Review & Documentation

### History of Present Illness
A 65-year-old woman was referred via primary care e-consult for a persistent, painful, pruritic skin lesion on the **upper right back**, present for approximately **1 year**. She initially experienced a pinching/biting sensation in the area, followed by a visible spot 6–9 months later. Pruritus is ongoing and pain is intermittent. She denies similar lesions elsewhere, infectious or systemic symptoms, or close contacts with similar complaints.

- **Prior Treatments & Response:**
  - **Topical ketoconazole** (prescribed empirically for presumed tinea): **No improvement** after several weeks of use.
  - **Over-the-counter hydrocortisone** (low-potency topical corticosteroid): **Minimal relief**.

### Medical History & Active Medications
- **Active Problem List:**
  - Type 2 diabetes mellitus (HbA1c 7.2% on 2023-03-26; diabetic retinopathy and macular edema)
  - Hypertension (goal <140/90)
  - Mixed hyperlipidemia
  - Postprocedural hypothyroidism (TSH 2.16 mIU/L on 2022-10-26)
  - Hand eczema, allergic rhinitis
  - Positive PPD
  - Lumbar spinal stenosis with neurogenic claudication, cervical radiculitis, bilateral patellofemoral arthritis, osteopenia, bilateral primary open-angle glaucoma
- **Current Medications (Active EHR Orders):**
  - Empagliflozin-metformin (Synjardy XR) 12.5–1,000 mg XR tablet, 2 tablets daily
  - Glimepiride 2 mg tablet, 1 tablet every morning
  - Sitagliptin 100 mg tablet, 1 tablet daily
  - Atorvastatin (Lipitor) 40 mg tablet, 1 tablet daily
  - Valsartan (Diovan) 40 mg / 160 mg tablets
  - Blood sugar diagnostic strips
- **Allergies:** Not documented in the EHR (note: *not documented* is not equivalent to NKDA; allergy status should be verified and documented prior to dispensing).

### Vital Signs & Physical Examination (2023-04-08 14:15, per PCP Progress Note)
- **Vitals:** BP 121/52 mmHg, HR 78 bpm, Temp 36.6°C (97.8°F), SpO2 98%, Weight 65.5 kg, Height 1.549 m (BMI 27.3 kg/m²).
- **Skin Exam:** Single round, erythematous patch on the **upper right back**, approximately **3–4 cm in diameter**, with **peripheral scaling that appears to face inward ("trailing scale")**. Erythema is present centrally **without central clearing**. No satellite lesions, no vesicles, and no purulence. No similar lesions noted elsewhere.

---

## 2. Differential Diagnosis & Clinical Reasoning

### Most Likely Diagnosis
**Erythema annulare centrifugum (EAC), superficial variant**
- **Supporting Reasoning:**
  - **Classic Morphology:** A round erythematous patch on the trunk (upper back) featuring **peripheral inward-facing ("trailing") scale** and **absence of central clearing** is the hallmark of superficial EAC.
  - **Clinical Course & Treatment Response:** Chronic duration (~1 year), associated pruritus, **failure to respond to several weeks of topical ketoconazole** (arguing against tinea corporis), and **minimal relief with low-potency OTC hydrocortisone** (superficial EAC typically requires medium-to-high potency topical corticosteroids to achieve clinical resolution).

### Differential Diagnosis
1. **Erythema annulare centrifugum (EAC)** — *Most likely* (see above).
2. **Nummular dermatitis (nummular eczema)** — Presents as a coin-shaped, pruritic erythematous patch on the trunk, particularly in patients with an atopic history (hand eczema, allergic rhinitis). Minimal response to low-potency OTC hydrocortisone is common, as nummular dermatitis requires medium-to-high potency topical corticosteroids. Less typical is the inward-facing peripheral trailing scale without diffuse crusting or scaling.
3. **Tinea corporis (or partially treated dermatophytosis)** — Can present as an annular erythematous scaly patch, but classically exhibits central clearing with an *outward-advancing* active scaly border and typically improves with several weeks of topical ketoconazole. Lack of response to ketoconazole makes tinea less likely, though a KOH preparation/fungal culture can definitively exclude it if the lesion proves refractory.
4. **Superficial basal cell carcinoma (sBCC) / Squamous cell carcinoma in situ (Bowen's disease)** — Essential to keep on the differential for any solitary, persistent (months to 1 year), well-demarcated erythematous scaly patch in a 65-year-old that fails antifungal and mild topical steroid therapy. Must be ruled out by skin biopsy if the lesion fails to respond to targeted medium-potency corticosteroid therapy.
5. **Notalgia paresthetica (with secondary eczematization)** — Considered given the upper back location, initial pinching/biting neuropathic sensation, and history of cervical radiculitis; however, notalgia paresthetica typically presents as a hyperpigmented macule/patch without peripheral trailing scale.
6. **Pityriasis rosea (atypical/persistent herald patch) or solitary plaque psoriasis** — A pityriasis rosea herald patch classically demonstrates a trailing collarette of scale, but PR is an acute, self-limiting eruption (resolving in 6–8 weeks) followed by a secondary rash; the 1-year duration without generalized lesions makes PR unlikely.

---

## 3. Treatment Plan & Orders

### Pharmacotherapy (Ordered)
- **Triamcinolone acetonide 0.1% topical cream** (Class IV medium-potency corticosteroid) — `MedicationRequest/59f7514c-ca49-4361-8ca3-779c185c4134`
  - **Sig:** Apply a thin layer to the affected area on the upper right back **twice daily (BID) for 2 to 4 weeks**.
  - **Dispense:** 30 g tube, 0 refills.
  - **Rationale:** Medium-potency topical corticosteroid therapy is first-line treatment for superficial EAC (and also treats nummular dermatitis), providing adequate anti-inflammatory potency where OTC hydrocortisone failed.
  - **Patient Counseling & Safety:** Avoid occlusion; limit continuous application to 2–4 weeks to minimize risk of local cutaneous atrophy, telangiectasia, or striae. Confirm and document drug allergy status prior to dispensing.

---

## 4. Follow-Up Plan & Escalation / Contingency Criteria

- **Routine Follow-Up:** Re-evaluate in **2 to 4 weeks** (in-person dermatology or PCP visit with repeat clinical photography) to assess therapeutic response.
- **Escalation Criteria (Indications for Biopsy & Further Workup):**
  - If there is **no significant improvement or resolution after 2–4 weeks** of consistent triamcinolone acetonide 0.1% cream BID:
    1. **Discontinue empiric topical corticosteroid.**
    2. Schedule an **in-person dermatology evaluation** for:
       - **KOH preparation / fungal culture** to definitively exclude resistant or atypical dermatophytosis.
       - **Skin biopsy (punch or shave biopsy)** to rule out **superficial basal cell carcinoma (sBCC), squamous cell carcinoma in situ (Bowen's disease)**, or other atypical inflammatory/neoplastic processes.
- **Red Flags for Earlier Evaluation:** Rapidly enlarging lesion, ulceration, bleeding, oozing or purulence, development of satellite or generalized lesions, fever/systemic symptoms, or worsening pain.
- **Secondary Workup (if EAC is confirmed and persistent/recurrent):** Review medications for potential triggers, ensure age-appropriate malignancy screening is up to date, and confirm prior evaluation/management of the patient's documented positive PPD.