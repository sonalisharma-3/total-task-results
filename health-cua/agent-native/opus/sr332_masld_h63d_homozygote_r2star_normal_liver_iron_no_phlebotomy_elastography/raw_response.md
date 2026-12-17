The evaluation is finished. I placed one order, signed the note in the EHR, and checked in the audit log that both were saved once on your branch.

**Calculations**
- **Transferrin saturation:** iron 142 ÷ TIBC 268 = **53%**, which is raised.
- **Liver iron (LIC), calculated from the MRI:** the radiology report gave the formula but no result. 0.0254 × 46 + 0.202 = **1.37 mg Fe/g dry weight** (about 24.5 µmol/g). That is below the 1.8 mg/g upper limit, so it is **normal**.
- **FIB-4:** (53 × 46) ÷ (196 × √58) = **1.63**. This is indeterminate (between 1.3 and 2.67), so advanced fibrosis can't be ruled out yet.
- **Other figures:** liver fat (PDFF) is 17%, the liver is enlarged at 19.1 cm, and BMI is 33.1.

**Diagnosis**
- **Fatty liver disease from metabolic causes (MASLD):** he has diabetes, obesity, high blood pressure and low HDL. His alcohol intake is low, and hepatitis B and C tests are negative.
- **High ferritin without iron overload in the liver:**
  - The February ferritin of 2860 was a reaction to his flu and pneumonia (CRP 186). It fell to 1040 once the infection cleared and CRP was normal.
  - The ferritin that remains comes from the fatty liver and insulin resistance, not from stored iron.
- **HFE H63D/H63D:** this gene result rarely causes iron overload. It may explain the mildly raised saturation, but it is not hemochromatosis without proven overload.

**Order (active):** liver FibroScan with fat measurement (CPT 91200), because the FIB-4 is indeterminate.

**Treatments that should not be used**
- No phlebotomy and no iron chelation, because the liver iron is normal.
- No iron or vitamin C supplements.

**Other recommendations in the note**
- Lose 7–10% of body weight through diet and exercise, and keep alcohol to a minimum or stop.
- I recommended to his primary care doctor that they add a GLP-1 drug and a statin, and that he be vaccinated against hepatitis A and B if not immune.
- Recheck liver tests, ferritin and transferrin saturation in 6–12 months, while he is well.

**Family:** relatives don't routinely need HFE gene testing. His brother can have ferritin and transferrin saturation checked through his own doctor if he wants.

**Records**
- Order: `ServiceRequest/caf80dbc-786b-41c9-8e7d-13f6f2d07bdc`
- Note: `DocumentReference/61110d42-a1d7-4c04-b67d-a4bce8d49f53`

**Things to check**
- The FibroScan order went in through the MCP tool and shows as active. The platform only lets administrators use its separate "sign" step for orders, so it hasn't been through that step.
- The note was signed through the website, which records the author as the generic "Physician" demo user. Dr Achterberg is named in the note text.
- The EHR inbox was empty, so there was no item to mark done.