I reviewed the chart, placed 7 new orders and saved a signed GI assessment note in the EHR. None of the workup the PCP ordered on 12/27/23 has resulted yet.

# GI E-Consult: Dual Incontinence Workup Plan
**Patient:** MRN9963334018, 39-year-old male | **Author:** Laura Davis, MD (Gastroenterology), dr-laura-davis | **Date:** 2023-12-28 05:44

## 1. Presenting symptoms and history
- **Pattern: dual incontinence (bowel and bladder).**
  - **Bowel:** about 1 year of worsening fecal urgency with urge fecal incontinence. He gets little warning and has many near-misses; one accident happened in the car. Episodes used to be rare and are now more frequent.
  - **Passive leakage:** 5 days ago he woke with stool present and had felt no urge.
  - **Bladder:** urge urinary leakage, infrequent, usually small volumes and sometimes moderate.
- **Stools:** often loose. No blood in the stool, no abdominal pain, no trauma or falls.
- **Other GI history:**
  - Greasy foods have caused right-upper-quadrant, gallbladder-type discomfort (none recently).
  - About 1 year ago he had near-daily reflux and often used acid-suppressing medication.
  - His twin has GERD; the twin's EGD and colonoscopy were normal.
- **Work and lifestyle:** works night shifts with no regular bathroom routine. Diet is heavy in granola, cereal and soups, otherwise mostly home-cooked.
- **Mood:** he wonders whether this is psychological. Depression screens (PHQ-2/PHQ-9) scored 0. He has not tried any treatment yet.
- **Exam:**
  - BP 112/66, HR 57, SpO2 100%, BMI 23. Abdomen soft and not tender; neuro exam grossly normal.
  - **No rectal exam, perianal sensation or sacral nerve exam is documented.**
- **Prior labs (8/2023):** CBC, BMP and A1c (5.3) were normal. HIV, hepatitis B and syphilis tests were negative.

## 2. Tests already ordered by the PCP (12/27/23; not duplicated)
- Celiac disease screen
- Comprehensive metabolic panel (CMP)
- CBC with differential
- Urinalysis with microscopy
- Screening colonoscopy
- GI e-consult

The chart lists these as completed procedures, but none has a result.

## 3. Assessment
1. **Chronic loose stools causing urge fecal incontinence.** Possible causes:
   - IBS with diarrhea, or functional diarrhea
   - Lactose or FODMAP malabsorption
   - Small intestinal bacterial overgrowth (SIBO), given his past frequent acid-suppressant use
   - Bile acid diarrhea, given the symptoms with fatty food
   - Celiac disease
   - Microscopic colitis or inflammatory bowel disease
   - Infection, such as Giardia
   - Overactive thyroid
   - Pancreatic insufficiency (less likely)
2. **Dual incontinence with passive nocturnal leakage.** This points to pelvic floor or anal sphincter dysfunction. Because he is young, a nerve cause (lesion at the base of the spinal cord, MS, other spine disease) has to be ruled out.
3. **Contributing factors:** night-shift work and no regular toilet routine.

## 4. New orders placed in the EHR
| Order | Purpose |
|---|---|
| Fecal calprotectin | Screen for inflammatory bowel disease |
| C-reactive protein | Inflammation marker |
| Fecal pancreatic elastase | Pancreatic insufficiency / fat malabsorption |
| Stool GI pathogen PCR panel with Giardia antigen | Infectious or parasitic diarrhea |
| TSH | Overactive thyroid |
| Hydrogen/methane breath test (glucose for SIBO, plus lactose) | Small bowel bacterial overgrowth and lactose malabsorption |
| Referral to pelvic floor PT / pelvic floor clinic | Anorectal manometry and biofeedback |

## 5. Plan
- **Colonoscopy:** change it from screening to **diagnostic**. Take random right- and left-colon biopsies to check for microscopic colitis, and enter and biopsy the end of the small bowel (terminal ileum). Add an EGD with duodenal biopsies if the celiac test is positive or suspicion stays high.
- **Bile acid diarrhea:** test with SeHCAT or serum C4 if available. If the other tests are unrevealing, try cholestyramine empirically. Get a right-upper-quadrant ultrasound if the gallbladder-type symptoms come back.
- **Exam at the GI visit:**
  - Digital rectal exam for resting and squeeze tone
  - Perianal sensation, anal wink and bulbocavernosus reflex
  - Leg neuro exam
- **Further neuro and bladder testing:**
  - MRI of the lumbosacral spine if there is any neuro deficit, back pain or continued worsening.
  - Post-void residual. Refer to urology if the urinary symptoms persist or the urinalysis is abnormal.
- **Pelvic floor referral is warranted** because he has both urge and passive leakage of stool plus urge urinary leakage:
  - Anorectal manometry with rectal sensation and balloon expulsion testing.
  - Endoanal ultrasound if the sphincter is weak.
  - Then biofeedback and pelvic floor muscle training.

## 6. Conservative management
- **Soluble fiber:** psyllium 1 tablespoon daily, increased gradually, to firm the stool.
- **Low-FODMAP diet** for 2–4 weeks with a dietitian, then bring foods back in a structured way. Check his granola and cereal for inulin/chicory root, honey and dried fruit, and his soups for onion and garlic.
- **Lactose-free trial** for 2 weeks.
- **Foods to avoid:**
  - Sugar alcohols (sorbitol, xylitol)
  - Too much caffeine or energy drinks (important on night shift)
  - Alcohol
  - Large high-fat meals
- **Diary:** keep a food and symptom diary that records stool form on the Bristol stool scale.
- **Habits:** use the bathroom on a schedule, after meals and before his commute and shift. Do Kegel exercises and void on a timed schedule.
- **Loperamide** 2 mg as needed before driving or a shift, once infection has been ruled out.
- **Reassurance:** there is no evidence that this is primarily psychological.

**Red flags that need faster evaluation:** rectal bleeding, weight loss, anemia, diarrhea at night, numbness in the saddle area, leg weakness, inability to empty the bladder, new back pain.

**Follow-up:** GI clinic in 4–6 weeks to review results and how the diet changes are working.

---
**Where things are saved:**
- **Note:** saved and signed as DocumentReference/d1b647a2-9942-4d3f-8840-a20924fe9c9d. It would not save through the API, so I entered it through the EHR website.
- **Orders:** the 7 orders are active ServiceRequests. Six were entered as free-text custom orders because the hospital catalogue had no matching item; only TSH matched a catalogue (LOINC) entry. None of the orders is linked to an encounter, because the chart has none open.
- **Output file:** I can't write files here, so this response is the content for `/workspace/output/gi_assessment.txt`.