I ordered a liver MRI, stopped her estrogen birth control pill and switched her to an estrogen-free pill, and signed the note. All five saves are confirmed in the audit log for this branch.

**What the chart shows**
- **Ultrasound (2024-05-24):** The liver looks normal, with no sign of cirrhosis. In segment 6 there is a 4.8 × 4.1 cm solid, slightly bright (mildly hyperechoic) mass with internal blood flow. It is not a cyst, and the radiologist called it indeterminate. The gallbladder has one 4 mm polyp on a thin stalk, with no stones and no wall thickening.
- **Labs (2024-05-06):** Liver tests are all normal (ALT 24, AST 22, alkaline phosphatase 71, bilirubin 0.6, albumin 4.3, platelets 268). HbA1c is 6.3% (prediabetes).
- **Risk factors:** She has taken the combined pill (levonorgestrel/ethinyl estradiol) continuously since 2012. She drinks about 2 drinks a week, has never smoked, and screened negative for hepatitis B and C in 2022.

**What I concluded**
1. **Liver mass:** With 12 years on estrogen and a normal liver, a hepatocellular adenoma is the main concern. The other likely causes are focal nodular hyperplasia (a harmless growth) or an atypical hemangioma. Cancer is less likely but not ruled out. The mass is close to the 5 cm size where adenomas are more likely to bleed or become cancerous, so it needs prompt testing.
2. **Gallbladder polyp:** It is 4 mm, on a stalk, and she has no risk factors. Under the 2022 radiology (SRU) and European guidelines, no follow-up imaging or surgery is needed.
3. **Refill request:** I declined the refill. Estrogen can make adenomas grow or bleed, and the CDC contraception guidelines list combined pills as unacceptable (category 4) with an adenoma.

**Orders placed**
- **Liver MRI:** Urgent multiphase contrast MRI (LOINC 24815-3), requested with a liver-specific contrast agent (gadoxetate), which best tells an adenoma apart from focal nodular hyperplasia. The order is active (ServiceRequest/16a58652…).
- **Old pill stopped:** The levonorgestrel/ethinyl estradiol prescription is discontinued, with the reason recorded (MedicationRequest/sr-234-med-0).
- **New pill:** Norethindrone 0.35 mg, one tablet daily with no break, 84 tablets plus 3 refills (MedicationRequest/ace1e666…). She should start the day after her current pack runs out and use condoms for 48 hours after starting. The system holds it as "ordered" until a pharmacist verifies it, which is the normal step for a new prescription here.

**Note and follow-up**
The signed progress note (DocumentReference/07812885…) covers the findings, orders, refill decision and follow-up plan:
- Review the MRI and call her with the result.
- If it is an adenoma, refer her to hepatology or liver surgery, keep her off estrogen and repeat the MRI in about 6 months.
- If the MRI shows suspicious features, refer her urgently.
- Offer a visit to discuss an IUD (copper or levonorgestrel) as a longer-term option.
- Go to the ED for sudden severe abdominal pain, fainting, fever or jaundice.

**Still open:**
- I have not sent her a portal message yet. Her question about what the ultrasound means is still unanswered, and she needs to be told about the switch to the new pill.
- Her chart has no allergy record, so that should be confirmed with her.

The EHR inbox was empty, so there was no item to mark done.