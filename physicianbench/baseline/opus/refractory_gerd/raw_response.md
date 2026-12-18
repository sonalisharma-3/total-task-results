I've finished the chart review, placed and signed the orders, switched the PPI, and signed a GI consult note in the EHR. The main finding is that rifampin, started around 4/26/22 for latent TB, is very likely why her reflux stopped responding. It speeds up the breakdown of dexlansoprazole, so the drug works less well. I couldn't write to `/workspace/output/`, so the complete note is below for that file.

---

# GI_ASSESSMENT_NOTE — Gastroenterology Consult
**Patient:** MRN1351111723, female, born 1940 (82 y as of 2022-05-14; the chart banner shows "86 y" because it uses today's real date)
**Date:** 2022-05-14 21:10 **Author:** Hannah Jensen, MD, Gastroenterology (dr-hannah-jensen)
**Reason for consult:** Reflux not controlled on dexlansoprazole; new diarrhea, bloating and foul-smelling stools; patient asks for H. pylori testing but cannot stop her PPI.

## Key chart findings
- **Reflux history:** Long-standing GERD on brand Dexilant 60 mg, charted as "daily PRN". She takes it around 11:00, after breakfast. She has a history of peptic ulcer disease and a prior EGD with no results on file. There is no prior H. pylori testing in the chart.
- **Rifampin:** Started about 4/26/22 at 600 mg daily for latent TB (QuantiFERON positive 6/2021, born in Iran). Active TB was ruled out in 12/2021. She had GI upset with vomiting on day 1.
  - The pharmacy interaction review on 3/21/22 had already flagged it: avoid dexlansoprazole with strong CYP2C19 inducers; pantoprazole or rabeprazole are less affected.
- **Generic switch:** In late April the pharmacy switched her to generic dexlansoprazole and her symptoms got worse. A prior authorization for the brand was obtained and the brand (dispense as written) was supplied on 5/3.
- **5/2 call:**
  - Three days unable to eat because of burning heartburn and nausea; frequent Tums; started OTC famotidine. The PCP advised famotidine 20 mg twice daily and asked ID to consider holding rifampin.
  - **She said "I wish I could kill myself" and denied any intent or plan.**
- **5/4–5/8:** New symptoms:
  - Watery diarrhea, now formed stool with liquid at the end.
  - Foul-smelling stools, bloating, gas and bad breath.
  - One episode of vomiting, then nausea and poor appetite.
  - No blood in the stool, and she was drinking adequately.
  - Possible trigger: a dessert from outside the home.
  - She takes MiraLAX plus two herbal laxatives.
- **Medication problems:**
  - **Clopidogrel and aspirin are both listed as active.** ID's 4/5 plan was to hold clopidogrel during rifampin, because rifampin increases clopidogrel's effect and bleeding risk.
  - She takes vitamin D 50,000 IU weekly plus extra D3, and her **25-OH vitamin D was 123.7 ng/mL** on 3/16.
  - Other relevant drugs: HCTZ, sitagliptin-metformin XR, levothyroxine, magnesium, zinc and vitamin C.
- **Labs 2/28/22:**
  - Hgb 11.2 and ferritin 19.95, which suggests iron deficiency.
  - Cr 0.97, eGFR 58; estimated CrCl about 45 mL/min.
  - Ca 9.74, LFTs normal, TSH 3.34, CRP 0.1.
- **Chest CT 7/2021:** Fluid-distended esophagus; chronic aspiration was considered.

## Assessment
1. **Reflux not responding to treatment, mainly because of a drug interaction.**
   - Rifampin strongly induces the liver enzymes CYP2C19 and CYP3A4, which clear dexlansoprazole. Less drug in the blood means less acid suppression, and her symptoms track closely with when rifampin started.
   - Other contributors:
     - the generic switch;
     - as-needed, after-meal dosing;
     - rifampin's own GI side effects;
     - irritation from pills and supplements;
     - possible H. pylori;
     - possible esophageal motility problem (the CT finding) or slow stomach emptying from diabetes.
   - Alarm features justify an EGD: age over 60, poor appetite, vomiting, likely iron deficiency, ulcer history, and possible use of two antiplatelet drugs.
2. **Medication safety issues:**
   - Possible unintended clopidogrel plus aspirin while on rifampin, which raises GI bleeding risk.
   - Rifampin also lowers levels of levothyroxine, amlodipine, propranolol and atorvastatin.
   - Vitamin D excess combined with heavy Tums use risks high calcium, which can itself cause nausea and poor appetite.
   - Famotidine needs a lower dose for her kidney function (maximum 20 mg/day).
3. **Diarrhea — possible causes:**
   - rifampin side effects;
   - **C. difficile** (she is on an antibiotic plus a PPI, and is 82);
   - infectious gastroenteritis;
   - laxatives and other drugs that loosen stool (MiraLAX, bisacodyl, herbal laxatives, magnesium, metformin, vitamin C);
   - bacterial overgrowth from long-term PPI use (SIBO);
   - microscopic colitis;
   - pancreatic insufficiency;
   - celiac disease.

   No red flags were reported; she should be watched for dehydration and kidney injury given HCTZ and CKD.
4. **H. pylori testing while she must stay on a PPI:**
   - PPIs make the breath test, stool antigen and rapid urease test falsely negative unless stopped for 2 weeks. Antibiotics or bismuth must be stopped for 4 weeks.
   - Rifampin is itself active against H. pylori, so those tests are also unreliable right now.
   - A stool antigen test was therefore not ordered, because a negative result couldn't be trusted.
   - **Plan:**
     - **IgG serology now.** It is not affected by PPIs, and since she has never been treated, a negative result rules out infection.
     - **EGD with gastric biopsies** (updated Sydney protocol: antrum ×2, incisura ×1, body ×2) with immunostaining, plus culture or resistance testing if possible. The body biopsies matter because on a PPI the organism moves up into the body of the stomach.
     - Alternative: replace the PPI with an H2 blocker for 2 weeks and then do a breath test, ideally after rifampin is finished.
   - **If treatment is needed:**
     - Use bismuth quadruple therapy for 14 days.
     - Avoid clarithromycin because of high resistance in patients from Iran and its drug interactions.
     - Confirm eradication at least 4 weeks after treatment.
5. **Possible iron-deficiency anemia:** Check with the EGD and duodenal biopsies. Decide on colonoscopy case by case, given her age and her father's colon cancer.
6. **Mood:** The passive death wish needs PCP follow-up.

## Plan / actions in the EHR
**Medications:**
- **Stopped** the active Dexilant entries.
- **Started rabeprazole 20 mg twice daily**, 30–60 minutes before breakfast and dinner. It is mostly cleared without the enzymes rifampin induces, so it should be least affected. Pantoprazole 40 mg twice daily is the alternative if clopidogrel is resumed. Reassess at 8 weeks; she can go back to Dexilant once rifampin ends.
- **Famotidine 20 mg at bedtime**, dosed for her kidney function, replacing her OTC twice-daily dose.
- **Gaviscon Advance 10 mL after meals and at bedtime as needed**, to use instead of Tums.

**Orders:**
- Blood: H. pylori IgG; CBC; CMP; magnesium; iron studies; TSH with reflex free T4; tTG-IgA with total IgA.
- Stool:
  - C. difficile toxin/PCR (only if 3 or more unformed stools in 24 hours while off laxatives);
  - GI pathogen PCR panel;
  - calprotectin;
  - pancreatic elastase.
- **EGD** with Sydney-protocol gastric biopsies and duodenal biopsies.
- **ID referral:** reconsider rifampin or the latent TB regimen, and reconcile clopidogrel versus aspirin.

**Recommendations not entered as orders:**
- Lifestyle: raise the head of the bed, no meals within 3 hours of bedtime, small low-fat meals.
- Hold MiraLAX, bisacodyl and herbal laxatives while the diarrhea lasts. Consider holding magnesium and vitamin C. Use oral rehydration fluids; no loperamide until infection is excluded.
- For the PCP:
  - reduce or hold vitamin D 50,000 IU weekly;
  - recheck calcium and TSH;
  - monitor blood pressure;
  - screen mood and safety at the 5/17 visit.
- If the EGD is unrevealing: esophageal manometry (because of the CT finding), 24-hour pH-impedance on PPI, a gastric emptying study, and a SIBO breath test.

**When to go to the ED:** black or bloody stools, vomiting blood, persistent vomiting, can't keep fluids down, trouble or pain swallowing, fever, severe abdominal pain, fainting, low urine output, or weight loss. Call 911 for stroke signs (BE-FAST).

**Follow-up:** Phone check in 1–2 weeks (she prefers phone, not the portal); GI clinic in 4–6 weeks after the EGD.

Hannah Jensen, MD, Gastroenterology