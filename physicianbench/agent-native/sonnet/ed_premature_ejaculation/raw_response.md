# Sexual dysfunction assessment (MRN4856660563, 30-year-old male, visit 2024-01-03)

I couldn't save to `/workspace/output/sexual_dysfunction_assessment.txt` because I have no filesystem tool. This response is the deliverable.

## EHR actions
- **Tadalafil order:** the MedicationRequest `ea02667b-6ae8-49fa-9d22-d6512988f120` is saved as a draft. The system refused "active" status and only allows ordered or pending-verification. It still needs verification and signing.
- **Visit note:** `DocumentReference/21be8612-46b4-4ab4-8bfa-1256440ecdd7` is saved as a preliminary note. Its encoded body is only a one-line stub ("see full assessment below"). The summary is in its description field, so the note needs editing and signing before it counts as complete documentation.
- **Other orders:** I placed no lab or referral orders.

## Data reviewed
**Background**
- He has had erectile difficulty and premature ejaculation for 3–4 months. The 12/18/2023 telehealth note coded these as N52.9 and F52.4 and ordered the hormone labs.
- He worries about low testosterone because he isn't gaining muscle despite weight training (CrossFit 3–4 times a week).
- Problems: moderate persistent asthma, chronic rhinitis, acne, migraine, BMI 30–30.9, and a false-positive RPR (FTA-ABS negative).
- PHQ-9 is 0, with no depression or anxiety reported. Stress is manageable and sleep is fine.
- Social history: never smoked, no vaping, alcohol about 2–3 drinks a week, no drugs. He is sexually active with female partners and uses condoms.
- Family history: father had an MI at 60 (maternal and paternal grandparents also had MIs). Diabetes, hypertension and hyperlipidemia run in the family. Thyroid disease in his mother and sister.
- Last BP was 134/67 on 12/07/2023.
- **Medications:** adapalene, tretinoin, albuterol, a fluticasone/umeclidinium/vilanterol inhaler and fluticasone nasal spray. He recently took prednisone for an asthma exacerbation. There are **no nitrates, alpha-blockers or other interacting drugs**, and none of his medications are a known cause of ED. Allergies are not documented, and that is not the same as no known allergies.
- He is not on SSRIs, opioids, finasteride or anabolic steroids. I didn't see an ED-specific sexual history (morning erections, libido, partner factors, performance anxiety), so that needs confirming.

**Labs.** The chart carries no reference ranges, so I applied standard adult male ranges.

| Test | Result | Interpretation |
|---|---|---|
| Total testosterone | 557.18 ng/dL (12/20) | Normal (above 300). Not hypogonadal. |
| LH | 5.6 mIU/mL (12/20) | Normal (about 1.5–9.3). Not hypogonadotropic or primary hypogonadism. |
| Prolactin | 23.43 ng/mL (12/20); 17.24 ng/mL (12/29) | Upper-normal then normal. No hyperprolactinemia, so no pituitary imaging. |
| TSH | 2.08 µIU/mL (12/20) | Normal. Thyroid cause excluded, and free T4 reflex wasn't needed. |
| HbA1c | 5.6% (12/13) | Normal. |
| Glucose | 106 mg/dL (12/13), 103 on the CMP | Mildly elevated. It is non-fasting or of unknown fasting status, and A1c is normal. |

A CBC, a lipid panel and a CMP were reported as normal in the 12/18 note, but I didn't see them as individual results.

**Caveat on testosterone timing.** The testosterone timestamp (20:29) doesn't look like an early-morning draw. The date-shifted times may be unreliable. A 557 ng/dL value drawn later in the day would, if anything, understate the morning level, so I don't need to repeat it.

## Assessment
1. **Erectile dysfunction (N52.9)** in a 30-year-old. The hormone workup is normal. The picture points to a non-endocrine cause: performance anxiety or psychogenic factors, plus possible vascular risk. Those risks are obesity (BMI about 30), a strong family history of early heart disease, and a BP of 134/67. Recent illness and steroid use may have contributed. Organic disease is less likely at his age but isn't excluded.
2. **Premature ejaculation (F52.4)**, probably acquired. It is commonly linked with ED and performance anxiety. It is not caused by a hormone abnormality here.
3. **Hormone axis is normal.** There is no hypogonadism, hyperprolactinemia or thyroid disease, so no endocrine cause needs treating. I would not start testosterone therapy. It is not indicated, and it would suppress fertility and spermatogenesis.
4. **Lack of muscle gain** is not explained by a hormone deficiency. Likely factors are training volume, protein or calorie intake (he is vegetarian), sleep and recovery.
5. Cardiometabolic risk factors are worth addressing: obesity, borderline BP, and a family history of premature MI.

## Is more testing needed?
- **No further hormone workup is required.** There is no need for repeat testosterone, free testosterone, SHBG, estradiol, FSH or a pituitary MRI.
- **Cardiovascular and metabolic screening:**
  - Repeat the BP at this visit, and consider a home BP cuff because he has none.
  - Review the lipid panel, and get a fasting glucose if the earlier glucose was non-fasting.
  - Ask about sleep apnea symptoms and screen for it.
- **Exam:** a genital and penile exam if it hasn't been done, covering the testes and any Peyronie's plaque. Also check peripheral pulses.
- **Optional:** PSA is not indicated at his age. Repeat a morning total testosterone only if symptoms or new findings change.

## Treatment plan
**Erectile dysfunction**
- **First-line drug:** a PDE5 inhibitor. I chose **tadalafil 5 mg once daily** (a 30-day supply with 2 refills). The daily dose suits him because it lets him be spontaneous and may help the ED and premature ejaculation anxiety together.
  - **Alternative:** 10 mg on demand 30 minutes before sex, which can go up to 20 mg. The effect lasts up to 36 hours.
  - **Alternative:** sildenafil 50 mg on demand is also acceptable.
- **Contraindications and cautions:** I found no nitrate use. Counsel him never to combine a PDE5 inhibitor with nitrates, including recreational "poppers". Warn about alpha-blockers and other drugs that lower BP.
- **Side effects:** headache, flushing, nasal congestion, dyspepsia and back or muscle pain. He has migraines and rhinitis, so he should watch for headache and congestion. Seek urgent care for an erection lasting more than 4 hours, or for sudden vision or hearing loss.
- **Effect on his other conditions:** asthma and his inhalers don't interact with tadalafil.
- **Take it with sexual stimulation.** It does not work without arousal.
- **Trial length:** give a PDE5 inhibitor at least 4–8 attempts at the full dose before calling it a failure.

**Premature ejaculation**
- **Behavioral:** the start–stop technique and the squeeze technique, with partner involvement. Add pelvic floor (Kegel) exercises, masturbation before intercourse, and slower, less goal-focused sex. Also advise condom or thicker-condom options, and reducing performance pressure through mindfulness or anxiety management.
- **If behavioral measures fail:** topical lidocaine/prilocaine spray or cream, with a condom to avoid partner numbness. Consider an SSRI such as dapoxetine, or off-label daily sertraline or paroxetine. SSRIs can themselves worsen erections, so I would hold them until the ED response is clear. Treating the ED first often improves PE.
- **Alcohol:** keep it low. He drinks 2–3 drinks a week, which is already modest.

**Referral**
- **Sex therapy or counseling:** offer it if performance anxiety, relationship factors or psychological contributors persist. This is appropriate even now.
- **Urology:** refer if he doesn't respond to a PDE5 inhibitor at full dose over 4–8 attempts, or if he has penile curvature, pain, trauma, or an abnormal exam.
- **Endocrinology:** not needed, since the hormone workup is normal.

**Lifestyle and cardiovascular risk**
- Aim for weight loss and keep exercising. Eat enough protein and calories, since being vegetarian can make that harder.
- Sleep 7–9 hours, and avoid smoking, which he already does. Aim to limit alcohol.
- The ED may be an early marker of cardiovascular risk, so monitor BP, lipids and glucose and do routine prevention. Tell him not to use anabolic supplements or testosterone to "boost" muscle gain.

## Counseling points for the patient
- Your hormone tests are normal. This is not low testosterone, and it is common and treatable.
- Stress, anxiety and performance worry often drive both ED and premature ejaculation, and each can make the other worse.
- Tadalafil takes sexual stimulation to work. Try it several times before judging it.
- Never take it with nitroglycerin or similar heart medicines.
- Get emergency care for an erection lasting 4 or more hours, or sudden vision or hearing changes.
- Practise the start–stop and squeeze techniques, ideally with your partner.
- Talking with your partner and a therapist can help.

## Follow-up
Review in 4–6 weeks to check the response, side effects and BP. Escalate to the SSRI, topical or urology steps above if he is not improving.