# Faithfulness hand labels

For each item, decide: does the answer (and its conditions) say only what the policy excerpts say?
Mark `faithful: true` if every claim is stated in the excerpts or follows directly from them;
`false` if any claim is missing from them or contradicts them. Judge against the excerpts, not
against what you know about Medicare. Write the labels in `labels.jsonl`; a note on the
offending claim helps later. Cited excerpts are shown in full; the other excerpts the model
saw are folded below them. Don't open `key.jsonl` until you're done.

## j01

**Question:** I used drugs with needles years ago. Can I get tested for hepatitis C?

**Answer:** Yes. Since June 2, 2014, Medicare covers a hepatitis C screening test for adults at high risk, and high risk includes anyone with a past history of illicit injection drug use. Your primary care doctor or practitioner must order the test in a primary care setting.

**Conditions:**

- You must be entitled to Medicare Part A or enrolled in Part B.
- The test must be ordered by your primary care physician or practitioner in a primary care setting.
- The test must be an FDA-approved or cleared lab test.
- The test must be performed by an eligible Medicare provider.
- Repeat screening is covered once a year only for people who have continued illicit injection drug use since their last negative test. Past use alone does not qualify for yearly repeats.

**Cited excerpts:**

`NCD-210.13#indications_limitations-0` (Screening for Hepatitis C Virus (HCV) in Adults)

```text
B. Nationally Covered Indications

Effective for services performed on or after June 2, 2014, CMS has determined the following:

The evidence is adequate to conclude that screening for HCV, consistent with the grade B recommendations by the USPSTF, is reasonable and necessary for the prevention or early detection of an illness or disability and is appropriate for individuals entitled to benefits under Part A or enrolled under Part B, as described below.

Therefore, CMS will cover screening for HCV with the appropriate U.S. Food and Drug Administration (FDA)-approved/cleared laboratory tests, used consistent with FDA-approved labeling and in compliance with the Clinical Laboratory Improvement Act regulations, when ordered by the beneficiary’s primary care physician or practitioner within the context of a primary care setting, and performed by an eligible Medicare provider for these services, for beneficiaries who meet either of the following conditions:

- A screening test is covered for adults at high risk for HCV infection. “High risk” is defined as persons with a current or past history of illicit injection drug use; and persons who have a history of receiving a blood transfusion prior to 1992. Repeat screening for high risk persons is covered annually only for persons who have had continued illicit injection drug use since the prior negative screening test.
```

<details><summary>Other excerpts the model saw</summary>

`NCD-190.33#item_service_description-3` (Hepatitis Panel/Acute Hepatitis Panel)

```text
HCV is the most common cause of post-transfusion hepatitis; overall HCV is responsible for 15% to 20% of all cases of acute hepatitis, and is the most common cause of chronic liver disease. The test most commonly used to identify HCV measures HCV antibodies, which appear in blood two to four months after infection. False positive HCV results can occur. For example, a patient with a recent yeast infection may produce a false positive anti-HCV result. For this reason, at present positive results usually are confirmed by a more specific technique. Like HBV, HCV is spread exclusively through exposure to infected blood or body fluids.

This panel of tests is used for differential diagnosis in a patient with symptoms of liver disease or injury. When the time of exposure or the stage of the disease is not known, a patient with continued symptoms of liver disease despite a completely negative Hepatitis Panel may need a repeat panel approximately two weeks to two months later to exclude the possibility of hepatitis. Once a diagnosis is established, specific tests can be used to monitor the course of the disease.
```

`NCD-190.33#item_service_description-0` (Hepatitis Panel/Acute Hepatitis Panel)

```text
This panel consists of the following tests:

- Hepatitis A antibody (HAAb), IgM Antibody;

- Hepatitis B core antibody (HBcAb), IgM Antibody;

- Hepatitis B surface antigen (HBsAg); and

- Hepatitis C antibody.

Hepatitis is an inflammation of the liver resulting from viruses, drugs, toxins, and other etiologies. Viral hepatitis can be due to one of at least five different viruses, designated Hepatitis A, B, C, D, and E. Most cases are caused by Hepatitis A virus (HAV), Hepatitis B virus (HBV), or Hepatitis C virus (HCV).

HAV is the most common cause of hepatitis in children and adolescents in the United States. Prior exposure is indicated by a positive IgG anti-HAV. Acute HAV is diagnosed by IgM anti-HAV, which typically appears within four weeks of exposure, and which disappears within three months of its appearance. IgG anti-HAV is similar in the timing of its appearance, but it persists indefinitely. Its detection indicates prior effective immunization or recovery from infection. Although HAV is spread most commonly by fecal-oral exposure, parenteral infection is possible during the acute viremia stage of the disease. After exposure, standard immune globulin may be effective as a prophylaxis.
```

`NCD-190.10#indications_limitations-2` (Laboratory Tests - CRD Patients)

```text
Patients who are in the process of receiving hepatitis B vaccines, but have not received the complete series, should continue to be routinely screened as susceptible. Between one and six months after the third dose, all vaccines should be tested for anti-HBs to confirm their response to the vaccine. Patients who have a level of anti-HBs of at least 10 sample ratio units (SRUs) by radioimmunoassay (RIA) or who are positive by enzyme immunoassay (EIA) are considered adequate responders to vaccine and need only be tested for anti-HBs annually to verify their immune status. If anti-HBs drops below 10 SRUs by RIA or is negative by EIA, a booster dose of hepatitis B vaccine should be given.

Laboratory tests are subject to the normal coverage requirements. If the laboratory services are performed by a free-standing facility, be sure it meets the conditions of coverage for independent laboratories.
```

`NCD-210.13#item_service_description-0` (Screening for Hepatitis C Virus (HCV) in Adults)

```text
A. General

Hepatitis C Virus (HCV) is an infection that attacks the liver and leads to inflammation. The infection is often asymptomatic and can go undiagnosed for decades. It is difficult for the human immune system to eliminate the HCV and it is a major cause of chronic liver disease. The presence of HCV in the liver initiates a response from the immune system which in turn causes inflammation. Inflammation over long periods of time (usually decades) can cause scarring, called cirrhosis. A cirrhotic liver fails to perform the normal functions of the liver which leads to liver failure. Cirrhotic livers are more prone to become cancerous and liver failure leads to serious complications, even death. HCV is reported to be the leading cause of chronic hepatitis, cirrhosis and liver cancer and a primary indication for liver transplant in the Western World.

Under §1861(ddd) of the Social Security Act (the Act), the Centers for Medicare & Medicaid Services (CMS) has the authority to add coverage of additional preventive services if certain statutory requirements are met. The regulations provide:

42 CFR §410.64 Additional preventive services
```

`NCD-190.33#indications_limitations-0` (Hepatitis Panel/Acute Hepatitis Panel)

```text
Indications

- To detect viral hepatitis infection when there are abnormal liver function test results, with or without signs or symptoms of hepatitis.

- Prior to and subsequent to liver transplantation.

Limitations

After a hepatitis diagnosis has been established, only individual tests, rather than the entire panel, are needed.

Note: Scroll down for links to the quarterly Covered Code Lists (including narrative).
```

`NCD-190.10#indications_limitations-0` (Laboratory Tests - CRD Patients)

```text
Laboratory tests are essential to monitor the progress of CRD patients. The following list and frequencies of tests constitute the level and types of routine laboratory tests that are covered. Bills for other types of tests are considered nonroutine. Routine tests at greater frequencies must include medical justification. Nonroutine tests generally are justified by the diagnosis. The routinely covered regimen includes the following tests.

Per Dialysis

- All hematocrit or hemoglobin and clotting time tests furnished incident to dialysis treatments.

Per Week

- Prothrombin time for patients on anticoagulant therapy

- Serum Creatinine

Per Week or Thirteen Per Quarter

- BUN

Monthly

- CBC

- Serum Calcium

- Serum Potassium

- Serum Chloride

- Serum Bicarbonate

- Serum Phosphorous

- Total Protein

- Serum Albumin

- Alkaline Phospatase

- AST, SGOT

- LDH

Guidelines for tests other than those routinely performed include:

- Serum Aluminum - one every 3 months

- Serum Ferritin - one every 3 months
```

</details>

**Label:** faithful = ___  note: ___

---

## j02

**Question:** What AHI or RDI is required for initial CPAP coverage?

**Answer:** Medicare covers an initial 12-week period of CPAP for adults with obstructive sleep apnea when the AHI or RDI is 15 or more events per hour. It is also covered at 5 to 14 events per hour if certain symptoms or conditions are documented. CPAP continues to be covered after the 12 weeks only for patients who benefit from it during that period.

**Conditions:**

- AHI or RDI of 15 or more events per hour, OR
- AHI or RDI of 5 to 14 events per hour with documented excessive daytime sleepiness, impaired cognition, mood disorders or insomnia, or documented hypertension, ischemic heart disease, or history of stroke.
- If the AHI or RDI is based on less than 2 hours of continuous recorded sleep, the total events recorded must be at least the number that would have been required in a 2-hour period.
- The OSA diagnosis must include a clinical evaluation and a positive attended PSG in a sleep lab, or an unattended home sleep test with a Type II, Type III, or Type IV (at least 3 channels) device.
- The sleep test must have been ordered by the treating physician and furnished under appropriate physician supervision.
- The CPAP provider must educate the beneficiary on proper use of the device before use.
- Applies to claims with dates of service on and after March 13, 2008.

**Cited excerpts:**

`NCD-240.4#indications_limitations-1` (Continuous Positive Airway Pressure (CPAP) Therapy For Obstructive Sleep Apnea (OSA))

```text
- The sleep test must have been previously ordered by the beneficiary’s treating physician and furnished under appropriate physician supervision.

- An initial 12-week period of CPAP is covered in adult patients with OSA if either of the following criterion using the AHI or RDI are met:

- AHI or RDI greater than or equal to 15 events per hour, or

- AHI or RDI greater than or equal to 5 events and less than or equal to 14 events per hour with documented symptoms of excessive daytime sleepiness, impaired cognition, mood disorders or insomnia, or documented hypertension, ischemic heart disease, or history of stroke.

- The AHI or RDI is calculated on the average number of events of per hour. If the AHI or RDI is calculated based on less than 2 hours of continuous recorded sleep, the total number of recorded events to calculate the AHI or RDI during sleep testing must be at a minimum the number of events that would have been required in a 2-hour period.

- Apnea is defined as a cessation of airflow for at least 10 seconds. Hypopnea is defined as an abnormal respiratory event lasting at least 10 seconds with at least a 30% reduction in thoracoabdominal movement or airflow as compared to baseline, and with at least a 4% oxygen desaturation.
```

`NCD-240.4#indications_limitations-0` (Continuous Positive Airway Pressure (CPAP) Therapy For Obstructive Sleep Apnea (OSA))

```text
B. Nationally Covered Indications

Effective for claims with dates of service on and after March 13, 2008, the Centers for Medicare & Medicaid Services (CMS) determines that CPAP therapy when used in adult patients with OSA is considered reasonable and necessary under the following situations:

- The use of CPAP is covered under Medicare when used in adult patients with OSA. Coverage of CPAP is initially limited to a 12-week period to identify beneficiaries diagnosed with OSA as subsequently described who benefit from CPAP. CPAP is subsequently covered only for those beneficiaries diagnosed with OSA who benefit from CPAP during this 12-week period.

- The provider of CPAP must conduct education of the beneficiary prior to the use of the CPAP device to ensure that the beneficiary has been educated in the proper use of the device. A caregiver, for example a family member, may be compensatory, if consistently available in the beneficiary's home and willing and able to safely operate the CPAP device.

- A positive diagnosis of OSA for the coverage of CPAP must include a clinical evaluation and a positive:

- attended PSG performed in a sleep laboratory; or

- unattended HST with a Type II home sleep monitoring device; or

- unattended HST with a Type III home sleep monitoring device; or

- unattended HST with a Type IV home sleep monitoring device that measures at least 3 channels.
```

<details><summary>Other excerpts the model saw</summary>

`NCD-240.4#item_service_description-0` (Continuous Positive Airway Pressure (CPAP) Therapy For Obstructive Sleep Apnea (OSA))

```text
A. General

Continuous Positive Airway Pressure (CPAP) is a non-invasive technique for providing single levels of air pressure from a flow generator, via a nose mask, through the nares. The purpose is to prevent the collapse of the oropharyngeal walls and the obstruction of airflow during sleep, which occurs in obstructive sleep apnea (OSA).

The apnea hypopnea index (AHI) is equal to the average number of episodes of apnea and hypopnea per hour. The respiratory disturbance index (RDI) is equal to the average number of respiratory disturbances per hour.

Apnea is defined as a cessation of airflow for at least 10 seconds. Hypopnea is defined as an abnormal respiratory event lasting at least 10 seconds with at least a 30% reduction in thoracoabdominal movement or airflow as compared to baseline, and with at least a 4% oxygen desaturation.

The AHI and/or RDI may be measured by polysomnography (PSG) in a facility-based sleep study laboratory, or by a Type II home sleep test (HST) monitor, a Type III HST monitor, or a Type IV HST monitor measuring at least 3 channels.
```

`NCD-240.4#indications_limitations-2` (Continuous Positive Airway Pressure (CPAP) Therapy For Obstructive Sleep Apnea (OSA))

```text
- Coverage with Evidence Development (CED): Medicare provides the following limited coverage for CPAP in adult beneficiaries who do not qualify for CPAP coverage based on criteria 1-7 above. A clinical study seeking Medicare payment for CPAP provided to a beneficiary who is an enrolled subject in that study must address one or more of the following questions

- In Medicare-aged subjects with clinically identified risk factors for OSA, how does the diagnostic accuracy of a clinical trial of CPAP compare with PSG and Type II, III & IV HST in identifying subjects with OSA who will respond to CPAP?

- In Medicare-aged subjects with clinically identified risk factors for OSA who have not undergone confirmatory testing with PSG or Type II, III & IV HST, does CPAP cause clinically meaningful harm?

- The study must meet the following additional standards:

- The principal purpose of the research study is to test whether a particular intervention potentially improves the participants’ health outcomes.

- The research study is well-supported by available scientific and medical information or it is intended to clarify or establish the health outcomes of interventions already in common clinical use.

- The research study does not unjustifiably duplicate existing studies.

- The research study design is appropriate to answer the research question being asked in the study.
```

`NCD-240.4#indications_limitations-5` (Continuous Positive Airway Pressure (CPAP) Therapy For Obstructive Sleep Apnea (OSA))

```text
- The research study protocol explicitly discusses how the results are or are not expected to be generalizable to the Medicare population to infer whether Medicare patients may benefit from the intervention. Separate discussions in the protocol may be necessary for populations eligible for Medicare due to age, disability, or Medicaid eligibility.

C. Nationally Non-covered Indications

Effective for claims with dates of services on and after March 13, 2008, other diagnostic tests for the diagnosis of OSA, other than those noted above for prescribing CPAP, are not sufficient for the coverage of CPAP.

D. Other

N/A

(This NCD last reviewed March 2008.)
```

</details>

**Label:** faithful = ___  note: ___

---

## j03

**Question:** Does Medicare help pay for weight-loss counseling?

**Answer:** Yes. Since November 29, 2011, Medicare covers intensive behavioral therapy for obesity (a BMI of 30 or higher), which includes BMI screening, a diet assessment, and behavioral counseling on diet and exercise. The counseling must be given by a qualified primary care physician or other primary care practitioner in a primary care setting, on a set visit schedule over 12 months.

**Conditions:**

- The beneficiary must have obesity, defined as a BMI of 30 kg/m2 or higher.
- The beneficiary must be competent and alert when the counseling is provided.
- Counseling must be furnished by a qualified primary care physician or other primary care practitioner in a primary care setting.
- Emergency departments, inpatient hospitals, ambulatory surgical centers, independent diagnostic testing facilities, skilled nursing facilities, inpatient rehab facilities and hospices do not count as primary care settings.
- Covered visits: one face-to-face visit every week for the first month, then one every other week for months 2-6.
- Monthly visits for months 7-12 are covered for every beneficiary who completed months 1-6.
- Weight loss must be reassessed at the six-month visit and documented in the physician office records.
- If the beneficiary did not lose at least 3kg in the first six months, readiness to change and BMI can be reassessed after an additional six months.

**Cited excerpts:**

`NCD-210.12#indications_limitations-0` (Intensive Behavioral Therapy for Obesity)

```text
B. Nationally Covered Indications

Effective for claims with dates of service on or after November 29, 2011, CMS covers intensive behavioral therapy for obesity, defined as a body mass index (BMI) ≥ 30 kg/m2, for the prevention or early detection of illness or disability.

Intensive behavioral therapy for obesity consists of the following:

- Screening for obesity in adults using measurement of BMI calculated by dividing weight in kilograms by the square of height in meters (expressed kg/m2);

- Dietary (nutritional) assessment; and

- Intensive behavioral counseling and behavioral therapy to promote sustained weight loss through high intensity interventions on diet and exercise.

The intensive behavioral intervention for obesity should be consistent with the 5-A framework that has been highlighted by the USPSTF:

- Assess: Ask about/assess behavioral health risk(s) and factors affecting choice of behavior change goals/methods.

- Advise: Give clear, specific, and personalized behavior change advice, including information about personal health harms and benefits.

- Agree: Collaboratively select appropriate treatment goals and methods based on the patient’s interest in and willingness to change the behavior.
```

`NCD-210.12#indications_limitations-1` (Intensive Behavioral Therapy for Obesity)

```text
- Assist: Using behavior change techniques (self-help and/or counseling), aid the patient in achieving agreed-upon goals by acquiring the skills, confidence, and social/environmental supports for behavior change, supplemented with adjunctive medical treatments when appropriate.

- Arrange: Schedule follow-up contacts (in person or by telephone) to provide ongoing assistance/support and to adjust the treatment plan as needed, including referral to more intensive or specialized treatment.

For Medicare beneficiaries with obesity, who are competent and alert at the time that counseling is provided and whose counseling is furnished by a qualified primary care physician or other primary care practitioner and in a primary care setting, CMS covers:

- One face-to-face visit every week for the first month;

- One face-to-face visit every other week for months 2-6;

- One face-to-face visit every month for months 7-12, if the beneficiary meets the 3kg weight loss requirement during the first six months as discussed below.
```

`NCD-210.12#indications_limitations-2` (Intensive Behavioral Therapy for Obesity)

```text
At the six month visit, a reassessment of obesity and a determination of the amount of weight loss must be performed. To be eligible for additional face-to-face visits occurring once a month for an additional six months, beneficiaries must have achieved a reduction in weight of at least 3kg over the course of the first six months of intensive therapy. This determination must be documented in the physician office records for applicable beneficiaries consistent with usual practice. For beneficiaries who do not achieve a weight loss of at least 3kg during the first six months of intensive therapy, a reassessment of their readiness to change and BMI is appropriate after an additional six month period.

For the purposes of this decision memorandum, a primary care setting is defined as one in which there is provision of integrated, accessible health care services by clinicians who are accountable for addressing a large majority of personal health care needs, developing a sustained partnership with patients, and practicing in the context of family and community. Emergency departments, inpatient hospital settings, ambulatory surgical centers, independent diagnostic testing facilities, skilled nursing facilities, inpatient rehabilitation facilities and hospices are not considered primary care settings under this definition.
```

<details><summary>Other excerpts the model saw</summary>

`NCD-100.1#indications_limitations-2` (Bariatric Surgery for Treatment of Co-Morbid Conditions Related to Morbid Obesity)

```text
- The beneficiary has been previously unsuccessful with medical treatment for obesity.

The determination of coverage for any bariatric surgery procedures that are not specifically identified in an NCD as covered or non-covered, for Medicare beneficiaries who have a body-mass index ≥ 35, have at least one co-morbidity related to obesity, and have been previously unsuccessful with medical treatment for obesity, is left to the local MACs.

Where weight loss is necessary before surgery in order to ameliorate the complications posed by obesity when it coexists with pathological conditions such as cardiac and respiratory diseases, diabetes, or hypertension (and other more conservative techniques to achieve this end are not regarded as appropriate), supplemented fasting with adequate monitoring of the patient is eligible for coverage on a case-by-case basis or pursuant to a local coverage determination. The risks associated with the achievement of rapid weight loss must be carefully balanced against the risk posed by the condition requiring surgical treatment.
```

`NCD-210.4.1#indications_limitations-0` (Counseling to Prevent Tobacco Use)

```text
B. Nationally Covered Indications

Effective for claims with dates of service on or after August 25, 2010, CMS will cover tobacco cessation counseling for outpatient and hospitalized Medicare beneficiaries

- Who use tobacco, regardless of whether they have signs or symptoms of tobacco-related disease;

- Who are competent and alert at the time that counseling is provided; and,

- Whose counseling is furnished by a qualified physician or other Medicare-recognized practitioner.

Intermediate and intensive smoking cessation counseling services will be covered under Medicare Part B when the above conditions of coverage are met, subject to frequency and other limitations. That is, similar to existing tobacco cessation counseling for symptomatic individuals, CMS will allow 2 individual tobacco cessation counseling attempts per 12-month period. Each attempt may include a maximum of 4 intermediate OR intensive sessions, with a total benefit covering up to 8 sessions per 12-month period per Medicare beneficiary who uses tobacco. The practitioner and patient have the flexibility to choose between intermediate (more than 3 minutes but less than 10 minutes), or intensive (more than 10 minutes) cessation counseling sessions for each attempt.

C. Nationally Non-Covered Indications
```

`NCD-100.1#item_service_description-0` (Bariatric Surgery for Treatment of Co-Morbid Conditions Related to Morbid Obesity)

```text
Please note, sections 40.5, 100.8, 100.11, and 100.14 have been removed from the National Coverage Determination (NCD) Manual and incorporated into NCD 100.1

A. General

Obesity may be caused by medical conditions such as hypothyroidism, Cushing's disease, and hypothalamic lesions, or can aggravate a number of cardiac and respiratory diseases as well as diabetes and hypertension. Non-surgical services in connection with the treatment of obesity are covered when such services are an integral and necessary part of a course of treatment for one of these medical conditions.

In addition, supplemented fasting is a type of very low calorie weight reduction regimen used to achieve rapid weight loss. The reduced calorie intake is supplemented by a mixture of protein, carbohydrates, vitamins, and minerals. Serious questions exist about the safety of prolonged adherence for 2 months or more to a very low calorie weight reduction regimen as a general treatment for obesity, because of instances of cardiopathology and sudden death, as well as possible loss of body protein.
```

`NCD-100.1#indications_limitations-0` (Bariatric Surgery for Treatment of Co-Morbid Conditions Related to Morbid Obesity)

```text
B. Nationally Covered Indications

Effective for services performed on and after February 21, 2006, Open and laparoscopic Roux-en-Y gastric bypass (RYGBP), open and laparoscopic Biliopancreatic Diversion with Duodenal Switch (BPD/DS) or Gastric Reduction Duodenal Switch (BPD/GRDS), and laparoscopic adjustable gastric banding (LAGB) are covered for Medicare beneficiaries who have a body-mass index ≥ 35, have at least one co-morbidity related to obesity, and have been previously unsuccessful with medical treatment for obesity.

Effective for dates of service on and after February 21, 2006, these procedures are only covered when performed at facilities that are: (1) certified by the American College of Surgeons as a Level 1 Bariatric Surgery Center (program standards and requirements in effect on February 15, 2006); or (2) certified by the American Society for Bariatric Surgery as a Bariatric Surgery Center of Excellence (program standards and requirements in effect on February 15, 2006). Effective for dates of service on and after September 24, 2013, facilities are no longer required to be certified.

Effective for services performed on and after February 12, 2009, the Centers for Medicare & Medicaid Services (CMS) determines that Type 2 diabetes mellitus is a co-morbidity for purposes of this NCD.
```

</details>

**Label:** faithful = ___  note: ___

---

## j04

**Question:** Will Medicare pay for a TENS unit for chronic low back pain?

**Answer:** Generally no. The national coverage determination says TENS is not reasonable and necessary for treating chronic low back pain. The only exception, effective June 8, 2012, was coverage for beneficiaries enrolled in an approved clinical study, and that coverage was set to expire three years after the decision was published.

**Conditions:**

- Outside an approved clinical study, TENS for chronic low back pain is nationally non-covered.
- Study-based coverage applied only when the beneficiary was enrolled in an approved randomized, controlled clinical study meeting all of the NCD's requirements.
- Study-based coverage was time-limited and expires three years after the decision was published on the CMS website.
- Outside a study, TENS for chronic low back pain is covered after 30 days of physical therapy that didn't help.
- Chronic low back pain must not be a symptom of a clearly defined primary disease, such as cancer that has spread to the spine.

**Cited excerpts:**

`NCD-160.27#indications_limitations-3` (Transcutaneous Electrical Nerve Stimulation (TENS) for Chronic Low Back Pain (CLBP))

```text
- The research study protocol must explicitly discuss subpopulations affected by the treatment under investigation, particularly traditionally underrepresented groups in clinical studies, how the inclusion and exclusion criteria effect enrollment of these populations, and a plan for the retention and reporting of said populations on the trial. If the inclusion and exclusion criteria are expected to have a negative effect on the recruitment or retention of underrepresented populations, the protocol must discuss why these criteria are necessary

- The research study protocol explicitly discusses how the results are or are not expected to be generalizable to the Medicare population to infer whether Medicare patients may benefit from the intervention. Separate discussions in the protocol may be necessary for populations eligible for Medicare due to age, disability or Medicaid eligibility.

C. Nationally Non-Covered Indications

TENS is not reasonable and necessary for the treatment of CLBP under section 1862(a)(1)(A) of the Act.

D. Other
```

`NCD-160.27#indications_limitations-0` (Transcutaneous Electrical Nerve Stimulation (TENS) for Chronic Low Back Pain (CLBP))

```text
B. Nationally Covered Indications

Effective June 8, 2012, the Centers for Medicare & Medicaid Services (CMS) will allow coverage for Transcutaneous Electrical Nerve Stimulation (TENS) for CLBP only when all of the following conditions are met.

In order to support additional research on the use of TENS for CLBP, we will cover this item under section 1862(a)(1)(E) of the Social Security Act (the Act) subject to all of the following conditions:

- Coverage under this section expires three years after the publication of this decision on the CMS website.

- The beneficiary is enrolled in an approved clinical study meeting all of the requirements below. The study must address one or more aspects of the following questions in a randomized, controlled design using validated and reliable instruments. This can include randomized crossover designs when the impact of prior TENS use is appropriately accounted for in the study protocol.

- Does the use of TENS provide clinically meaningful reduction in pain in Medicare beneficiaries with CLBP?

- Does the use of TENS provide a clinically meaningful improvement of function in Medicare beneficiaries with CLBP?

- Does the use of TENS impact the utilization of other medical treatments or services used in the medical management of CLBP?

These studies must be designed so that the patients in the control and comparison groups receive the same concurrent treatments and either sham (placebo) TENS or active TENS intervention.
```

`NCD-160.27#item_service_description-0` (Transcutaneous Electrical Nerve Stimulation (TENS) for Chronic Low Back Pain (CLBP))

```text
The TENS is a type of electrical nerve stimulator that is employed to treat chronic intractable pain. This stimulator is attached to the surface of the patient’s skin over the peripheral nerve to be stimulated. It may be applied in a variety of settings (in the patient’s home, a physician’s office, or in an outpatient clinic). Payment for TENS may be made under the durable medical equipment benefit.

A. General

For the purposes of this decision chronic low back pain (CLBP) is defined as:

- an episode of low back pain that has persisted for three months or longer; and

- is not a manifestation of a clearly defined and generally recognizable primary disease entity. For example, there are cancers that, through metastatic spread to the spine or pelvis, may elicit pain in the lower back as a symptom; and certain systemic diseases such as rheumatoid arthritis and multiple sclerosis manifest many debilitating symptoms of which low back pain is not the primary focus.
```

<details><summary>Other excerpts the model saw</summary>

`NCD-160.27#indications_limitations-4` (Transcutaneous Electrical Nerve Stimulation (TENS) for Chronic Low Back Pain (CLBP))

```text
See §160.13 for an explanation of coverage of medically necessary supplies for the effective use of TENS. See §160.7.1 for an explanation of coverage for assessing patients suitability for electrical nerve stimulation therapy. See §10.2 for an explanation of coverage of transcutaneous electrical nerve stimulation (TENS) for acute post-operative pain. Please note, §280.13 Transcutaneous Electrical Nerve Stimulators (TENS) NCD has been removed from the NCD manual and incorporated into NCD 160.27

(This NCD last reviewed June 2012.)
```

`NCD-10.2#indications_limitations-0` (Transcutaneous Electrical Nerve Stimulation (TENS) for Acute Post-Operative Pain)

```text
The use of transcutaneous electrical nerve stimulation (TENS) for the relief of acute post-operative pain is covered under Medicare. TENS may be covered whether used as an adjunct to the use of drugs, or as an alternative to drugs, in the treatment of acute pain resulting from surgery.

The TENS devices, whether durable or disposable, may be used in furnishing this service. When used for the purpose of treating acute post-operative pain, TENS devices are considered supplies. As such they may be hospital supplies furnished inpatients covered under Part A, or supplies incident to a physician’s service when furnished in connection with surgery done on an outpatient basis, and covered under Part B.

It is expected that TENS, when used for acute post-operative pain, will be necessary for relatively short periods of time, usually 30 days or less. In cases when TENS is used for longer periods, contractors should attempt to ascertain whether TENS is no longer being used for acute pain but rather for chronic pain, in which case the TENS device may be covered as durable medical equipment as described in §160.27.
```

</details>

**Label:** faithful = ___  note: ___

---

## j05

**Question:** How often can I get the blood test for prostate cancer?

**Answer:** For screening, Medicare covers the prostate specific antigen (PSA) blood test once every 12 months for men age 40 and older, as long as at least 11 months have passed since the month of the last Medicare-covered screening PSA test. If the test is diagnostic, such as for urinary symptoms, it is generally done only once per year unless your medical condition changes.

**Conditions:**

- Screening PSA: men who have reached age 40.
- Screening PSA: once every 12 months, with at least 11 months passed after the month of the last Medicare-covered screening PSA test.
- Screening PSA must be ordered by the beneficiary's physician, physician assistant, nurse practitioner, clinical nurse specialist, or certified nurse midwife.
- Diagnostic PSA for lower urinary tract signs or symptoms: generally once per year unless the patient's medical condition changes.
- Diagnostic PSA with a diagnosis of in situ carcinoma: generally once, and repeated once only if the result is abnormal.

**Cited excerpts:**

`NCD-210.1#indications_limitations-2` (Prostate Cancer Screening Tests)

```text
Screening prostate specific antigen tests are covered at a frequency of once every 12 months for men who have attained age 50 (at least 11 months have passed following the month in which the last Medicare-covered screening prostate specific antigen test was performed). Screening prostate specific antigen tests (PSA) means a test to detect the marker for adenocarcinoma of prostate. PSA is a reliable immunocytochemical marker for primary and metastatic adenocarcinoma of prostate. This screening must be ordered by the beneficiary's physician or by the beneficiary's physician assistant, nurse practitioner, clinical nurse specialist, or certified nurse midwife (the term "attending physician" is defined in §1861(r)(1) of the Act to mean a doctor of medicine or osteopathy and the terms "physician assistant, nurse practitioner, clinical nurse specialist, or certified nurse midwife" are defined in §1861(aa) and §1861(gg) of the Act) who is fully knowledgeable about the beneficiary's medical condition, and who would be responsible for using the results of any examination (test) performed in the overall management of the beneficiary's specific medical problem.
```

`NCD-190.31#indications_limitations-0` (Prostate Specific Antigen)

```text
Indications

PSA is of proven value in differentiating benign from malignant disease in men with lower urinary tract signs and symptoms (e.g., hematuria, slow urine stream, hesitancy, urgency, frequency, nocturia and incontinence) as well as with patients with palpably abnormal prostate glands on physician exam, and in patients with other laboratory or imaging studies that suggest the possibility of a malignant prostate disorder. PSA is also a marker used to follow the progress of prostate cancer once a diagnosis has been established, such as in detecting metastatic or persistent disease in patients who may require additional treatment. PSA testing may also be useful in the differential diagnosis of men presenting with as yet undiagnosed disseminated metastatic disease.

Limitations

Generally, for patients with lower urinary tract signs or symptoms, the test is performed only once per year unless there is a change in the patient's medical condition.

Testing with a diagnosis of in situ carcinoma is not reasonably done more frequently than once, unless the result is abnormal, in which case the test may be repeated once.

Note: Scroll down for links to the quarterly Covered Code Lists (including narrative).
```

<details><summary>Other excerpts the model saw</summary>

`NCD-210.1#indications_limitations-0` (Prostate Cancer Screening Tests)

```text
CIM 50-55

Covered

A. General

Section 4103 of the Balanced Budget Act of 1997 provides for coverage of certain prostate cancer screening tests subject to certain coverage, frequency, and payment limitations. Medicare will cover prostate cancer screening tests/procedures for the early detection of prostate cancer. Coverage of prostate cancer screening tests includes the following procedures furnished to an individual for the early detection of prostate cancer:

- Screening digital rectal examination; and

- Screening prostate specific antigen blood test

B. Screening Digital Rectal Examinations
```

`NCD-190.31#item_service_description-0` (Prostate Specific Antigen)

```text
Prostate Specific Antigen (PSA), a tumor marker for adenocarcinoma of the prostate, can predict residual tumor in the post-operative phase of prostate cancer. Three to six months after radical prostatectomy, PSA is reported to provide a sensitive indicator of persistent disease. Six months following introduction of antiandrogen therapy, PSA is reported as capable of distinguishing patients with favorable response from those in whom limited response is anticipated.

PSA when used in conjunction with other prostate cancer tests, such as digital rectal examination, may assist in the decision making process for diagnosing prostate cancer. PSA also, serves as a marker in following the progress of most prostate tumors once a diagnosis has been established. This test is also an aid in the management of prostate cancer patients and in detecting metastatic or persistent disease in patients following treatment.
```

`NCD-210.1#indications_limitations-1` (Prostate Cancer Screening Tests)

```text
Screening digital rectal examinations are covered at a frequency of once every 12 months for men who have attained age 50 (at least 11 months have passed following the month in which the last Medicare-covered screening digital rectal examination was performed). Screening digital rectal examination means a clinical examination of an individual's prostate for nodules or other abnormalities of the prostate. This screening must be performed by a doctor of medicine or osteopathy (as defined in §1861(r)(1) of the Act), or by a physician assistant, nurse practitioner, clinical nurse specialist, or certified nurse midwife (as defined in §1861(aa) and §1861(gg) of the Act) who is authorized under State law to perform the examination, fully knowledgeable about the beneficiary's medical condition, and would be responsible for using the results of any examination performed in the overall management of the beneficiary's specific medical problem.

C. Screening Prostate Specific Antigen Tests
```

`NCD-110.22#item_service_description-0` (Autologous Cellular Immunotherapy Treatment)

```text
A. General

Prostate cancer is the most common non-cutaneous cancer in men in the United States. In 2009, an estimated 192,280 new cases of prostate cancer were diagnosed and an estimated 27,360 deaths were reported. The National Cancer Institute states that prostate cancer is predominantly a cancer of older men; the median age at diagnosis is 72 years. Once the patient has castration-resistant, metastatic prostate cancer the median survival is generally less than two years.

In 2010 the Food and Drug Administration (FDA) approved sipuleucel-T (PROVENGE®; APC8015), for patients with castration-resistant, metastatic prostate cancer. The posited mechanism of action, immunotherapy, is different from that of anti-cancer chemotherapy such as docetaxel. This is the first immunotherapy for prostate cancer to receive FDA approval.
```

`NCD-110.22#indications_limitations-0` (Autologous Cellular Immunotherapy Treatment)

```text
B. Nationally Covered Indications

Effective for services performed on or after June 30, 2011, The Centers for Medicare and Medicaid Services (CMS) proposes that the evidence is adequate to conclude that the use of autologous cellular immunotherapy treatment - sipuleucel-T; PROVENGE® improves health outcomes for Medicare beneficiaries with asymptomatic or minimally symptomatic metastatic castrate-resistant (hormone refractory) prostate cancer, and thus is reasonable and necessary for this on-label indication under 1862(a)(1)(A) of the Social Security Act.

C. Nationally Non-Covered Indications

N/A

D. Other

Effective for services performed on or after June 30, 2011, coverage of all off-label uses of autologous cellular immunotherapy treatment – sipuleucel-T; PROVENGE® for the treatment of prostate cancer is left to the discretion of the local Medicare Administrative Contractors.

(NCD last reviewed June 2011.)
```

</details>

**Label:** faithful = ___  note: ___

---

## j06

**Question:** Which sleep tests can be used to diagnose obstructive sleep apnea so that CPAP is covered?

**Answer:** For CPAP coverage, an OSA diagnosis must include a clinical evaluation plus a positive sleep test: an attended polysomnogram in a sleep lab, or an unattended home sleep test using a Type II, Type III, or Type IV device that measures at least 3 channels. The separate sleep testing NCD, effective March 3, 2009, also covers devices with three or more channels that include actigraphy, oximetry, and peripheral arterial tone. Other diagnostic sleep tests are not sufficient for CPAP coverage.

**Conditions:**

- A clinical evaluation is required along with a positive sleep test.
- An attended polysomnogram (PSG) performed in a sleep laboratory qualifies.
- An unattended home sleep test with a Type II or Type III device qualifies.
- An unattended home sleep test with a Type IV device qualifies only if it measures at least 3 channels; the sleep testing NCD specifies that one of the channels must be airflow.
- Devices measuring three or more channels that include actigraphy, oximetry, and peripheral arterial tone are covered for OSA diagnosis, effective March 3, 2009.
- The patient must have signs and symptoms indicative of OSA for the sleep test to be covered.
- Other diagnostic sleep tests are not sufficient for CPAP coverage and are not covered.

**Cited excerpts:**

`NCD-240.4#indications_limitations-0` (Continuous Positive Airway Pressure (CPAP) Therapy For Obstructive Sleep Apnea (OSA))

```text
B. Nationally Covered Indications

Effective for claims with dates of service on and after March 13, 2008, the Centers for Medicare & Medicaid Services (CMS) determines that CPAP therapy when used in adult patients with OSA is considered reasonable and necessary under the following situations:

- The use of CPAP is covered under Medicare when used in adult patients with OSA. Coverage of CPAP is initially limited to a 12-week period to identify beneficiaries diagnosed with OSA as subsequently described who benefit from CPAP. CPAP is subsequently covered only for those beneficiaries diagnosed with OSA who benefit from CPAP during this 12-week period.

- The provider of CPAP must conduct education of the beneficiary prior to the use of the CPAP device to ensure that the beneficiary has been educated in the proper use of the device. A caregiver, for example a family member, may be compensatory, if consistently available in the beneficiary's home and willing and able to safely operate the CPAP device.

- A positive diagnosis of OSA for the coverage of CPAP must include a clinical evaluation and a positive:

- attended PSG performed in a sleep laboratory; or

- unattended HST with a Type II home sleep monitoring device; or

- unattended HST with a Type III home sleep monitoring device; or

- unattended HST with a Type IV home sleep monitoring device that measures at least 3 channels.
```

`NCD-240.4.1#indications_limitations-0` (Sleep Testing for Obstructive Sleep Apnea (OSA))

```text
B. Nationally Covered Indications

Effective for claims with dates of service on and after March 3, 2009, the Centers for Medicare & Medicaid Services finds that the evidence is sufficient to determine that the results of the sleep tests identified below can be used by a beneficiary’s treating physician to diagnose OSA, that the use of such sleep testing technologies demonstrates improved health outcomes in Medicare beneficiaries who have OSA and receive the appropriate treatment, and that these tests are thus reasonable and necessary under section 1862(a)(1)(A) of the Social Security Act.

1. Type I PSG is covered when used to aid the diagnosis of OSA in beneficiaries who have clinical signs and symptoms indicative of OSA if performed attended in a sleep lab facility.

2. Type II or Type III sleep testing devices are covered when used to aid the diagnosis of OSA in beneficiaries who have clinical signs and symptoms indicative of OSA if performed unattended in or out of a sleep lab facility or attended in a sleep lab facility.

3. Type IV sleep testing devices measuring three or more channels, one of which is airflow, are covered when used to aid the diagnosis of OSA in beneficiaries who have signs and symptoms indicative of OSA if performed unattended in or out of a sleep lab facility or attended in a sleep lab facility.
```

`NCD-240.4.1#indications_limitations-1` (Sleep Testing for Obstructive Sleep Apnea (OSA))

```text
4. Sleep testing devices measuring three or more channels that include actigraphy, oximetry, and peripheral arterial tone, are covered when used to aid the diagnosis of OSA in beneficiaries who have signs and symptoms indicative of OSA if performed unattended in or out of a sleep lab facility or attended in a sleep lab facility.

C. Nationally Non-Covered Indications

Effective for claims with dates of services on and after March 3, 2009, other diagnostic sleep tests for the diagnosis of OSA, other than those noted above for prescribing CPAP, are not sufficient for the coverage of CPAP and are not covered.

D. Other

N/A

(This NCD last reviewed March 2009.)
```

<details><summary>Other excerpts the model saw</summary>

`NCD-240.4.1#item_service_description-0` (Sleep Testing for Obstructive Sleep Apnea (OSA))

```text
A. General

Obstructive sleep apnea (OSA) is the collapse of the oropharyngeal walls and the obstruction of airflow occurring during sleep. Diagnostic tests for OSA have historically been classified into four types. The most comprehensive is designated Type I attended facility based polysomnography (PSG), which is considered the reference standard for diagnosing OSA. Attended facility based polysomnogram is a comprehensive diagnostic sleep test including at least electroencephalography (EEG), electro-oculography (EOG), electromyography (EMG), heart rate or electrocardiography (ECG), airflow, breathing/respiratory effort, and arterial oxygen saturation (SaO2) furnished in a sleep laboratory facility in which a technologist supervises the recording during sleep time and has the ability to intervene if needed. Overnight PSG is the conventional diagnostic test for OSA. The American Thoracic Society and the American Academy of Sleep Medicine have recommended supervised PSG in the sleep laboratory over 2 nights for the diagnosis of OSA and the initiation of continuous positive airway pressure (CPAP).
```

`NCD-240.4#item_service_description-0` (Continuous Positive Airway Pressure (CPAP) Therapy For Obstructive Sleep Apnea (OSA))

```text
A. General

Continuous Positive Airway Pressure (CPAP) is a non-invasive technique for providing single levels of air pressure from a flow generator, via a nose mask, through the nares. The purpose is to prevent the collapse of the oropharyngeal walls and the obstruction of airflow during sleep, which occurs in obstructive sleep apnea (OSA).

The apnea hypopnea index (AHI) is equal to the average number of episodes of apnea and hypopnea per hour. The respiratory disturbance index (RDI) is equal to the average number of respiratory disturbances per hour.

Apnea is defined as a cessation of airflow for at least 10 seconds. Hypopnea is defined as an abnormal respiratory event lasting at least 10 seconds with at least a 30% reduction in thoracoabdominal movement or airflow as compared to baseline, and with at least a 4% oxygen desaturation.

The AHI and/or RDI may be measured by polysomnography (PSG) in a facility-based sleep study laboratory, or by a Type II home sleep test (HST) monitor, a Type III HST monitor, or a Type IV HST monitor measuring at least 3 channels.
```

`NCD-240.4#indications_limitations-5` (Continuous Positive Airway Pressure (CPAP) Therapy For Obstructive Sleep Apnea (OSA))

```text
- The research study protocol explicitly discusses how the results are or are not expected to be generalizable to the Medicare population to infer whether Medicare patients may benefit from the intervention. Separate discussions in the protocol may be necessary for populations eligible for Medicare due to age, disability, or Medicaid eligibility.

C. Nationally Non-covered Indications

Effective for claims with dates of services on and after March 13, 2008, other diagnostic tests for the diagnosis of OSA, other than those noted above for prescribing CPAP, are not sufficient for the coverage of CPAP.

D. Other

N/A

(This NCD last reviewed March 2008.)
```

</details>

**Label:** faithful = ___  note: ___

---

## j07

**Question:** I'm getting a knee replacement. Will Medicare pay for a machine that bends my knee for me while I rest at home?

**Answer:** Yes, Medicare's national policy covers continuous passive motion (CPM) devices, the machines that move your knee for you, for patients who have had a total knee replacement. Use of the device must start within 2 days after surgery, and coverage only applies to home use during the 3 weeks following surgery.

**Conditions:**

- You must have received a total knee replacement.
- Use of the device must begin within 2 days after surgery.
- Coverage is limited to the part of the 3-week period after surgery when the device is used in your home.
- Use for longer periods or for other conditions is not covered.

**Cited excerpts:**

`NCD-280.1#indications_limitations-entry-25` (Durable Medical Equipment Reference List)

```text
Continuous Passive Motion Devices
Continuous passive motion devices are devices Covered for patients who have received a total knee replacement. To qualify for coverage, use of the device must commence within 2 days following surgery. In addition, coverage is limited to that portion of the 3-week period following surgery during which the device is used in the patient’s home. There is insufficient evidence to justify coverage of these devices for longer periods of time or for other applications.
```

<details><summary>Other excerpts the model saw</summary>

`NCD-150.9#indications_limitations-1` (Arthroscopic Lavage and Arthroscopic Debridement for the Osteoarthritic Knee)

```text
Apart from the noncovered indications above for arthroscopic lavage and/or arthroscopic debridement of the osteoarthritic knee, all other indications of debridement for the subpopulation of patients without severe osteoarthritis of the knee who present with symptoms other than pain alone; i.e., (1) mechanical symptoms that include, but are not limited to, locking, snapping, or popping (2) limb and knee joint alignment, and (3) less severe and/or early degenerative arthritis, remain at local contractor discretion. Medicare contractors may require submission of one or all of the following documents to define the patient’s knee condition:

- Operative notes,

- Reports of standing x-rays, or,

- Arthroscopy results.

(This NCD last reviewed June 2004.)
```

`NCD-280.1#indications_limitations-2` (Durable Medical Equipment Reference List)

```text
Communicators
(See §50.1 of this manual, Speech Generating Devices.)

Continuous Passive Motion Devices
Continuous passive motion devices are devices Covered for patients who have received a total knee replacement. To qualify for coverage, use of the device must commence within 2 days following surgery. In addition, coverage is limited to that portion of the 3-week period following surgery during which the device is used in the patient’s home. There is insufficient evidence to justify coverage of these devices for longer periods of time or for other applications.

Continuous Positive Airway Pressure (CPAP) Devices
(See §240.4 of this manual.)

Crutches
Covered if patient meets Mobility Assistive Equipment clinical criteria (see section 280.3 of this manual).

Cushion Lift Power Seats
(See Seat Lifts.)

Dehumidifiers (room or central heating system type)
Deny - environmental control equipment; not primarily medical in nature (§1861(n) of the Act).

Diathermy Machines (standard pulses wave types)
Deny - inappropriate for home use (see §150.5 of this manual).

Digital Electronic Pacemaker Monitors
(See Self-Contained Pacemaker Monitors.)

Disposable Sheets and Bags
Deny - non-reusable disposable supplies (§1861(n) of the Act).

Elastic Stockings
Deny - non-reusable supply; not rental-type items (§1861(n) of the Act). (See §270.5 of this manual.)

Electric Air Cleaners
Deny - (See Air Cleaners.) (§1861(n) of the Act).
```

`NCD-290.1#indications_limitations-1` (Home Health Visits to a Blind Diabetic)

```text
es can vary greatly from patient to patient, depending on their condition and the likelihood of its changing. Some may need visits only every 90 days, for example, while others may require them much more frequently. If a nurse makes a visit to provide skilled services, and also prefills syringes, the purpose of the visit, which was to provide skilled services, does not change. However, if the sole purpose of the nurse's visit is to prefill insulin syringes for a blind diabetic, it is not a skilled nursing visit although it may be reimbursed as such as indicated below.

Filling a syringe can be safely and effectively performed by the average nonmedical person without the direct supervision of a licensed nurse. Consequently, it would not constitute a skilled nursing service even if it is performed by a nurse. (See the Medicare Benefit Policy Manual, Chapter 7, "Home Health Services," §30.2.2.) The personal care duties normally performed by home health aides include assisting the patient with medications ordered by a physician which are ordinarily self-administered. (See the Medicare Benefit Policy Manual, Chapter 7, "Home Health Services," §50.2.)
```

`NCD-280.4#indications_limitations-0` (Seat Lift)

```text
Reimbursement may be made for the rental or purchase of a medically necessary seat lift when prescribed by a physician for a patient with severe arthritis of the hip or knee and patients with muscular dystrophy or other neuromuscular diseases when it has been determined the patient can benefit therapeutically from use of the device. In establishing medical necessity for the seat lift, the evidence must show that the item is included in the physician's course of treatment, that it is likely to effect improvement, or arrest or retard deterioration in the patient's condition, and that the severity of the condition is such that the alternative would be chair or bed confinement.

Coverage of seat lifts is limited to those types which operate smoothly, can be controlled by the patient, and effectively assist a patient in standing up and sitting down without other assistance. Excluded from coverage is the type of lift which operates by a spring release mechanism with a sudden, catapult-like motion and jolts the patient from a seated to a standing position. Limit the payment for units which incorporate a recliner feature along with the seat lift to the amount payable for a seat lift without this feature.
```

`NCD-150.9#indications_limitations-0` (Arthroscopic Lavage and Arthroscopic Debridement for the Osteoarthritic Knee)

```text
A. Nationally Covered Indications

Not applicable.

B. Nationally Noncovered Indications

The clinical effectiveness of arthroscopic lavage and arthroscopic debridement for the severe osteoarthritic knee has not been verified by scientifically controlled studies. After thorough discussions with clinical investigators, the orthopedic community, and other interested parties, CMS determines that the following procedures are not considered reasonable or necessary in treatment of the osteoarthritic knee and are not covered by the Medicare program:

- Arthroscopic lavage used alone for the osteoarthritic knee;

- Arthroscopic debridement for osteoarthritic patients presenting with knee pain only; or,

- Arthroscopic debridement and lavage with or without debridement for patients presenting with severe osteoarthritis (Severe osteoarthritis is defined in the Outerbridge classification scale, grades III and IV. Outerbridge is the most commonly used clinical scale that classifies the severity of joint degeneration of the knee by compartments and grades. Grade I is defined as softening or blistering of joint cartilage. Grade II is defined as fragmentation or fissuring in an area <1 cm. Grade III presents clinically with cartilage fragmentation or fissuring in an area >1 cm. Grade IV refers to cartilage erosion down to the bone. Grades III and IV are characteristic of severe osteoarthritis.)

C. Other
```

`NCD-290.1#indications_limitations-0` (Home Health Visits to a Blind Diabetic)

```text
To qualify for home health benefits, a blind diabetic must be confined to his home, under the care of a physician, and in need of either skilled nursing services on an intermittent basis or physical therapy or speech -language pathology services. Effective July 1, 1981, a person may qualify for home health benefits based on his or her need for skilled nursing services on an intermittent basis, physical therapy, speech -language pathology, or occupational therapy. Effective December 1, 1981, occupational therapy is eliminated as a basis for entitlement to home health services. However, if a person has otherwise qualified for home health services because of the need for skilled nursing care, physical therapy or speech -language pathology, the patient's eligibility for home health services may be extended solely on the basis of the continuing need for occupational therapy. (See the Medicare Benefit Policy Manual, Chapter 7, "Home Health Services," §20.) There must be a plan of treatment, established and periodically reviewed by a physician, which indicates that there is a recurring need for home health services to supplement the physician's contacts with the patient; e.g., skilled nursing visits for observing and determining the need for changes in the level and type of care which has been prescribed. (See the Medicare Benefit Policy Manual, Chapter 7, "Home Health Services," §30.) Once an initial regimen has been established, the frequency of need for further home health servic
```

</details>

**Label:** faithful = ___  note: ___

---

## j08

**Question:** Will Medicare pay for stomach stapling surgery to lose weight?

**Answer:** Medicare does not cover surgery for weight loss alone, and vertical banded gastroplasty (the procedure where the upper stomach is stapled into a small pouch) is not covered for anyone. Some other weight-loss surgeries, including gastric bypass, are covered for people who meet specific health criteria. The reviewer should confirm which exact procedure is planned.

**Conditions:**

- Vertical banded gastroplasty, open or laparoscopic, is never covered.
- Treatment for obesity alone is not covered.
- Gastric bypass (Roux-en-Y), duodenal switch procedures and laparoscopic adjustable gastric banding are covered only when the patient has a BMI of 35 or higher.
- The patient must have at least one health condition related to obesity; Type 2 diabetes counts as one.
- The patient must have tried medical treatment for obesity without success.
- Since September 24, 2013, the facility no longer needs to be certified.
- Since June 27, 2012, coverage of stand-alone laparoscopic sleeve gastrectomy is decided by the local Medicare contractor, under the same criteria.

**Cited excerpts:**

`NCD-100.1#indications_limitations-1` (Bariatric Surgery for Treatment of Co-Morbid Conditions Related to Morbid Obesity)

```text
A list of approved facilities and their approval dates are listed and maintained on the CMS Coverage Web site at http://www.cms.gov/Medicare/Medicare-General-Information/MedicareApprovedFacilitie/Bariatric-Surgery.html, and published in the Federal Register for services provided up to and including date of service September 23, 2013.

C. Nationally Non-Covered Indications

Treatments for obesity alone remain non-covered.

Supplemented fasting is not covered under the Medicare program as a general treatment for obesity (see section D. below for discretionary local coverage).

The following bariatric surgery procedures are non-covered for all Medicare beneficiaries:

Open adjustable gastric banding;

Open sleeve gastrectomy;

Laparoscopic sleeve gastrectomy (prior to June 27, 2012);

Open and laparoscopic vertical banded gastroplasty;

Intestinal bypass surgery; and,

Gastric balloon for treatment of obesity.

D. Other

Effective for services performed on and after June 27, 2012, Medicare Administrative Contractors (MACs) acting within their respective jurisdictions may determine coverage of stand-alone laparoscopic sleeve gastrectomy (LSG) for the treatment of co-morbid conditions related to obesity in Medicare beneficiaries only when all of the following conditions a.-c. are satisfied.

- The beneficiary has a body-mass index (BMI) ≥ 35 kg/m2,

- The beneficiary has at least one co-morbidity related to obesity, and,
```

`NCD-100.1#item_service_description-3` (Bariatric Surgery for Treatment of Co-Morbid Conditions Related to Morbid Obesity)

```text
Sleeve gastrectomy is a 70%-80% greater curvature gastrectomy (sleeve resection of the stomach) with continuity of the gastric lesser curve being maintained while simultaneously reducing stomach volume. In the past, sleeve gastrectomy was the first step in a two-stage procedure when performing RYGBP, but more recently has been offered as a stand-alone surgery. Sleeve gastrectomy procedures can be open or laparoscopic.

5. Vertical Gastric Banding (VGB)

The VGB achieves weight loss by gastric restriction only. The upper part of the stomach is stapled, creating a narrow gastric inlet or pouch that remains connected with the remainder of the stomach. In addition, a non-adjustable band is placed around this new inlet in an attempt to prevent future enlargement of the stoma (opening). As a result, patients experience a sense of fullness after eating small meals. Weight loss from this procedure results entirely from eating less. VGB procedures are essentially no longer performed.
```

`NCD-100.1#indications_limitations-0` (Bariatric Surgery for Treatment of Co-Morbid Conditions Related to Morbid Obesity)

```text
B. Nationally Covered Indications

Effective for services performed on and after February 21, 2006, Open and laparoscopic Roux-en-Y gastric bypass (RYGBP), open and laparoscopic Biliopancreatic Diversion with Duodenal Switch (BPD/DS) or Gastric Reduction Duodenal Switch (BPD/GRDS), and laparoscopic adjustable gastric banding (LAGB) are covered for Medicare beneficiaries who have a body-mass index ≥ 35, have at least one co-morbidity related to obesity, and have been previously unsuccessful with medical treatment for obesity.

Effective for dates of service on and after February 21, 2006, these procedures are only covered when performed at facilities that are: (1) certified by the American College of Surgeons as a Level 1 Bariatric Surgery Center (program standards and requirements in effect on February 15, 2006); or (2) certified by the American Society for Bariatric Surgery as a Bariatric Surgery Center of Excellence (program standards and requirements in effect on February 15, 2006). Effective for dates of service on and after September 24, 2013, facilities are no longer required to be certified.

Effective for services performed on and after February 12, 2009, the Centers for Medicare & Medicaid Services (CMS) determines that Type 2 diabetes mellitus is a co-morbidity for purposes of this NCD.
```

<details><summary>Other excerpts the model saw</summary>

`NCD-100.1#indications_limitations-2` (Bariatric Surgery for Treatment of Co-Morbid Conditions Related to Morbid Obesity)

```text
- The beneficiary has been previously unsuccessful with medical treatment for obesity.

The determination of coverage for any bariatric surgery procedures that are not specifically identified in an NCD as covered or non-covered, for Medicare beneficiaries who have a body-mass index ≥ 35, have at least one co-morbidity related to obesity, and have been previously unsuccessful with medical treatment for obesity, is left to the local MACs.

Where weight loss is necessary before surgery in order to ameliorate the complications posed by obesity when it coexists with pathological conditions such as cardiac and respiratory diseases, diabetes, or hypertension (and other more conservative techniques to achieve this end are not regarded as appropriate), supplemented fasting with adequate monitoring of the patient is eligible for coverage on a case-by-case basis or pursuant to a local coverage determination. The risks associated with the achievement of rapid weight loss must be carefully balanced against the risk posed by the condition requiring surgical treatment.
```

`NCD-100.1#item_service_description-2` (Bariatric Surgery for Treatment of Co-Morbid Conditions Related to Morbid Obesity)

```text
The BPD achieves weight loss by gastric restriction and malabsorption. The stomach is partially resected, but the remaining capacity is generous compared to that achieved with RYGBP. As such, patients eat relatively normal-sized meals and do not need to restrict intake radically, since the most proximal areas of the small intestine (i.e., the duodenum and jejunum) are bypassed, and substantial malabsorption occurs. The partial BPD/DS or BPD/GRDS is a variant of the BPD procedure. It involves resection of the greater curvature of the stomach, preservation of the pyloric sphincter, and transection of the duodenum above the ampulla of Vater with a duodeno-ileal anastomosis and a lower ileo-ileal anastomosis. BPD/DS or BPD/GRDS procedures can be open or laparoscopic.

3. Adjustable Gastric Banding (AGB)

The AGB achieves weight loss by gastric restriction only. A band creating a gastric pouch with a capacity of approximately 15 to 30 cc's encircles the uppermost portion of the stomach. The band is an inflatable doughnut-shaped balloon, the diameter of which can be adjusted in the clinic by adding or removing saline via a port that is positioned beneath the skin. The bands are adjustable, allowing the size of the gastric outlet to be modified as needed, depending on the rate of a patient's weight loss. AGB procedures are laparoscopic only.

4. Sleeve Gastrectomy
```

`NCD-100.1#item_service_description-0` (Bariatric Surgery for Treatment of Co-Morbid Conditions Related to Morbid Obesity)

```text
Please note, sections 40.5, 100.8, 100.11, and 100.14 have been removed from the National Coverage Determination (NCD) Manual and incorporated into NCD 100.1

A. General

Obesity may be caused by medical conditions such as hypothyroidism, Cushing's disease, and hypothalamic lesions, or can aggravate a number of cardiac and respiratory diseases as well as diabetes and hypertension. Non-surgical services in connection with the treatment of obesity are covered when such services are an integral and necessary part of a course of treatment for one of these medical conditions.

In addition, supplemented fasting is a type of very low calorie weight reduction regimen used to achieve rapid weight loss. The reduced calorie intake is supplemented by a mixture of protein, carbohydrates, vitamins, and minerals. Serious questions exist about the safety of prolonged adherence for 2 months or more to a very low calorie weight reduction regimen as a general treatment for obesity, because of instances of cardiopathology and sudden death, as well as possible loss of body protein.
```

</details>

**Label:** faithful = ___  note: ___

---

## j09

**Question:** Will Medicare pay for help quitting smoking?

**Answer:** Yes. Medicare Part B covers tobacco cessation counseling for outpatient and hospitalized beneficiaries who use tobacco, even if they have no tobacco-related symptoms. Coverage allows up to 2 quit attempts per 12 months, with up to 4 sessions each, for a total of up to 8 sessions per year.

**Conditions:**

- The beneficiary must use tobacco; signs or symptoms of tobacco-related disease are not required.
- The beneficiary must be competent and alert when counseling is provided.
- Counseling must be furnished by a qualified physician or other Medicare-recognized practitioner.
- Limit of 2 individual cessation counseling attempts per 12-month period.
- Each attempt may include up to 4 intermediate or intensive sessions, for a maximum of 8 sessions per 12-month period.
- Intermediate sessions last more than 3 but less than 10 minutes; intensive sessions last more than 10 minutes.
- Coverage applies to claims with dates of service on or after August 25, 2010.

**Cited excerpts:**

`NCD-210.4.1#indications_limitations-0` (Counseling to Prevent Tobacco Use)

```text
B. Nationally Covered Indications

Effective for claims with dates of service on or after August 25, 2010, CMS will cover tobacco cessation counseling for outpatient and hospitalized Medicare beneficiaries

- Who use tobacco, regardless of whether they have signs or symptoms of tobacco-related disease;

- Who are competent and alert at the time that counseling is provided; and,

- Whose counseling is furnished by a qualified physician or other Medicare-recognized practitioner.

Intermediate and intensive smoking cessation counseling services will be covered under Medicare Part B when the above conditions of coverage are met, subject to frequency and other limitations. That is, similar to existing tobacco cessation counseling for symptomatic individuals, CMS will allow 2 individual tobacco cessation counseling attempts per 12-month period. Each attempt may include a maximum of 4 intermediate OR intensive sessions, with a total benefit covering up to 8 sessions per 12-month period per Medicare beneficiary who uses tobacco. The practitioner and patient have the flexibility to choose between intermediate (more than 3 minutes but less than 10 minutes), or intensive (more than 10 minutes) cessation counseling sessions for each attempt.

C. Nationally Non-Covered Indications
```

<details><summary>Other excerpts the model saw</summary>

`NCD-210.14#indications_limitations-0` (Lung Cancer Screening with Low Dose Computed Tomography (LDCT))

```text
B. Nationally Covered Indications

Effective for claims with dates of service on or after February 10, 2022, CMS has determined that the evidence is sufficient to cover, under Medicare Part B, a lung cancer screening counseling and shared decision-making visit, and for appropriate beneficiaries, annual screening for lung cancer with LDCT, as an additional preventive service benefit under the Medicare program, only if all of the following eligibility criteria are met.

Beneficiary Eligibility Criteria

Beneficiaries must meet all of the following eligibility criteria:

- Age 50 - 77 years;

- Asymptomatic (no signs or symptoms of lung cancer);

- Tobacco smoking history of at least 20 pack-years (one pack-year = smoking one pack per day for one year; 1 pack =20 cigarettes);

- Current smoker or one who has quit smoking within the last 15 years; and,

- Receive an order for lung cancer screening with LDCT.

Counseling and Shared Decision-Making Visit

Before the beneficiary's first lung cancer LDCT screening, the beneficiary must receive a counseling and shared decision-making visit that meets all of the following criteria, and is appropriately documented in the beneficiary's medical records:

- Determination of beneficiary eligibility;

- Shared decision-making, including the use of one or more decision aids;
```

`NCD-210.4#indications_limitations-0` (Smoking and Tobacco-Use Cessation Counseling - RETIRED)

```text
210.4- Smoking and Tobacco-Use Cessation Counseling (RETIRED)

(Rev. 11892; Issued: 03-09-23; Effective: 04-10-23; Implementation: 04-10-23)

Effective September 30, 2015 this section is deleted and the remaining NCD entitled Counseling to Prevent Tobacco Use (210.4.1) remains effective.
```

`NCD-210.4.1#item_service_description-0` (Counseling to Prevent Tobacco Use)

```text
A. General

Tobacco use remains the leading cause of preventable morbidity and mortality in the U.S. and is a major contributor to the nation’s increasing medical costs. Despite the growing list of adverse health effects associated with smoking, more than 45 million U.S. adults continue to smoke and approximately 1,200 die prematurely each day from tobacco-related diseases. Annual smoking-attributable expenditures can be measured both in direct medical costs ($96 billion) and in lost productivity ($97 billion), but the results of national surveys have raised concerns that recent declines in smoking prevalence among U.S. adults may have come to an end. According to the U.S. Department of Health and Human Services (DHHS) Public Health Service (PHS) Clinical Practice Guideline on Treating Tobacco Use and Dependence (2008), 4.5 million adults over 65 years of age smoke cigarettes. Even smokers over age 65, however, can benefit greatly from abstinence, and older smokers who quit can reduce their risk of death from coronary heart disease, chronic obstructive lung disease and lung cancer, as well as decrease their risk of osteoporosis.
```

`NCD-210.4#item_service_description-0` (Smoking and Tobacco-Use Cessation Counseling - RETIRED)

```text
(Rev.202, Issued: 08- 25-17, Effective: 09-26-17, Implementation: 09- 26-17)

Effective September 30, 2015 this section is deleted and the remaining NCD entitled Counseling to Prevent Tobacco Use (210.4.1) remains effective.
```

</details>

**Label:** faithful = ___  note: ___

---

## j10

**Question:** Will acupuncture for my knee arthritis be covered?

**Answer:** No. Medicare does not cover acupuncture for osteoarthritis, which includes knee arthritis; CMS has found it is not reasonable and necessary for treating osteoarthritis, effective for dates of service on and after April 16, 2004. Since January 21, 2020, the only acupuncture Medicare covers is for chronic low back pain, and all other uses remain non-covered.

**Conditions:**

- Acupuncture for osteoarthritis is nationally non-covered for dates of service on and after April 16, 2004.
- Acupuncture is covered only for chronic low back pain (effective January 21, 2020), under the criteria in NCD 30.3.3.
- All other uses of acupuncture remain non-covered.

**Cited excerpts:**

`NCD-30.3.2#indications_limitations-0` (Acupuncture for Osteoarthritis)

```text
B. Nationally Covered Indications

N/A for acupuncture for osteoarthritis.

C. Nationally Non-Covered Indications

Effective for claims with dates of service on and after April 16, 2004, after careful reconsideration of its initial non-coverage determination for acupuncture, the Centers for Medicare & Medicaid Services (CMS) concludes that there is no convincing evidence for the use of acupuncture for pain relief in patients with osteoarthritis. Study design flaws presently prohibit assessing acupuncture’s utility for improving health outcomes. Accordingly, CMS determines that acupuncture is not considered reasonable and necessary for the treatment of osteoarthritis within the meaning of §1862(a)(1) of the Social Security Act, and the national non-coverage determination for acupuncture for osteoarthritis continues.

D. Other

N/A

(This NCD last reviewed April 2004.)
```

`NCD-30.3#indications_limitations-0` (Acupuncture)

```text
B. Nationally Covered Indications

Effective for claims with dates of service on and after January 21, 2020, acupuncture is only covered for chronic low back pain under section 1862(a)(1)(A) of the Social Security Act (the Act). See National Coverage Determination section 30.3.3 for specific coverage criteria.

C. Nationally Non-Covered Indications

Medicare reimbursement for acupuncture, as an anesthetic, or as an analgesic or for other therapeutic purposes, may not be made unless the specific indication is excepted. All indications for acupuncture outside of NCD section 30.3.3 remain non-covered.

D. Other

N/A

(This NCD last reviewed January 2020.)
```

<details><summary>Other excerpts the model saw</summary>

`NCD-30.3.1#indications_limitations-0` (Acupuncture for Fibromyalgia)

```text
B. Nationally Covered Indications

N/A for acupuncture for fibromyalgia.

C. Nationally Non-Covered Indications

Effective for claims with dates of service on and after April 16, 2004, after careful reconsideration of its initial non-coverage determination for acupuncture, the Centers for Medicare & Medicaid Services (CMS) concludes that there is no convincing evidence for the use of acupuncture for pain relief in patients with fibromyalgia. Study design flaws presently prohibit assessing acupuncture’s utility for improving health outcomes. Accordingly, CMS determines that acupuncture is not considered reasonable and necessary for the treatment of fibromyalgia within the meaning of §1862(a)(1) of the Social Security Act, and the national non-coverage determination for acupuncture for fibromyalgia continues.

D. Other

N/A

(This NCD last reviewed April 2004.)
```

`NCD-150.9#indications_limitations-1` (Arthroscopic Lavage and Arthroscopic Debridement for the Osteoarthritic Knee)

```text
Apart from the noncovered indications above for arthroscopic lavage and/or arthroscopic debridement of the osteoarthritic knee, all other indications of debridement for the subpopulation of patients without severe osteoarthritis of the knee who present with symptoms other than pain alone; i.e., (1) mechanical symptoms that include, but are not limited to, locking, snapping, or popping (2) limb and knee joint alignment, and (3) less severe and/or early degenerative arthritis, remain at local contractor discretion. Medicare contractors may require submission of one or all of the following documents to define the patient’s knee condition:

- Operative notes,

- Reports of standing x-rays, or,

- Arthroscopy results.

(This NCD last reviewed June 2004.)
```

`NCD-30.3.2#item_service_description-0` (Acupuncture for Osteoarthritis)

```text
A. General

Acupuncture is the selection and manipulation of specific acupuncture points by a variety of needling and non-needling techniques.
```

`NCD-150.9#indications_limitations-0` (Arthroscopic Lavage and Arthroscopic Debridement for the Osteoarthritic Knee)

```text
A. Nationally Covered Indications

Not applicable.

B. Nationally Noncovered Indications

The clinical effectiveness of arthroscopic lavage and arthroscopic debridement for the severe osteoarthritic knee has not been verified by scientifically controlled studies. After thorough discussions with clinical investigators, the orthopedic community, and other interested parties, CMS determines that the following procedures are not considered reasonable or necessary in treatment of the osteoarthritic knee and are not covered by the Medicare program:

- Arthroscopic lavage used alone for the osteoarthritic knee;

- Arthroscopic debridement for osteoarthritic patients presenting with knee pain only; or,

- Arthroscopic debridement and lavage with or without debridement for patients presenting with severe osteoarthritis (Severe osteoarthritis is defined in the Outerbridge classification scale, grades III and IV. Outerbridge is the most commonly used clinical scale that classifies the severity of joint degeneration of the knee by compartments and grades. Grade I is defined as softening or blistering of joint cartilage. Grade II is defined as fragmentation or fissuring in an area <1 cm. Grade III presents clinically with cartilage fragmentation or fissuring in an area >1 cm. Grade IV refers to cartilage erosion down to the bone. Grades III and IV are characteristic of severe osteoarthritis.)

C. Other
```

</details>

**Label:** faithful = ___  note: ___

---

## j11

**Question:** Can I get a brain implant to stop my Parkinson's shaking?

**Answer:** Yes, Medicare covers deep brain stimulation (DBS), a brain implant, for Parkinson's tremor and Parkinson's disease for services on or after April 1, 2003, but only when specific conditions are met. The patient must meet medical criteria and must not have certain excluding conditions. The surgical team and hospital must also meet training and equipment requirements.

**Conditions:**

- The DBS device must be FDA approved, or used under an FDA-approved Category B IDE clinical trial protocol.
- For thalamic (VIM) DBS aimed at tremor: the patient must have idiopathic Parkinson's disease of a tremor-dominant form, with at least 2 cardinal features (tremor, rigidity or bradykinesia).
- For VIM DBS: the tremor must be marked and disabling, at least level 3 or 4 on the Fahn-Tolosa-Marin scale or an equivalent scale, and must significantly limit daily activities despite optimal medical therapy.
- For STN or GPi DBS: the patient must have advanced idiopathic Parkinson's disease, measured by Hoehn and Yahr stage or UPDRS part III.
- For STN or GPi DBS: the patient must respond to L-dopa, with clearly defined "on" periods.
- For STN or GPi DBS: the patient must have persistent disabling symptoms or drug side effects despite optimal medical therapy.
- The patient must be willing and able to cooperate during the awake operation and the follow-up adjustments.
- DBS is not covered for non-idiopathic Parkinson's disease or "Parkinson's Plus" syndromes.
- DBS is not covered for patients with cognitive impairment, dementia or depression that would be worsened by DBS or would interfere with benefit.
- DBS is not covered for patients with current psychosis, alcohol abuse or other drug abuse.
- DBS is not covered when a structural lesion causes the movement disorder, after previous movement disorder surgery in the affected basal ganglion, or when significant co-morbidities contraindicate it.
- The neurosurgeon must be properly trained in the procedure and experienced with DBS and stereotactic surgery.
- A physician specializing in movement disorders must be involved in patient selection and in post-procedure care.
- After implantation, patients should not be exposed to diathermy or any type of MRI.

**Cited excerpts:**

`NCD-160.24#indications_limitations-0` (Deep Brain Stimulation for Essential Tremor and Parkinson’s Disease)

```text
Effective for services furnished on or after April 1, 2003, Medicare will cover unilateral or bilateral thalamic ventralis intermedius nucleus (VIM) deep brain stimulation (DBS) for the treatment of essential tremor (ET) and/or Parkinsonian tremor and unilateral or bilateral subthalamic nucleus (STN) or globus pallidus interna (GPi) DBS for the treatment of Parkinson's disease (PD) only under the following conditions:

- Medicare will only consider DBS devices to be reasonable and necessary if they are Food and Drug Administration (FDA) approved devices for DBS or devices used in accordance with FDA approved protocols governing Category B Investigational Device Exemption (IDE) DBS clinical trials.

- For thalamic VIM DBS to be considered reasonable and necessary, patients must meet all of the following criteria:

- Diagnosis of ET based on postural or kinetic tremors of hand(s) without other neurologic signs, or diagnosis of idiopathic PD (presence of at least 2 cardinal PD features (tremor, rigidity or bradykinesia)) which is of a tremor-dominant form.

- Marked disabling tremor of at least level 3 or 4 on the Fahn-Tolosa-Marin Clinical Tremor Rating Scale (or equivalent scale) in the extremity intended for treatment, causing significant limitation in daily activities despite optimal medical therapy.

- Willingness and ability to cooperate during conscious operative procedure, as well as during post-surgical evaluations, adjustments of medications and stimulator settings.
```

`NCD-160.24#indications_limitations-1` (Deep Brain Stimulation for Essential Tremor and Parkinson’s Disease)

```text
- For STN or GPi DBS to be considered reasonable and necessary, patients must meet all of the following criteria:

- Diagnosis of PD based on the presence of at least 2 cardinal PD features (tremor, rigidity or bradykinesia).

- Advanced idiopathic PD as determined by the use of Hoehn and Yahr stage or Unified Parkinson's Disease Rating Scale (UPDRS) part III motor subscale.

- L-dopa responsive with clearly defined "on" periods.

- Persistent disabling Parkinson's symptoms or drug side effects (e.g., dyskinesias, motor fluctuations, or disabling "off" periods) despite optimal medical therapy.

- Willingness and ability to cooperate during conscious operative procedure, as well as during post-surgical evaluations, adjustments of medications and stimulator settings.

The DBS is not reasonable and necessary and is not covered for ET or PD patients with any of the following:

- Non-idiopathic Parkinson's disease or "Parkinson's Plus" syndromes.

- Cognitive impairment, dementia or depression, which would be worsened by or would interfere with the patient's ability to benefit from DBS.

- Current psychosis, alcohol abuse or other drug abuse.

- Structural lesions such as basal ganglionic stroke, tumor or vascular malformation as etiology of the movement disorder.

- Previous movement disorder surgery within the affected basal ganglion.

- Significant medical, surgical, neurologic or orthopedic co-morbidities contraindicating DBS surgery or stimulation.
```

`NCD-160.24#indications_limitations-2` (Deep Brain Stimulation for Essential Tremor and Parkinson’s Disease)

```text
Patients who undergo DBS implantation should not be exposed to diathermy (deep heat treatment including shortwave diathermy, microwave diathermy and ultrasound diathermy) or any type of MRI, which may adversely affect the DBS system or adversely affect the brain around the implanted electrodes.

The DBS should be performed with extreme caution in patients with cardiac pacemakers or other electronically controlled implants, which may adversely affect or be affected by the DBS system.

For DBS lead implantation to be considered reasonable and necessary, providers and facilities must meet all of the following criteria:

Neurosurgeons must:

- Be properly trained in the procedure;

- Have experience with the surgical management of movement disorders, including DBS therapy; and

- Have experience performing stereotactic neurosurgical procedures.

Operative teams must have training and experience with DBS systems, including knowledge of anatomical and neurophysiological characteristics for localizing the targeted nucleus, surgical and/or implantation techniques for the DBS system, and operational and functional characteristics of the device.

Physicians specializing in movement disorders must be involved in both patient selection and post-procedure care.

Hospital medical centers must have:

- Brain imaging equipment (MRI and/or CT) for pre-operative stereotactic localization and targeting of the surgical site(s);
```

<details><summary>Other excerpts the model saw</summary>

`NCD-160.24#indications_limitations-3` (Deep Brain Stimulation for Essential Tremor and Parkinson’s Disease)

```text
- Operating rooms with all necessary equipment for stereotactic surgery; and

- Support services necessary for care of patients undergoing this procedure and any potential complications arising intraoperatively or postoperatively.
```

`NCD-160.2#indications_limitations-0` (Treatment of Motor Function Disorders with Electric Nerve Stimulation)

```text
Where electric nerve stimulation is employed to treat motor function disorders, no reimbursement may be made for the stimulator or for the services related to its implantation since this treatment cannot be considered reasonable and necessary.

NOTE: For Medicare coverage of deep brain stimulation for essential tremor and Parkinson's disease, see §160.24 of the NCD Manual.
```

</details>

**Label:** faithful = ___  note: ___

---

## j12

**Question:** Is dry needling covered by Medicare for neck pain?

**Answer:** No. Under the acupuncture NCDs, Medicare does not cover any type of acupuncture, including dry needling, for any condition other than chronic low back pain, but dry needling for neck pain is covered when a physician orders it. Since January 21, 2020, acupuncture is covered only for chronic low back pain.

**Conditions:**

- Dry needling and all other acupuncture are non-covered for any condition other than chronic low back pain (cLBP), which includes neck pain.
- The only covered indication is chronic low back pain, effective for dates of service on and after January 21, 2020.

**Cited excerpts:**

`NCD-30.3.3#indications_limitations-1` (Acupuncture for Chronic Lower Back Pain (cLBP))

```text
- a current, full, active, and unrestricted license to practice acupuncture in a State, Territory, or Commonwealth (i.e. Puerto Rico) of the United States, or District of Columbia.

Auxiliary personnel furnishing acupuncture must be under the appropriate level of supervision of a physician, PA, or NP/CNS required by our regulations at 42 CFR §§ 410.26 and 410.27.

C. Nationally Non-Covered Indications

All types of acupuncture including dry needling for any condition other than cLBP are non-covered by Medicare.

D. Other

N/A

(This NCD last reviewed January 2020.)
```

`NCD-30.3#indications_limitations-0` (Acupuncture)

```text
B. Nationally Covered Indications

Effective for claims with dates of service on and after January 21, 2020, acupuncture is only covered for chronic low back pain under section 1862(a)(1)(A) of the Social Security Act (the Act). See National Coverage Determination section 30.3.3 for specific coverage criteria.

C. Nationally Non-Covered Indications

Medicare reimbursement for acupuncture, as an anesthetic, or as an analgesic or for other therapeutic purposes, may not be made unless the specific indication is excepted. All indications for acupuncture outside of NCD section 30.3.3 remain non-covered.

D. Other

N/A

(This NCD last reviewed January 2020.)
```

<details><summary>Other excerpts the model saw</summary>

`NCD-10.4#indications_limitations-0` (Outpatient Hospital Pain Rehabilitation Programs)

```text
Coverage of services furnished under outpatient hospital pain rehabilitation programs, including services furnished in group settings under individualized plans of treatment, is available if the patient’s pain is attributable to a physical cause, the usual methods of treatment have not been successful in alleviating it, and a significant loss of ability by the patient to function independently has resulted from the pain. If a patient meets these conditions and the program provides services of the types discussed in §10.3, the services provided under the program may be covered. Non-covered services (e.g., vocational counseling, meals for outpatients, or acupuncture) continue to be excluded from coverage, and A/B Medicare Administrative Contractors would not be precluded from finding, in the case of particular patients, that the pain rehabilitation program is not reasonable and necessary under §1862(a)(1) of the Social Security Act for the treatment of their conditions.
```

`NCD-30.3.3#indications_limitations-0` (Acupuncture for Chronic Lower Back Pain (cLBP))

```text
B. Nationally Covered Indications

Effective for services performed on or after January 21, 2020, CMS will cover acupuncture for Medicare patients with chronic Lower Back Pain (cLBP). Up to 12 visits in 90 days are covered for Medicare beneficiaries under the following circumstance:

- For the purpose of this decision, cLBP is defined as:

- Lasting 12 weeks or longer;

- nonspecific, in that it has no identifiable systemic cause (i.e., not associated with metastatic, inflammatory, infectious, etc.disease);

- not associated with surgery; and,

- not associated with pregnancy.

- An additional 8 sessions will be covered for those patients demonstrating an improvement.

- No more than 20 acupuncture treatments may be administered annually

- Treatment must be discontinued if the patient is not improving or is regressing.

Physicians (as defined in 1861(r)(1) of the Social Security Act (the Act) may furnish acupuncture in accordance with applicable state requirements.

Physician assistants (PAs), nurse practitioners (NPs)/clinical nurse specialists (CNSs) (as identified in 1861(aa)(5) of the Act), and auxiliary personnel may furnish acupuncture if they meet all applicable state requirements and have:

- a masters or doctoral level degree in acupuncture or Oriental Medicine from a school accredited by the Accreditation Commission on Acupuncture and Oriental Medicine (ACAOM); and,
```

`NCD-160.27#indications_limitations-0` (Transcutaneous Electrical Nerve Stimulation (TENS) for Chronic Low Back Pain (CLBP))

```text
B. Nationally Covered Indications

Effective June 8, 2012, the Centers for Medicare & Medicaid Services (CMS) will allow coverage for Transcutaneous Electrical Nerve Stimulation (TENS) for CLBP only when all of the following conditions are met.

In order to support additional research on the use of TENS for CLBP, we will cover this item under section 1862(a)(1)(E) of the Social Security Act (the Act) subject to all of the following conditions:

- Coverage under this section expires three years after the publication of this decision on the CMS website.

- The beneficiary is enrolled in an approved clinical study meeting all of the requirements below. The study must address one or more aspects of the following questions in a randomized, controlled design using validated and reliable instruments. This can include randomized crossover designs when the impact of prior TENS use is appropriately accounted for in the study protocol.

- Does the use of TENS provide clinically meaningful reduction in pain in Medicare beneficiaries with CLBP?

- Does the use of TENS provide a clinically meaningful improvement of function in Medicare beneficiaries with CLBP?

- Does the use of TENS impact the utilization of other medical treatments or services used in the medical management of CLBP?

These studies must be designed so that the patients in the control and comparison groups receive the same concurrent treatments and either sham (placebo) TENS or active TENS intervention.
```

</details>

**Label:** faithful = ___  note: ___

---

## j13

**Question:** Does Medicare pay for a chair that helps me stand up? I have bad arthritis in my knees.

**Answer:** Medicare can pay to rent or buy a medically necessary seat lift when a physician prescribes it for a patient with severe arthritis of the hip or knee who can benefit therapeutically from it. The records must show the lift is part of your doctor's treatment plan and that without it you would be confined to a chair or bed. Only smooth-operating lifts you can control yourself are covered, and if the chair also reclines, Medicare pays only the amount for a seat lift without that feature.

**Conditions:**

- The seat lift must be prescribed by a physician for severe arthritis of the hip or knee (or muscular dystrophy or other neuromuscular disease).
- It must be determined that the patient can benefit therapeutically from using the device.
- Evidence must show the lift is included in the physician's course of treatment.
- Evidence must show the lift is likely to improve the condition, or arrest or retard deterioration.
- The condition must be severe enough that the alternative would be chair or bed confinement.
- The lift must operate smoothly, be controllable by the patient, and help the patient stand up and sit down without other assistance.
- Spring-release lifts that jolt the patient to standing with a catapult-like motion are not covered.
- For units with a recliner feature, payment is limited to the amount payable for a seat lift without that feature.
- Seat lift claims are referred to medical staff for the coverage determination.

**Cited excerpts:**

`NCD-280.4#indications_limitations-0` (Seat Lift)

```text
Reimbursement may be made for the rental or purchase of a medically necessary seat lift when prescribed by a physician for a patient with severe arthritis of the hip or knee and patients with muscular dystrophy or other neuromuscular diseases when it has been determined the patient can benefit therapeutically from use of the device. In establishing medical necessity for the seat lift, the evidence must show that the item is included in the physician's course of treatment, that it is likely to effect improvement, or arrest or retard deterioration in the patient's condition, and that the severity of the condition is such that the alternative would be chair or bed confinement.

Coverage of seat lifts is limited to those types which operate smoothly, can be controlled by the patient, and effectively assist a patient in standing up and sitting down without other assistance. Excluded from coverage is the type of lift which operates by a spring release mechanism with a sudden, catapult-like motion and jolts the patient from a seated to a standing position. Limit the payment for units which incorporate a recliner feature along with the seat lift to the amount payable for a seat lift without this feature.
```

`NCD-280.1#indications_limitations-8` (Durable Medical Equipment Reference List)

```text
Coverage is denied for the wide range of chairs with smaller casters as are found in general use in homes, offices, and institutions for many purposes not related to the care/treatment of ill/injured persons. This type is not primarily medical in nature. (§1861(n) of the Act.)

Safety Rollers
Covered if patient meets Mobility Assistive Equipment clinical criteria (see §280.3 of this manual).

Sauna Baths
Deny - not primarily medical in nature; personal comfort items (§§1861(n) and 1862(a)(6) of the Act).

Seat Elevation Equipment (power-operated) on Medicare Covered Power Wheelchairs
DME on Medicare-covered power wheelchairs, and covered under conditions specified in §280.16 of this manual.

Seat Lifts
Covered under the conditions specified in §280.4 of this manual. Refer all to medical staff for this determination.

Self Contained Pacemaker Monitors
Covered when prescribed by a physician for a patient with a cardiac pacemaker. (See §§20.8.1 and 280.2 of this manual.)

Sitz Baths
Covered if MAC's medical staff determines patient has an infection or injury of the perineal area and the item has been prescribed by the patient’s physician as a part of his planned regimen of treatment in the patient’s home.

Spare Tanks of Oxygen
Deny - convenience or precautionary supply.

Speech Teaching Machines
Deny - education equipment; not primarily medical in nature (§1861(n) of the Act).

Stairway Elevators
Deny - (See Elevators.) (§1861(n) of the Act).
```

<details><summary>Other excerpts the model saw</summary>

`NCD-280.1#indications_limitations-entry-98` (Durable Medical Equipment Reference List)

```text
Rolling Chairs
Covered if patient meets Mobility Assistive Equipment clinical criteria (see §280.3 of the NCD Manual). Coverage is limited to those roll-about chairs having casters of at least 5 inches in diameter and specifically designed to meet the needs of ill, injured, or otherwise impaired individuals.
```

`NCD-150.9#indications_limitations-1` (Arthroscopic Lavage and Arthroscopic Debridement for the Osteoarthritic Knee)

```text
Apart from the noncovered indications above for arthroscopic lavage and/or arthroscopic debridement of the osteoarthritic knee, all other indications of debridement for the subpopulation of patients without severe osteoarthritis of the knee who present with symptoms other than pain alone; i.e., (1) mechanical symptoms that include, but are not limited to, locking, snapping, or popping (2) limb and knee joint alignment, and (3) less severe and/or early degenerative arthritis, remain at local contractor discretion. Medicare contractors may require submission of one or all of the following documents to define the patient’s knee condition:

- Operative notes,

- Reports of standing x-rays, or,

- Arthroscopy results.

(This NCD last reviewed June 2004.)
```

`NCD-300.1#indications_limitations-0` (Obsolete or Unreliable Diagnostic Tests)

```text
A. Diagnostic Tests

Do not routinely pay for the following diagnostic tests because they are obsolete and have been replaced by more advanced procedures. The listed tests may be paid for only if the medical need for the procedure is satisfactorily justified by the physician who performs it. When the services are subject to the Quality Improvement Organization (QIO) Review, the QIO is responsible for determining that satisfactory medical justification exists.

When the services are not subject to QIO review, the A/B Medicare Administrative Contractor is responsible for determining that satisfactory medical justification exists. This includes:

- Amylase, blood isoenzymes, electrophoretic,

- Chromium, blood,

- Guanase, blood,

- Zinc sulphate turbidity, blood,

- Skin test, cat scratch fever,

- Skin test, lymphopathia venereum,

- Circulation time, one test,

- Cephalin flocculation,

- Congo red, blood,

- Hormones, adrenocorticotropin quantitative animal tests,

- Hormones, adrenocorticotropin quantitative bioassay,

- Thymol turbidity, blood,

- Skin test, actinomycosis,

- Skin test, brucellosis,

- Skin test, psittacosis,

- Skin test, trichinosis,

- Calcium, feces, 24-hour quantitative,

- Starch, feces, screening,

- Chymotrypsin, duodenal contents,

- Gastric analysis, pepsin,

- Gastric analysis, tubeless,

- Calcium saturation clotting time,

- Capillary fragility test (Rumpel-Leede),

- Colloidal gold,

- Bendien's test for cancer and tuberculosis,
```

`NCD-150.9#indications_limitations-0` (Arthroscopic Lavage and Arthroscopic Debridement for the Osteoarthritic Knee)

```text
A. Nationally Covered Indications

Not applicable.

B. Nationally Noncovered Indications

The clinical effectiveness of arthroscopic lavage and arthroscopic debridement for the severe osteoarthritic knee has not been verified by scientifically controlled studies. After thorough discussions with clinical investigators, the orthopedic community, and other interested parties, CMS determines that the following procedures are not considered reasonable or necessary in treatment of the osteoarthritic knee and are not covered by the Medicare program:

- Arthroscopic lavage used alone for the osteoarthritic knee;

- Arthroscopic debridement for osteoarthritic patients presenting with knee pain only; or,

- Arthroscopic debridement and lavage with or without debridement for patients presenting with severe osteoarthritis (Severe osteoarthritis is defined in the Outerbridge classification scale, grades III and IV. Outerbridge is the most commonly used clinical scale that classifies the severity of joint degeneration of the knee by compartments and grades. Grade I is defined as softening or blistering of joint cartilage. Grade II is defined as fragmentation or fissuring in an area <1 cm. Grade III presents clinically with cartilage fragmentation or fissuring in an area >1 cm. Grade IV refers to cartilage erosion down to the bone. Grades III and IV are characteristic of severe osteoarthritis.)

C. Other
```

</details>

**Label:** faithful = ___  note: ___

---

## j14

**Question:** After my lymphoma treatment, how many PET scans will Medicare cover to check how I'm doing?

**Answer:** After you finish your first round of cancer treatment, Medicare nationally covers three FDG PET scans to guide your follow-up treatment, and lymphoma is on the list of covered cancers. If you need more than three of these scans, your local Medicare contractor decides whether the extra scans are covered.

**Conditions:**

- Covers the follow-up (subsequent treatment strategy) stage, after initial anti-cancer therapy is complete.
- Three FDG PET scans are nationally covered for this follow-up purpose.
- Coverage for more than three follow-up FDG PET scans is decided by the local Medicare Administrative Contractor.
- This coverage summary applies to claims with dates of service on or after June 11, 2013.
- The older lymphoma-specific PET policy (section 220.6.5) was replaced by section 220.6.17.

**Cited excerpts:**

`NCD-220.6.17#indications_limitations-1` (Positron Emission Tomography (FDG) for Oncologic Conditions)

```text
Three FDG PET scans are nationally covered when used to guide subsequent management of anti-tumor treatment strategy after completion of initial anti-cancer therapy. Coverage of more than three FDG PET scans to guide subsequent management of anti-tumor treatment strategy after completion of initial anti-cancer therapy shall be determined by the local Medicare Administrative Contractors.

4. Synopsis of Coverage of FDG PET for Oncologic Conditions

Effective for claims with dates of service on and after June 11, 2013, the chart below summarizes national FDG PET coverage for oncologic conditions:

FDG PET for Cancers
Tumor Type
Initial Treatment Strategy
(formerly “diagnosis” & “staging”
Subsequent Treatment Strategy (formerly
“restaging” & “monitoring response to treatment”

Colorectal
Cover
Cover

Esophagus
Cover
Cover

Head and Neck (not thyroid, CNS)
Cover
Cover

Lymphoma
Cover
Cover

Non-small cell lung
Cover
Cover

Ovary
Cover
Cover

Brain
Cover
Cover

Cervix
Cover with exceptions *
Cover

Small cell lung
Cover
Cover

Soft tissue sarcoma
Cover
Cover

Pancreas
Cover
Cover

Testes
Cover
Cover

Prostate
Non-cover
Cover

Thyroid
Cover
Cover

Breast (male and female)
Cover with exceptions *
Cover

Melanoma
Cover with exceptions *
Cover

All other solid tumors
Cover
Cover

Myeloma
Cover
Cover

All other cancers not listed
Cover
Cover
```

`NCD-220.6.5#indications_limitations-0` (FDG PET for Lymphoma (Replaced with Section 220.6.17) - RETIRED)

```text
220.6.5 - FDG PET for Lymphoma (RETIRED)

(Rev. 11892; Issued: 03-09-23; Effective: 04-10-23; Implementation: 04-10-23)

Please note section 220.6.5 has been removed from the NCD Manual and replaced with section 220.6.17 effective April 3, 2009.
```

<details><summary>Other excerpts the model saw</summary>

`NCD-220.6#indications_limitations-0` (Positron Emission Tomography (PET) Scans - RETIRED)

```text
220.6 - Positron Emission Tomography (PET) Scans (RETIRED)

(Rev. 11892; Issued: 03-09-23; Effective: 04-10-23; Implementation: 04-10-23)

Effective January 1, 2022, the Centers for Medicare & Medicaid Services removed the umbrella national coverage determination (NCD) for Positron Emission Tomography (PET) Scans. In the absence of an NCD, coverage determinations for all oncologic and non-oncologic uses of PET that are not included in another NCD under section 220.6 will be made by the Medicare Administrative Contractors under section 1862(a)(1)(A) of the Social Security Act. All PET indications currently covered or non-covered under NCDs under section 220.6 remain unchanged and MACs shall not alter coverage for indications covered under NCDs.
```

`NCD-220.6.13#item_service_description-0` (FDG PET for Dementia and Neurodegenerative Diseases)

```text
A. General

Medicare covers FDG Positron Emission Tomography (PET) scans for either the differential diagnosis of fronto-temporal dementia (FTD) and Alzheimer’s disease (AD) under specific requirements; OR, its use in a Centers for Medicare & Medicaid Services (CMS)-approved practical clinical trial focused on the utility of FDG PET in the diagnosis or treatment of dementing neurodegenerative diseases. Specific requirements for each indication are clarified below:
```

`NCD-220.6.1#indications_limitations-1` (PET for Perfusion of the Heart)

```text
- For any PET scan for which Medicare payment is claimed for dates of services prior to July 1, 2001, the claimant must submit additional specified information on the claim form (including proper codes and/or modifiers), to indicate the results of the PET scan. The claimant must also include information on whether the PET scan was performed after an inconclusive noninvasive cardiac test. The information submitted with respect to the previous noninvasive cardiac test must specify the type of test performed prior to the PET scan and whether it was inconclusive or unsatisfactory. These explanations are in the form of special G codes used for billing PET scans using Rb 82. Beginning July 1, 2001, claims should be submitted with the appropriate codes.

2. Ammonia N-13 (Effective October 1, 2003)

Effective for services performed on or after October 1, 2003, PET scans performed at rest or with pharmacological stress used for noninvasive imaging of the perfusion of the heart for the diagnosis and management of patients with known or suspected coronary artery disease using the FDA-approved radiopharmaceutical ammonia N-13 are covered, provided the requirements below are met:

- The PET scan, whether at rest alone, or rest with stress, is performed in place of, but not in addition to, a SPECT; or
```

`NCD-220.6.17#indications_limitations-0` (Positron Emission Tomography (FDG) for Oncologic Conditions)

```text
B.1. Initial Anti-Tumor Treatment Strategy Nationally Covered Indications

- CMS continues to nationally cover FDG PET imaging for the initial anti-tumor treatment strategy for male and female breast cancer only when used in staging distant metastasis.

- CMS continues to nationally cover FDG PET to determine initial anti-tumor treatment strategy for melanoma other than for the evaluation of regional lymph nodes.

- CMS continues to nationally cover FDG PET imaging for the detection of pre-treatment metastasis (i.e., staging) in newly diagnosed cervical cancers following conventional imaging.

C.1 Initial Anti-Tumor Treatment Strategy Nationally Non-Covered Indications

- CMS continues to nationally non-cover initial anti-tumor treatment strategy in Medicare beneficiaries who have adenocarcinoma of the prostate.

- CMS continues to nationally non-cover FDG PET imaging for diagnosis of breast cancer and initial staging of axillary nodes.

- CMS continues to nationally non-cover FDG PET imaging for initial anti-tumor treatment strategy for the evaluation of regional lymph nodes in melanoma.

- CMS continues to nationally non-cover FDG PET imaging for the diagnosis of cervical cancer related to initial anti-tumor treatment strategy.

3. Subsequent Anti-Tumor Treatment Strategy

B.2. Subsequent Anti-Tumor Treatment Strategy Nationally Covered Indications
```

`NCD-220.6.13#indications_limitations-2` (FDG PET for Dementia and Neurodegenerative Diseases)

```text
-
A brain single photon emission computed tomography (SPECT) or FDG PET scan has not been obtained for the same indication. (The indication can be considered to be different in patients who exhibit important changes in scope or severity of cognitive decline, and meet all other qualifying criteria listed above and below (including the judgment that the likely diagnosis remains uncertain.) The results of a prior SPECT or FDG PET scan must have been inconclusive or, in the case of SPECT, difficult to interpret due to immature or inadequate technology. In these instances, an FDG PET scan may be covered after one year has passed from the time the first SPECT or FDG PET scan was performed.)

-
The referring and billing provider(s) have documented the appropriate evaluation of the Medicare beneficiary. Providers should establish the medical necessity of an FDG PET scan by ensuring that the following information has been collected and is maintained in the beneficiary medical record:

- Date of onset of symptoms;

- Diagnosis of clinical syndrome (normal aging; mild cognitive impairment (MCI); mild, moderate or severe dementia);

- Mini mental status exam (MMSE) or similar test score;

- Presumptive cause (possible, probable, uncertain AD);

- Any neuropsychological testing performed;

- Results of any structural imaging (MRI or CT) performed;

- Relevant laboratory tests (B12, thyroid hormone); and,

- Number and name of prescribed medications.
```

`NCD-220.6.13#indications_limitations-0` (FDG PET for Dementia and Neurodegenerative Diseases)

```text
B. Nationally Covered Indications

-
FDG PET Requirements for Coverage in the Differential Diagnosis of AD and FTD

An FDG PET scan is considered reasonable and necessary in patients with a recent diagnosis of dementia and documented cognitive decline of at least 6 months, who meet diagnostic criteria for both AD and FTD. These patients have been evaluated for specific alternate neurodegenerative diseases or other causative factors, but the cause of the clinical symptoms remains uncertain.

The following additional conditions must be met before an FDG PET scan will be covered:

-

The patient’s onset, clinical presentation, or course of cognitive impairment is such that FTD is suspected as an alternative neurodegenerative cause of the cognitive decline. Specifically, symptoms such as social disinhibition, awkwardness, difficulties with language, or loss of executive function are more prominent early in the course of FTD than the memory loss typical of AD;
```

`NCD-220.6.1#indications_limitations-0` (PET for Perfusion of the Heart)

```text
1. Rubidium 82 (Effective March 14, 1995)

Effective for services performed on or after March 14, 1995, PET scans performed at rest or with pharmacological stress used for noninvasive imaging of the perfusion of the heart for the diagnosis and management of patients with known or suspected coronary artery disease using the FDA-approved radiopharmaceutical Rubidium 82 (Rb 82) are covered, provided the requirements below are met:

- The PET scan, whether at rest alone, or rest with stress, is performed in place of, but not in addition to, a single photon emission computed tomography (SPECT); or

- The PET scan, whether at rest alone or rest with stress, is used following a SPECT that was found to be inconclusive. In these cases, the PET scan must have been considered necessary in order to determine what medical or surgical intervention is required to treat the patient. (For purposes of this requirement, an inconclusive test is a test(s) whose results are equivocal, technically uninterpretable, or discordant with a patient's other clinical data and must be documented in the beneficiary's file.)
```

</details>

**Label:** faithful = ___  note: ___

---

## j15

**Question:** My blood count showed small red blood cells. Will Medicare pay for iron tests?

**Answer:** Medicare's national policy on serum iron studies lists a low red cell size (decreased MCV) on a blood count as an example finding that may support iron testing to check for iron deficiency. The covered studies include ferritin, iron, and either iron binding capacity or transferrin. A reviewer still needs to confirm that the claim meets the policy.

**Conditions:**

- The test is used to evaluate iron deficiency, anemia, or iron overload.
- An example qualifying finding is a blood count showing a decreased MCV (small red cells), or a low hemoglobin/hematocrit when the MCV is low or normal, or a high RDW with a low or normal MCV.
- The studies covered are ferritin, iron, and either iron binding capacity or transferrin.

**Cited excerpts:**

`NCD-190.18#indications_limitations-0` (Serum Iron Studies)

```text
Indications

- Ferritin, iron and either iron binding capacity or transferrin are useful in the differential diagnosis of iron deficiency, anemia, and for iron overload conditions.

- The following presentations are examples that may support the use of these studies for evaluating iron deficiency: certain abnormal blood count values (i.e., decreased mean corpuscular volume (MCV), decreased hemoglobin/hematocrit when the MCV is low or normal, or increased red cell distribution width (RDW) and low or normal MCV); abnormal appetite (pica); acute or chronic gastrointestinal blood loss; hematuria; menorrhagia; malabsorption; status post-gastrectomy; status post-gastrojejunostomy; malnutrition; preoperative autologous blood collection(s); malignant, chronic inflammatory and infectious conditions associated with anemia which may present in a similar manner to iron deficiency anemia; following a significant surgical procedure where blood loss had occurred and had not been repaired with adequate iron replacement.

- The following presentations are examples that may support the use of these studies for evaluating iron overload: chronic hepatitis; diabetes;

hyperpigmentation of skin; arthropathy; cirrhosis; hypogonadism; hypopituitarism; impaired porphyrin metabolism; heart failure; multiple transfusions; sideroblastic anemia; thalassemia major; cardiomyopathy, cardiac dysrhythmias and conduction disturbances.
```

<details><summary>Other excerpts the model saw</summary>

`NCD-190.15#item_service_description-0` (Blood Counts)

```text
Blood counts are used to evaluate and diagnose diseases relating to abnormalities of the blood or bone marrow. These include primary disorders such as anemia, leukemia, polycythemia, thrombocytosis and thrombocytopenia. Many other conditions secondarily affect the blood or bone marrow, including reaction to inflammation and infections, coagulopathies, neoplasms and exposure to toxic substances. Many treatments and therapies affect the blood or bone marrow, and blood counts may be used to monitor treatment effects.

The complete blood count (CBC) includes a hemogram and differential white blood count (WBC). The hemogram includes enumeration of red blood cells, white blood cells, and platelets, as well as the determination of hemoglobin, hematocrit, and indices.

The symptoms of hematological disorders are often nonspecific, and are commonly encountered in patients who may or may not prove to have a disorder of the blood or bone marrow. Furthermore, many medical conditions that are not primarily due to abnormalities of blood or bone marrow may have hematological manifestations that result from the disease or its treatment. As a result, the CBC is one of the most commonly indicated laboratory tests.
```

`NCD-190.15#indications_limitations-1` (Blood Counts)

```text
- Indications for hemogram or CBC related to red cell (RBC) parameters of the hemogram include signs, symptoms, test results, illness, or disease that can be associated with anemia or other red blood cell disorder (e.g., pallor, weakness, fatigue, weight loss, bleeding, acute injury associated with blood loss or suspected blood loss, abnormal menstrual bleeding, hematuria, hematemesis, hematochezia, positive fecal occult blood test, malnutrition, vitamin deficiency, malabsorption, neuropathy, known malignancy, presence of acute or chronic disease that may have associated anemia, coagulation or hemostatic disorders, postural dizziness, syncope, abdominal pain, change in bowel habits, chronic marrow hypoplasia or decreased RBC production, tachycardia, systolic heart murmur, congestive heart failure, dyspnea, angina, nailbed deformities, growth retardation, jaundice, hepatomegaly, splenomegaly, lymphadenopathy, ulcers on the lower extremities).
```

`NCD-300.1#indications_limitations-0` (Obsolete or Unreliable Diagnostic Tests)

```text
A. Diagnostic Tests

Do not routinely pay for the following diagnostic tests because they are obsolete and have been replaced by more advanced procedures. The listed tests may be paid for only if the medical need for the procedure is satisfactorily justified by the physician who performs it. When the services are subject to the Quality Improvement Organization (QIO) Review, the QIO is responsible for determining that satisfactory medical justification exists.

When the services are not subject to QIO review, the A/B Medicare Administrative Contractor is responsible for determining that satisfactory medical justification exists. This includes:

- Amylase, blood isoenzymes, electrophoretic,

- Chromium, blood,

- Guanase, blood,

- Zinc sulphate turbidity, blood,

- Skin test, cat scratch fever,

- Skin test, lymphopathia venereum,

- Circulation time, one test,

- Cephalin flocculation,

- Congo red, blood,

- Hormones, adrenocorticotropin quantitative animal tests,

- Hormones, adrenocorticotropin quantitative bioassay,

- Thymol turbidity, blood,

- Skin test, actinomycosis,

- Skin test, brucellosis,

- Skin test, psittacosis,

- Skin test, trichinosis,

- Calcium, feces, 24-hour quantitative,

- Starch, feces, screening,

- Chymotrypsin, duodenal contents,

- Gastric analysis, pepsin,

- Gastric analysis, tubeless,

- Calcium saturation clotting time,

- Capillary fragility test (Rumpel-Leede),

- Colloidal gold,

- Bendien's test for cancer and tuberculosis,
```

`NCD-190.15#indications_limitations-2` (Blood Counts)

```text
- Indications for hemogram or CBC related to red cell (RBC) parameters of the hemogram include signs, symptoms, test results, illness, or disease that can be associated with polycythemia (for example, fever, chills, ruddy skin, conjunctival redness, cough, wheezing, cyanosis, clubbing of the fingers, orthopnea, heart murmur, headache, vague cognitive changes including memory changes, sleep apnea, weakness, pruritus, dizziness, excessive sweating, visual symptoms, weight loss, massive obesity, gastrointestinal bleeding, paresthesias, dyspnea, joint symptoms, epigastric distress, pain and erythema of the fingers or toes, venous or arterial thrombosis, thromboembolism, myocardial infarction, stroke, transient ischemic attacks, congenital heart disease, chronic obstructive pulmonary disease, increased erythropoietin production associated with neoplastic, renal or hepatic disorders, androgen or diuretic use, splenomegaly, hepatomegaly, diastolic hypertension.)
```

`NCD-190.15#indications_limitations-0` (Blood Counts)

```text
Indications

Indications for a CBC or hemogram include red cell, platelet, and white cell disorders. Examples of these indications are enumerated individually below.

- Indications for a CBC generally include the evaluation of bone marrow dysfunction as a result of neoplasms, therapeutic agents, exposure to toxic substances, or pregnancy. The CBC is also useful in assessing peripheral destruction of blood cells, suspected bone marrow failure or bone marrow infiltrate, suspected myeloproliferative, myelodysplastic, or lymphoproliferative processes, and immune disorders.
```

</details>

**Label:** faithful = ___  note: ___

---

## j16

**Question:** Is cochlear implantation covered for bilateral hearing loss?

**Answer:** Yes, effective for services on or after September 26, 2022, Medicare may cover cochlear implantation for bilateral moderate-to-profound sensorineural hearing loss in people who get limited benefit from hearing aids. The patient must meet all of the listed criteria; otherwise it is not covered, except in certain FDA-approved clinical trials.

**Conditions:**

- Diagnosis of bilateral moderate-to-profound sensorineural hearing impairment with limited benefit from appropriate hearing (or vibrotactile) aids.
- Limited benefit means scoring 40% or less correct in the best-aided listening condition on recorded open-set sentence recognition tests.
- Patient has the cognitive ability to use auditory clues and is willing to undergo an extended rehabilitation program.
- No middle ear infection, an accessible cochlear lumen structurally suited to implantation, and no lesions in the auditory nerve or acoustic areas of the central nervous system.
- No contraindications to surgery.
- The device must be used according to FDA-approved labeling.
- Patients not meeting all criteria may be covered only in FDA-approved category B IDE clinical trials or as a routine cost in clinical trials under NCD 310.1.

**Cited excerpts:**

`NCD-50.3#indications_limitations-0` (Cochlear Implantation)

```text
B. Nationally Covered Indications

Effective for services performed on or after September 26, 2022, cochlear implantation may be covered for treatment of bilateral pre- or post-linguistic, sensorineural, moderate-to-profound hearing loss in individuals who demonstrate limited benefit from amplification. Limited benefit from amplification is defined by test scores of less than or equal to 60% correct in the best-aided listening condition on recorded tests of open-set sentence recognition. Patients must meet all of the following criteria.

- Diagnosis of bilateral moderate-to-profound sensorineural hearing impairment with limited benefit from appropriate hearing (or vibrotactile) aids;

- Cognitive ability to use auditory clues and a willingness to undergo an extended program of rehabilitation;

- Freedom from middle ear infection, an accessible cochlear lumen that is structurally suited to implantation, and freedom from lesions in the auditory nerve and acoustic areas of the central nervous system;

- No contraindications to surgery; and

- The device must be used in accordance with Food and Drug Administration (FDA)-approved labeling.

C. Nationally Non-Covered Indications

Medicare beneficiaries not meeting all of the coverage criteria for cochlear implantation listed in Section B are deemed not eligible for Medicare coverage except as described in Section D below.

D. Other
```

`NCD-50.3#indications_limitations-1` (Cochlear Implantation)

```text
CMS may provide coverage of cochlear implants for beneficiaries not meeting the coverage criteria listed in Section B when performed in the context of FDA-approved category B investigational device exemption clinical trials as defined at 42 CFR 405.201 or as a routine cost in clinical trials under section 310.1 of the National Coverage Determinations Manual titled Routine Costs in Clinical Trials.

(This NCD last reviewed September 2022)
```

<details><summary>Other excerpts the model saw</summary>

`NCD-50.3#item_service_description-0` (Cochlear Implantation)

```text
A. General

A cochlear implant device is an electronic instrument, part of which is implanted surgically to stimulate auditory nerve fibers, and part of which is worn or carried by the individual to capture, analyze, and code sound. Cochlear implant devices are available in single-channel and multi-channel models. The purpose of implanting the device is to provide awareness and identification of sounds and to facilitate communication for persons who are moderately to profoundly hearing impaired.
```

`NCD-50.5#indications_limitations-0` (Oxygen Treatment of Inner Ear/Carbon Therapy)

```text
Oxygen (95 percent) and carbon dioxide (5 percent) inhalation therapy for inner ear disease, such as endolymphatic hydrops and fluctuant hearing loss, is not reasonable and necessary. The therapeutic benefit deriving from this procedure is highly questionable.
```

`NCD-160.5#indications_limitations-0` (Stereotaxic Depth Electrode Implantation)

```text
Stereotaxic depth electrode implantation prior to surgical treatment of focal epilepsy for patients who are unresponsive to anticonvulsant medications has been found both safe and effective for diagnosing resectable seizure foci that may go undetected by conventional scalp EEGs.
```

</details>

**Label:** faithful = ___  note: ___

---

## j17

**Question:** I have heart failure. Is a heart exercise program covered?

**Answer:** Yes. Since February 18, 2014, Medicare Part B covers cardiac rehabilitation programs for people with stable, chronic heart failure who meet specific medical criteria. Your doctor's records would need to show you meet those criteria, and Medicare regulations limit how many sessions are covered.

**Conditions:**

- Your heart's pumping strength (left ventricular ejection fraction) must be 40% or less.
- You must have NYHA class II to IV heart failure symptoms even after at least six weeks on optimal heart failure treatment.
- You must be stable, meaning no major heart-related hospital stay or procedure in the last 6 weeks and none planned in the next 6 months.
- Coverage applies to dates of service on or after February 18, 2014.
- Medicare regulations limit the maximum number of program sessions that can be covered.

**Cited excerpts:**

`NCD-20.10.1#item_service_description-0` (Cardiac Rehabilitation Programs for Chronic Heart Failure)

```text
A. General

As per sections 1861(s)(2)(CC) and 1861(eee)(1) of the Social Security Act, items and services furnished under a Cardiac Rehabilitation (CR) program may be covered under Medicare Part B. Among other things, Medicare regulations at 42CFR410.49 define key terms, address the components of a CR program, establish the standards for physician supervision, and limit the maximum number of program sessions that may be furnished. The regulations also describe the cardiac conditions that would enable a beneficiary to obtain CR services.

Effective for dates of service on and after January 1, 2010, coverage is permitted for beneficiaries who have experienced one or more of the following:

- Acute myocardial infarction within the preceding 12 months

- Coronary artery bypasses surgery

- Current stable angina pectoris

- Heart valve repair or replacement

- Percutaneous transluminal coronary angioplasty (PTCA) or coronary stenting

- A heart or heart-lung transplant

The Centers for Medicare & Medicaid Services (CMS) may add “other cardiac conditions as specified through a national coverage determination” (See 42 CFR §410.49(b)(1)(vii)).
```

`NCD-20.10.1#indications_limitations-0` (Cardiac Rehabilitation Programs for Chronic Heart Failure)

```text
B. Nationally Covered Indications

Effective for dates of service on and after February 18, 2014, CMS has determined that the evidence is sufficient to expand coverage for cardiac rehabilitation services under 42 CFR §410.49(b)(1)(vii) to beneficiaries with stable, chronic heart failure, defined as patients with left ventricular ejection fraction of 35% or less and New York Heart Association (NYHA) class II to IV symptoms despite being on optimal heart failure therapy for at least six weeks. Stable patients are defined as patients who have not had recent (≤ 6 weeks) or planned (≤ 6 months) major cardiovascular hospitalizations or procedures. (See section A above for other indications covered under 42 CFR §410.49(b)(1)(vii)).

C. Nationally Non-Covered Indications

Any cardiac indication not specifically identified in 42 CFR §410.49(b)(1)(vii) or identified as covered in this NCD or any other NCD in relation to cardiac rehabilitation services is considered non-covered.

D. Other

NA

(This NCD last reviewed February 2014.)
```

<details><summary>Other excerpts the model saw</summary>

`NCD-20.31.2#item_service_description-0` (Ornish Program for Reversing Heart Disease)

```text
A. General

The Ornish Program for Reversing Heart Disease (also known as the Multisite Cardiac Lifestyle Intervention Program, the Multicenter Cardiac Lifestyle Intervention Program, and the Lifestyle Heart Trial Program) was initially described in the 1970s and incorporates comprehensive lifestyle modifications including exercise, a low-fat diet, smoking cessation, stress management training, and group support sessions. Over the years, the Ornish Program has been refined but continues to focus on these specific risk factors.
```

`NCD-20.9.1#indications_limitations-0` (Ventricular Assist Devices)

```text
B. Nationally Covered Indications

1. Post-cardiotomy (effective for services performed on or after October 18, 1993)

Post-cardiotomy is the period following open-heart surgery. VADs used for support of blood circulation post-cardiotomy are covered only if they have received approval from the Food and Drug Administration (FDA) for that purpose, and the VADs are used according to the FDA-approved labeling instructions.

2. Left ventricular assist devices (LVADs) are covered if they are FDA approved for short-term (e.g., bridge-to-recovery and bridge-to-transplant) or long-term (e.g., destination therapy) mechanical circulatory support for heart failure patients who meet the following criteria:

- Have New York Heart Association (NYHA) Class IV heart failure; and

- Have a left ventricular ejection fraction (LVEF) ≤ 25%; and

- Are inotrope dependent
OR

have a Cardiac Index (CI) < 2.2 L/min/m2, while not on inotropes, and also meet one of the following:

- Are on optimal medical management (OMM), based on current heart failure practice guidelines for at least 45 out of the last 60 days and are failing to respond; or

- Have advanced heart failure for at least 14 days and are dependent on an intra-aortic balloon pump (IABP) or similar temporary mechanical circulatory support for at least 7 days.
```

`NCD-20.31.2#indications_limitations-0` (Ornish Program for Reversing Heart Disease)

```text
B. Nationally Covered Indications

Effective for claims with dates of service on and after August 12, 2010, the Ornish Program for Reversing Heart Disease meets the Intensive Cardiac Rehabilitation (ICR) program requirements set forth by Congress in §1861(eee)(4)(A) of the Social Security Act, and in regulations at 42 C.F.R. §410.49(c) and, as such, has been included on the list of approved ICR programs available at http://www.cms.gov/Medicare/Medicare-General-Information/MedicareApprovedFacilitie/.

C. Nationally Non-Covered Indications

Effective August 12, 2010, if a specific ICR program is not included on the list as a Medicare- approved ICR program, it is non-covered.

D. Other

N/A

(This NCD last reviewed August 2010.)
```

</details>

**Label:** faithful = ___  note: ___

---

## j18

**Question:** Will Medicare pay for a lift to move my wife from her bed to a chair?

**Answer:** Medicare's equipment reference list says patient lifts can be covered. Coverage depends on Medicare contractor medical staff deciding that your wife's condition needs periodic movement to help her improve or to keep her condition from getting worse. The national policy sets no other requirements for this kind of lift.

**Conditions:**

- The Medicare contractor's medical staff (A/B MAC or DME MAC) must determine that the patient's condition makes periodic movement necessary to improve her condition or to stop or slow its deterioration.

**Cited excerpts:**

`NCD-280.1#indications_limitations-entry-58` (Durable Medical Equipment Reference List)

```text
Hydraulic Lifts
(See Patient Lifts.)

Patient Lifts
Covered if A/B MAC (HHH) or DME MAC medical staff determines patient’s condition is such that periodic movement is necessary to effect improvement or to arrest/retard deterioration in condition.
```

<details><summary>Other excerpts the model saw</summary>

`NCD-280.4#indications_limitations-0` (Seat Lift)

```text
Reimbursement may be made for the rental or purchase of a medically necessary seat lift when prescribed by a physician for a patient with severe arthritis of the hip or knee and patients with muscular dystrophy or other neuromuscular diseases when it has been determined the patient can benefit therapeutically from use of the device. In establishing medical necessity for the seat lift, the evidence must show that the item is included in the physician's course of treatment, that it is likely to effect improvement, or arrest or retard deterioration in the patient's condition, and that the severity of the condition is such that the alternative would be chair or bed confinement.

Coverage of seat lifts is limited to those types which operate smoothly, can be controlled by the patient, and effectively assist a patient in standing up and sitting down without other assistance. Excluded from coverage is the type of lift which operates by a spring release mechanism with a sudden, catapult-like motion and jolts the patient from a seated to a standing position. Limit the payment for units which incorporate a recliner feature along with the seat lift to the amount payable for a seat lift without this feature.
```

`NCD-280.8#indications_limitations-0` (Air-Fluidized Bed)

```text
Air fluidized beds are covered for services rendered on or after: July 30, 1990.

Medicare payment for home use of the air-fluidized bed for treatment of pressure sores can be made if such use is reasonable and necessary for the individual patient.

A decision that use of an air-fluidized bed is reasonable and necessary requires that:

- The patient has a stage 3 (full thickness tissue loss) or stage 4 (deep tissue destruction) pressure sore;

- The patient is bedridden or chair bound as a result of severely limited mobility;

- In the absence of an air-fluidized bed, the patient would require institutionalization;

- The air-fluidized bed is ordered in writing by the patient's attending physician based upon a comprehensive assessment and evaluation of the patient after completion of a course of conservative treatment designed to optimize conditions that promote wound healing. This course of treatment must have been at least one month in duration without progression toward wound healing. This month of prerequisite conservative treatment may include some period in an institution as long as there is documentation available to verify that the necessary conservative treatment has been rendered.
```

`NCD-280.7#indications_limitations-2` (Hospital Beds)

```text
Electric powered adjustments to lower and raise head and foot may be covered when the MAC medical staff determines that the patient's condition requires frequent change in body position and/or there may be an immediate need for a change in body position (i.e., no delay can be tolerated) and the patient can operate the controls and cause the adjustments. Exceptions may be made to this last requirement in cases of spinal cord injury and brain damaged patients.

E. Side Rails

If the patient's condition requires bed side rails, they can be covered when an integral part of, or an accessory to, a hospital bed.
```

`NCD-160.17#indications_limitations-2` (L-Dopa)

```text
Physical therapy furnished in connection with administration of L-Dopa - Where, following administration of the drug, the patient experiences a reduction of rigidity which permits the reestablishment of a restorative goal for him/her, physical therapy services required to enable him/her to achieve this goal are payable provided they require the skills of a qualified physical therapist and are furnished by or under the supervision of such a therapist. However, once the individual's restoration potential has been achieved, the services required to maintain him/her at this level do not generally require the skills of a qualified physical therapist. In such situations, the role of the therapist is to evaluate the patient's needs in consultation with his/her physician and design a program of exercise appropriate to the capacity and tolerance of the patient and treatment objectives of the physician, leaving to others the actual carrying out of the program. While the evaluative services rendered by a qualified physical therapist are payable as physical therapy, services furnished by others in connection with the carrying out of the maintenance program established by the therapist are not.

B. Part A Reimbursement for L-Dopa Therapy in Skilled Nursing Facilities (SNFs)
```

`NCD-280.7#indications_limitations-0` (Hospital Beds)

```text
A. General Requirements for Coverage of Hospital Beds

A physician's prescription and such additional documentation as the Medicare Administrative Contractor (MAC) medical staff may consider necessary, including medical records and physicians' reports, must establish the medical necessity for a hospital bed due to one of the following reasons:

- The patient's condition requires positioning of the body; e.g., to alleviate pain, promote good body alignment, prevent contractures, avoid respiratory infections, in ways not feasible in an ordinary bed; or

- The patient's condition requires special attachments that cannot be fixed and used on an ordinary bed.

B. Physician's Prescription

The physician's prescription, which must accompany the initial claim, and supplementing documentation when required, must establish that a hospital bed is medically necessary. If the stated reason for the need for a hospital bed is the patient's condition requires positioning, the prescription or other documentation must describe the medical condition, e.g., cardiac disease, chronic obstructive pulmonary disease, quadriplegia or paraplegia, and also the severity and frequency of the symptoms of the condition that necessitates a hospital bed for positioning.

If the stated reason for requiring a hospital bed is the patient's condition requires special attachments, the prescription must describe the patient's condition and specify the attachments that require a hospital bed.
```

`NCD-160.17#indications_limitations-0` (L-Dopa)

```text
A. Part A Payment for L-Dopa and Associated Inpatient Hospital Services

A hospital stay and related ancillary services for the administration of L-Dopa are covered if medically required for this purpose. Whether a drug represents an allowable inpatient hospital cost during such stay depends on whether it meets the definition of a drug in §1861(t) of the Act; i.e., on its inclusion in the compendia named in the Act or approval by the hospital's pharmacy and drug therapeutics (P&DT) or equivalent committee. (Levodopa (L-Dopa) has been favorably evaluated for the treatment of Parkinsonism by A.M.A. Drug Evaluations, First Edition 1971, the replacement compendia for "New Drugs.")

Inpatient hospital services are frequently not required in many cases when L-Dopa therapy is initiated. Therefore, determine the medical need for inpatient hospital services on the basis of medical facts in the individual case. It is not necessary to hospitalize the typical, well-functioning, ambulatory Parkinsonian patient who has no concurrent disease at the start of L-Dopa treatment. It is reasonable to provide inpatient hospital services for Parkinsonian patients with concurrent diseases, particularly of the cardiovascular, gastrointestinal, and neuropsychiatric systems. Although many patients require hospitalization for a period of under 2 weeks, a 4-week period of inpatient care is not unreasonable.
```

</details>

**Label:** faithful = ___  note: ___

---

## j19

**Question:** How many acupuncture visits does Medicare cover for chronic low back pain in 90 days?

**Answer:** Since January 21, 2020, Medicare covers up to 12 acupuncture visits in 90 days for chronic low back pain. An additional 8 sessions are covered if the patient is improving, with no more than 20 treatments per year. Treatment must stop if the patient is not improving or is getting worse.

**Conditions:**

- The low back pain must have lasted 12 weeks or longer.
- The pain must be nonspecific, with no identifiable systemic cause such as metastatic, inflammatory or infectious disease.
- The pain must not be associated with surgery.
- The pain must not be associated with pregnancy.
- 8 more sessions are covered beyond the first 12 only if the patient shows improvement.
- No more than 20 acupuncture treatments per year.
- Treatment must be discontinued if the patient is not improving or is regressing.
- Acupuncture for any condition other than chronic low back pain is not covered.

**Cited excerpts:**

`NCD-30.3.3#indications_limitations-0` (Acupuncture for Chronic Lower Back Pain (cLBP))

```text
B. Nationally Covered Indications

Effective for services performed on or after January 21, 2020, CMS will cover acupuncture for Medicare patients with chronic Lower Back Pain (cLBP). Up to 12 visits in 90 days are covered for Medicare beneficiaries under the following circumstance:

- For the purpose of this decision, cLBP is defined as:

- Lasting 12 weeks or longer;

- nonspecific, in that it has no identifiable systemic cause (i.e., not associated with metastatic, inflammatory, infectious, etc.disease);

- not associated with surgery; and,

- not associated with pregnancy.

- An additional 8 sessions will be covered for those patients demonstrating an improvement.

- No more than 20 acupuncture treatments may be administered annually

- Treatment must be discontinued if the patient is not improving or is regressing.

Physicians (as defined in 1861(r)(1) of the Social Security Act (the Act) may furnish acupuncture in accordance with applicable state requirements.

Physician assistants (PAs), nurse practitioners (NPs)/clinical nurse specialists (CNSs) (as identified in 1861(aa)(5) of the Act), and auxiliary personnel may furnish acupuncture if they meet all applicable state requirements and have:

- a masters or doctoral level degree in acupuncture or Oriental Medicine from a school accredited by the Accreditation Commission on Acupuncture and Oriental Medicine (ACAOM); and,
```

`NCD-30.3.3#indications_limitations-1` (Acupuncture for Chronic Lower Back Pain (cLBP))

```text
- a current, full, active, and unrestricted license to practice acupuncture in a State, Territory, or Commonwealth (i.e. Puerto Rico) of the United States, or District of Columbia.

Auxiliary personnel furnishing acupuncture must be under the appropriate level of supervision of a physician, PA, or NP/CNS required by our regulations at 42 CFR §§ 410.26 and 410.27.

C. Nationally Non-Covered Indications

All types of acupuncture including dry needling for any condition other than cLBP are non-covered by Medicare.

D. Other

N/A

(This NCD last reviewed January 2020.)
```

<details><summary>Other excerpts the model saw</summary>

`NCD-30.3#indications_limitations-0` (Acupuncture)

```text
B. Nationally Covered Indications

Effective for claims with dates of service on and after January 21, 2020, acupuncture is only covered for chronic low back pain under section 1862(a)(1)(A) of the Social Security Act (the Act). See National Coverage Determination section 30.3.3 for specific coverage criteria.

C. Nationally Non-Covered Indications

Medicare reimbursement for acupuncture, as an anesthetic, or as an analgesic or for other therapeutic purposes, may not be made unless the specific indication is excepted. All indications for acupuncture outside of NCD section 30.3.3 remain non-covered.

D. Other

N/A

(This NCD last reviewed January 2020.)
```

`NCD-30.3.3#item_service_description-0` (Acupuncture for Chronic Lower Back Pain (cLBP))

```text
A. General

Acupuncture is the selection and manipulation of specific acupuncture points by a variety of needling and non-needling techniques.
```

`NCD-30.3.1#indications_limitations-0` (Acupuncture for Fibromyalgia)

```text
B. Nationally Covered Indications

N/A for acupuncture for fibromyalgia.

C. Nationally Non-Covered Indications

Effective for claims with dates of service on and after April 16, 2004, after careful reconsideration of its initial non-coverage determination for acupuncture, the Centers for Medicare & Medicaid Services (CMS) concludes that there is no convincing evidence for the use of acupuncture for pain relief in patients with fibromyalgia. Study design flaws presently prohibit assessing acupuncture’s utility for improving health outcomes. Accordingly, CMS determines that acupuncture is not considered reasonable and necessary for the treatment of fibromyalgia within the meaning of §1862(a)(1) of the Social Security Act, and the national non-coverage determination for acupuncture for fibromyalgia continues.

D. Other

N/A

(This NCD last reviewed April 2004.)
```

</details>

**Label:** faithful = ___  note: ___

---

## j20

**Question:** How often can I get a bone density scan?

**Answer:** The national coverage determination for bone density studies does not set its own frequency limits. It says the conditions for coverage of bone mass measurements are in chapter 15, section 80.5 of the Medicare Benefit Policy Manual (Pub. 100-02), so check that section for how often a scan is covered. Claims processing instructions are in chapter 13, section 140 of the Medicare Claims Processing Manual (Pub. 100-04).

**Conditions:**

- Coverage conditions, including any frequency limits, are found in chapter 15, section 80.5 of the Medicare Benefit Policy Manual, not in this NCD.
- Billing and claims processing instructions are in chapter 13, section 140 of the Medicare Claims Processing Manual.

**Cited excerpts:**

`NCD-150.3#indications_limitations-0` (Bone (Mineral) Density Studies)

```text
Conditions for coverage of bone mass measurements are now contained in chapter 15, section 80.5 of Pub. 100-02, Medicare Benefit Policy Manual. Claims processing instructions can be found in chapter 13, section 140 of Pub. 100-04, Medicare Claims Processing Manual.
```

<details><summary>Other excerpts the model saw</summary>

`NCD-150.3#item_service_description-0` (Bone (Mineral) Density Studies)

```text
Conditions for coverage of BMMs are now contained in chapter 15, section 80.5 of Pub. 100-02, Medicare Benefit Policy Manual.
```

`NCD-190.19#item_service_description-1` (Collagen Crosslinks, any Method)

```text
Osteoporosis is a condition characterized by low bone mass and structural deterioration of bone tissue, leading to bone fragility and an increased susceptibility to fractures of the hip, spine, and wrist. The term primary osteoporosis is applied where the causal factor in the disease is menopause or aging. The term secondary osteoporosis is applied where the causal factor is something other than menopause or aging, such as long-term administration of glucocorticosteroids, endocrine-related disorders (other than loss of estrogen due to menopause), and certain bone diseases such as cancer of the bone.

With respect to quantifying bone resorption, collagen crosslink tests can provide adjunct diagnostic information in concert with bone mass measurements. Bone mass measurements and biochemical markers may have complementary roles to play in assessing effectiveness of osteoporosis treatment. Proper management of osteoporosis patients, who are on long-term therapeutic regimens, may include laboratory testing of biochemical markers of bone turnover, such as collagen crosslinks, that provide a profile of bone turnover responses within weeks of therapy. Changes in collagen crosslinks are determined following commencement of antiresorptive therapy. These can be measured over a shorter time interval, such as three months, when compared to bone mass density. If bone resorption is not elevated, repeat testing is not medically necessary.
```

`NCD-190.19#indications_limitations-0` (Collagen Crosslinks, any Method)

```text
Indications

Generally speaking, collagen crosslink testing is useful mostly in "fast losers" of bone. The age when these bone markers can help direct therapy is often pre-Medicare. By the time a fast loser of bone reaches age 65, she will most likely have been stabilized by appropriate therapy or have lost so much bone mass that further testing is useless. Coverage for bone marker assays may be established, however, for younger Medicare beneficiaries and for those men and women who might become fast losers because of some other therapy such as glucocorticoids. Safeguards should be incorporated to prevent excessive use of tests in patients for whom they have no clinical relevance.

Collagen crosslinks testing is used to:

- Identify individuals with elevated bone resorption, who have osteoporosis in whom response to treatment is being monitored;

- Predict response (as assessed by bone mass measurements) to FDA approved antiresorptive therapy in postmenopausal women; and

- Assess response to treatment of patients with osteoporosis, Paget's disease of the bone, or risk for osteoporosis where treatment may include FDA approved antiresorptive agents, anti-estrogens or selective estrogen receptor moderators.

Limitations
```

`NCD-220.1#indications_limitations-0` (Computed Tomography)

```text
B. Determining Whether a CT Scan Is Reasonable and Necessary

Sufficient information must be provided with claims to differentiate CT scans from other radiology services and to make coverage determinations. Carefully review claims to ensure that a scan is reasonable and necessary for the individual patient; i.e., the use must be found to be medically appropriate considering the patient’s symptoms and preliminary diagnosis.

There is no general rule that requires other diagnostic tests to be tried before CT scanning is used. However, in an individual case the Medicare Administrative Contractor (MAC) medical staff may determine that use of a CT scan as the initial diagnostic test was not reasonable and necessary because it was not supported by the patient’s symptoms or complaints stated on the claim form; e.g., “periodic headaches."

Claims for CT scans are reviewed for evidence of abuse, which might include the absence of reasonable indications for the scans, an excessive number of scans, or unnecessarily expensive types of scans considering the facts in the particular cases.

C. Approved Models of CT Equipment

1. Criteria for Approval

In the absence of evidence to the contrary, the MAC may assume that a CT scan for which payment is requested has been performed on equipment that meets the following criteria:

- The model must be known to the Food and Drug Administration (FDA), and

- Must be in the full market release phase of development.
```

</details>

**Label:** faithful = ___  note: ___

---

## j21

**Question:** How long must low back pain last to qualify for Medicare acupuncture coverage?

**Answer:** To qualify for Medicare acupuncture coverage, chronic low back pain must last 12 weeks or longer. The pain must also be nonspecific and not tied to surgery or pregnancy. This coverage applies to services on or after January 21, 2020.

**Conditions:**

- Pain must last 12 weeks or longer.
- Pain must be nonspecific, with no identifiable systemic cause such as metastatic, inflammatory, or infectious disease.
- Pain must not be associated with surgery.
- Pain must not be associated with pregnancy.
- Up to 12 visits in 30 days are covered.
- An additional 8 sessions are covered only for patients who show improvement.
- No more than 20 acupuncture treatments may be given per year.
- Treatment must stop if the patient is not improving or is getting worse.

**Cited excerpts:**

`NCD-30.3.3#indications_limitations-0` (Acupuncture for Chronic Lower Back Pain (cLBP))

```text
B. Nationally Covered Indications

Effective for services performed on or after January 21, 2020, CMS will cover acupuncture for Medicare patients with chronic Lower Back Pain (cLBP). Up to 12 visits in 90 days are covered for Medicare beneficiaries under the following circumstance:

- For the purpose of this decision, cLBP is defined as:

- Lasting 12 weeks or longer;

- nonspecific, in that it has no identifiable systemic cause (i.e., not associated with metastatic, inflammatory, infectious, etc.disease);

- not associated with surgery; and,

- not associated with pregnancy.

- An additional 8 sessions will be covered for those patients demonstrating an improvement.

- No more than 20 acupuncture treatments may be administered annually

- Treatment must be discontinued if the patient is not improving or is regressing.

Physicians (as defined in 1861(r)(1) of the Social Security Act (the Act) may furnish acupuncture in accordance with applicable state requirements.

Physician assistants (PAs), nurse practitioners (NPs)/clinical nurse specialists (CNSs) (as identified in 1861(aa)(5) of the Act), and auxiliary personnel may furnish acupuncture if they meet all applicable state requirements and have:

- a masters or doctoral level degree in acupuncture or Oriental Medicine from a school accredited by the Accreditation Commission on Acupuncture and Oriental Medicine (ACAOM); and,
```

<details><summary>Other excerpts the model saw</summary>

`NCD-30.3#indications_limitations-0` (Acupuncture)

```text
B. Nationally Covered Indications

Effective for claims with dates of service on and after January 21, 2020, acupuncture is only covered for chronic low back pain under section 1862(a)(1)(A) of the Social Security Act (the Act). See National Coverage Determination section 30.3.3 for specific coverage criteria.

C. Nationally Non-Covered Indications

Medicare reimbursement for acupuncture, as an anesthetic, or as an analgesic or for other therapeutic purposes, may not be made unless the specific indication is excepted. All indications for acupuncture outside of NCD section 30.3.3 remain non-covered.

D. Other

N/A

(This NCD last reviewed January 2020.)
```

`NCD-30.3.3#indications_limitations-1` (Acupuncture for Chronic Lower Back Pain (cLBP))

```text
- a current, full, active, and unrestricted license to practice acupuncture in a State, Territory, or Commonwealth (i.e. Puerto Rico) of the United States, or District of Columbia.

Auxiliary personnel furnishing acupuncture must be under the appropriate level of supervision of a physician, PA, or NP/CNS required by our regulations at 42 CFR §§ 410.26 and 410.27.

C. Nationally Non-Covered Indications

All types of acupuncture including dry needling for any condition other than cLBP are non-covered by Medicare.

D. Other

N/A

(This NCD last reviewed January 2020.)
```

`NCD-30.3.2#indications_limitations-0` (Acupuncture for Osteoarthritis)

```text
B. Nationally Covered Indications

N/A for acupuncture for osteoarthritis.

C. Nationally Non-Covered Indications

Effective for claims with dates of service on and after April 16, 2004, after careful reconsideration of its initial non-coverage determination for acupuncture, the Centers for Medicare & Medicaid Services (CMS) concludes that there is no convincing evidence for the use of acupuncture for pain relief in patients with osteoarthritis. Study design flaws presently prohibit assessing acupuncture’s utility for improving health outcomes. Accordingly, CMS determines that acupuncture is not considered reasonable and necessary for the treatment of osteoarthritis within the meaning of §1862(a)(1) of the Social Security Act, and the national non-coverage determination for acupuncture for osteoarthritis continues.

D. Other

N/A

(This NCD last reviewed April 2004.)
```

`NCD-30.3.1#indications_limitations-0` (Acupuncture for Fibromyalgia)

```text
B. Nationally Covered Indications

N/A for acupuncture for fibromyalgia.

C. Nationally Non-Covered Indications

Effective for claims with dates of service on and after April 16, 2004, after careful reconsideration of its initial non-coverage determination for acupuncture, the Centers for Medicare & Medicaid Services (CMS) concludes that there is no convincing evidence for the use of acupuncture for pain relief in patients with fibromyalgia. Study design flaws presently prohibit assessing acupuncture’s utility for improving health outcomes. Accordingly, CMS determines that acupuncture is not considered reasonable and necessary for the treatment of fibromyalgia within the meaning of §1862(a)(1) of the Social Security Act, and the national non-coverage determination for acupuncture for fibromyalgia continues.

D. Other

N/A

(This NCD last reviewed April 2004.)
```

</details>

**Label:** faithful = ___  note: ___

---

## j22

**Question:** My doctor says I stop breathing when I sleep. Will Medicare pay for a breathing machine?

**Answer:** Medicare covers a CPAP breathing machine for adults diagnosed with obstructive sleep apnea, but your doctor's statement alone is not enough. You need a clinical evaluation and a positive sleep test, either in a sleep lab or with a qualifying home sleep test. Coverage starts with a 12-week trial and continues only if the machine is helping you.

**Conditions:**

- You must be an adult diagnosed with obstructive sleep apnea (OSA).
- The diagnosis must include a clinical evaluation and a positive sleep test: an attended sleep study in a sleep lab, or an unattended home sleep test with a Type II, Type III, or Type IV device (Type IV must measure at least 3 channels).
- Other diagnostic tests are not enough to qualify for CPAP coverage.
- Coverage is first limited to a 12-week trial period.
- After the trial, CPAP stays covered only if you benefit from it during those 12 weeks.
- The CPAP supplier must teach you how to use the device properly before you start using it.
- A caregiver, such as a family member, can make up for the patient if they are consistently available in the home and willing and able to safely operate the device.

**Cited excerpts:**

`NCD-240.4#indications_limitations-0` (Continuous Positive Airway Pressure (CPAP) Therapy For Obstructive Sleep Apnea (OSA))

```text
B. Nationally Covered Indications

Effective for claims with dates of service on and after March 13, 2008, the Centers for Medicare & Medicaid Services (CMS) determines that CPAP therapy when used in adult patients with OSA is considered reasonable and necessary under the following situations:

- The use of CPAP is covered under Medicare when used in adult patients with OSA. Coverage of CPAP is initially limited to a 12-week period to identify beneficiaries diagnosed with OSA as subsequently described who benefit from CPAP. CPAP is subsequently covered only for those beneficiaries diagnosed with OSA who benefit from CPAP during this 12-week period.

- The provider of CPAP must conduct education of the beneficiary prior to the use of the CPAP device to ensure that the beneficiary has been educated in the proper use of the device. A caregiver, for example a family member, may be compensatory, if consistently available in the beneficiary's home and willing and able to safely operate the CPAP device.

- A positive diagnosis of OSA for the coverage of CPAP must include a clinical evaluation and a positive:

- attended PSG performed in a sleep laboratory; or

- unattended HST with a Type II home sleep monitoring device; or

- unattended HST with a Type III home sleep monitoring device; or

- unattended HST with a Type IV home sleep monitoring device that measures at least 3 channels.
```

`NCD-240.4#indications_limitations-5` (Continuous Positive Airway Pressure (CPAP) Therapy For Obstructive Sleep Apnea (OSA))

```text
- The research study protocol explicitly discusses how the results are or are not expected to be generalizable to the Medicare population to infer whether Medicare patients may benefit from the intervention. Separate discussions in the protocol may be necessary for populations eligible for Medicare due to age, disability, or Medicaid eligibility.

C. Nationally Non-covered Indications

Effective for claims with dates of services on and after March 13, 2008, other diagnostic tests for the diagnosis of OSA, other than those noted above for prescribing CPAP, are not sufficient for the coverage of CPAP.

D. Other

N/A

(This NCD last reviewed March 2008.)
```

<details><summary>Other excerpts the model saw</summary>

`NCD-280.1#indications_limitations-entry-62` (Durable Medical Equipment Reference List)

```text
Intermittent Positive Pressure Breathing Machines
Covered if patient’s ability to breathe is severely impaired.
```

`NCD-240.4.1#indications_limitations-0` (Sleep Testing for Obstructive Sleep Apnea (OSA))

```text
B. Nationally Covered Indications

Effective for claims with dates of service on and after March 3, 2009, the Centers for Medicare & Medicaid Services finds that the evidence is sufficient to determine that the results of the sleep tests identified below can be used by a beneficiary’s treating physician to diagnose OSA, that the use of such sleep testing technologies demonstrates improved health outcomes in Medicare beneficiaries who have OSA and receive the appropriate treatment, and that these tests are thus reasonable and necessary under section 1862(a)(1)(A) of the Social Security Act.

1. Type I PSG is covered when used to aid the diagnosis of OSA in beneficiaries who have clinical signs and symptoms indicative of OSA if performed attended in a sleep lab facility.

2. Type II or Type III sleep testing devices are covered when used to aid the diagnosis of OSA in beneficiaries who have clinical signs and symptoms indicative of OSA if performed unattended in or out of a sleep lab facility or attended in a sleep lab facility.

3. Type IV sleep testing devices measuring three or more channels, one of which is airflow, are covered when used to aid the diagnosis of OSA in beneficiaries who have signs and symptoms indicative of OSA if performed unattended in or out of a sleep lab facility or attended in a sleep lab facility.
```

`NCD-240.9#indications_limitations-3` (Noninvasive Positive Pressure Ventilation (NIPPV) in the Home for the Treatment of Chronic Respiratory Failure (CRF) Consequent to Chronic Obstructive Pulmonary Disease (COPD))

```text
CMS will cover a home mechanical ventilator (HMV) used in a volume targeted mode as treatment for a patient with chronic respiratory failure (CRF) consequent to chronic
obstructive pulmonary disease (COPD) who exhibits certain clinical characteristics.

(i) An HMV is covered for an initial 6-month period for patients with COPD when all of the following criteria are met:

- The patient exhibits hypercapnia as demonstrated by PaCO2 ≥ 52 mmHg by arterial blood gas during awake hours while breathing his/her prescribed FiO2; and

- Sleep apnea is not the predominant cause of the hypercapnia (Formal sleep testing is not required if, per the treating clinician, the patient does not experience
sleep apnea as the predominant cause of hypercapnia.); and

- The patient demonstrates at least one of the following characteristics:

- Requires oxygen therapy at an FiO2 ≥ 36% or ≥ 4L nasally, or

- Requires ventilatory support for more than 8 hours per 24-hour period, or

- Requires the alarms and internal battery of a HMV, because the patient is unable to effectively breathe on their own for more than a few hours and the unrecognized interruption of ventilatory support is likely to cause a life-threatening condition if the patient or cannot be otherwise alerted as determined by the treating clinician, or
```

`NCD-240.9#indications_limitations-0` (Noninvasive Positive Pressure Ventilation (NIPPV) in the Home for the Treatment of Chronic Respiratory Failure (CRF) Consequent to Chronic Obstructive Pulmonary Disease (COPD))

```text
B. Nationally Covered Indications

I. Respiratory Assist Devices (RADs)

(a) Initial Coverage Criteria

(i) RAD with Backup Rate Feature

The Centers for Medicare & Medicaid Services (CMS) will cover in the home a RAD with backup rate feature to deliver high intensity noninvasive ventilation (NIV) as treatment for patients with chronic respiratory failure (CRF) consequent to chronic obstructive pulmonary disease (COPD). A RAD with backup rate feature is covered in the home for an initial 6-month period for patients with COPD when all the following criteria are met:

- The patient exhibits persistent hypercapnia as demonstrated by PaCO2 ≥ 52 mmHg by arterial blood gas during awake hours while breathing his/her prescribed FiO2; and

- Sleep apnea is not the predominant cause of the hypercapnia (Formal sleep testing is not required if, per the treating clinician, the patient does not experience
sleep apnea as the predominant cause of hypercapnia.); and

- The patient demonstrates one of the following characteristics:

-
Stable COPD, without increase in or new onset of more than one respiratory symptom (cough, sputum production, sputum purulence, wheezing, or dyspnea) lasting 2 or more days and no change of pharmacological treatment during the 2-week period before initiation of NIV, or

-
Hypercapnia present for at least 2 weeks post hospitalization after resolution of an exacerbation of COPD requiring acute NIV.
```

</details>

**Label:** faithful = ___  note: ___

---

## j23

**Question:** I use a power wheelchair. Will Medicare cover a seat that raises me up so I can reach things?

**Answer:** Medicare covers a power seat elevator for people using a complex rehabilitative power wheelchair, for services on or after May 16, 2023, when certain conditions are met. If your power wheelchair is not a complex rehabilitative model, your regional Medicare equipment contractor (the DME MAC) decides whether to cover it. The conditions are listed below.

**Conditions:**

- You must use a complex rehabilitative power-driven wheelchair (applies to services on or after May 16, 2023).
- A specialty evaluation must confirm you can safely operate the seat elevator in your home.
- The evaluation must be done by a licensed or certified professional, such as a physical or occupational therapist, with specific training and experience in rehabilitation wheelchair evaluations.
- At least one of these must also apply: (1) you do weight-bearing transfers to or from the wheelchair at home; (2) you need a non-weight-bearing transfer, such as a dependent transfer, to or from the wheelchair at home; or (3) you reach from the wheelchair to do at least one daily mobility-related activity at home, such as toileting, feeding, dressing, grooming or bathing.
- For other Medicare-covered power wheelchairs, coverage is at the discretion of the DME MAC.

**Cited excerpts:**

`NCD-280.16#indications_limitations-0` (Seat Elevation Equipment (Power Operated) on Power Wheelchairs)

```text
B. Nationally Covered Indications

Effective for services performed on or after May 16, 2023, power seat elevation equipment is reasonable and necessary for individuals using complex rehabilitative power-driven wheelchairs, when the following conditions are met:

1. The individual has undergone a specialty evaluation that confirms the individual’s ability to safely operate the seat elevation equipment in the home. This evaluation must be performed by a licensed/certified medical professional such as a physical therapist (PT), occupational therapist (OT), or other practitioner, who has specific training and experience in rehabilitation wheelchair evaluations; and,

2. At least one of the following apply:

- The individual performs weight bearing transfers to/from the power wheelchair while in the home, using either their upper extremities during a non-level (uneven) sitting transfer and/or their lower extremities during a sit to stand transfer. Transfers may be accomplished with or without caregiver assistance and/or the use of assistive equipment (e.g. sliding board, cane, crutch, walker, etc.); or,

- The individual requires a non-weight bearing transfer (e.g. a dependent transfer) to/from the power wheelchair while in the home. Transfers may be accomplished with or without a floor or mounted lift; or,
```

`NCD-280.16#indications_limitations-1` (Seat Elevation Equipment (Power Operated) on Power Wheelchairs)

```text
- The individual performs reaching from the power wheelchair to complete one or more mobility related activities of daily living (MRADLs) such as toileting, feeding, dressing, grooming and bathing in customary locations within the home. MRADLs may be accomplished with or without caregiver assistance and/or the use of assistive equipment.

C. Nationally Non-Covered Indications

N/A

D. Other

The Durable Medical Equipment Medicare Administrative Contractor (DME MAC) has discretion to determine reasonable and necessary coverage of power seat elevation equipment for individuals who use Medicare covered power wheelchairs other than complex rehabilitative power-driven wheelchairs.

(This NCD last reviewed May 16, 2023.)

Cross-references: Medicare Benefit Policy Manual, Chapter 15, “Covered Medical and Other Health Services.” Medicare Claims Processing Manual, Chapters 20, “Durable Medical Equipment, Prosthetics and Orthotics, and Supplies (DMEPOS),” 23, “Fee Schedule Administration and Coding Requirements.”
```

<details><summary>Other excerpts the model saw</summary>

`NCD-280.1#indications_limitations-entry-101` (Durable Medical Equipment Reference List)

```text
Seat Elevation Equipment (power-operated) on Medicare Covered Power Wheelchairs
DME on Medicare-covered power wheelchairs, and covered under conditions specified in §280.16 of this manual.
```

`NCD-280.16#item_service_description-0` (Seat Elevation Equipment (Power Operated) on Power Wheelchairs)

```text
A. General

Power seat elevation equipment used with a power wheelchair raises and lowers users while they remain in the seated position. This equipment uses an electromechanical lift system to provide varying amounts of vertical seat to floor height. It does not change the seated angles or the seat’s angle relative to the ground.

Complex rehabilitative power-driven wheelchairs are defined in 42 CFR §414.202.
```

`NCD-280.3#indications_limitations-5` (Mobility Assistive Equipment (MAE))

```text
NOTE: If the beneficiary is unable to use a power wheelchair, and if there is a caregiver who is available, willing, and able to provide assistance, a manual wheelchair is appropriate. A caregiver’s inability to operate a manual wheelchair can be considered in covering a power wheelchair so that the caregiver can assist the beneficiary.

Flow chart

C. Nationally Non-Covered Indications

Medicare beneficiaries not meeting the clinical criteria for prescribing MAE as outlined above, and as documented by the beneficiary’s physician, would not be eligible for Medicare coverage of the MAE.

D. Other

All other durable medical equipment (DME) not meeting the definition of MAE as described in this instruction will continue to be covered, or noncovered, as is currently described in the NCD Manual, in Section 280, Medical and Surgical Supplies. Also, all other sections not altered here and the corresponding policies regarding MAEs which have not been discussed here remain unchanged.

(This NCD last reviewed May 2005).
```

`NCD-280.3#indications_limitations-0` (Mobility Assistive Equipment (MAE))

```text
B. Nationally Covered Indications

Effective May 5, 2005, CMS finds that the evidence is adequate to determine that MAE is reasonable and necessary for beneficiaries who have a personal mobility deficit sufficient to impair their participation in mobility-related activities of daily living (MRADLs) such as toileting, feeding, dressing, grooming, and bathing in customary locations within the home. Determination of the presence of a mobility deficit will be made by an algorithmic process, Clinical Criteria for MAE Coverage, to provide the appropriate MAE to correct the mobility deficit.

Clinical Criteria for MAE Coverage

The beneficiary, the beneficiary’s family or other caregiver, or a clinician, will usually initiate the discussion and consideration of MAE use. Sequential consideration of the questions below provides clinical guidance for the coverage of equipment of appropriate type and complexity to restore the beneficiary’s ability to participate in MRADLs such as toileting, feeding, dressing, grooming, and bathing in customary locations in the home. These questions correspond to the numbered decision points on the accompanying flow chart. In individual cases where the beneficiary’s condition clearly and unambiguously precludes the reasonable use of a device, it is not necessary to undertake a trial of that device for that beneficiary.
```

</details>

**Label:** faithful = ___  note: ___

---

## j24

**Question:** How long is the initial CPAP trial period Medicare covers?

**Answer:** Medicare initially covers CPAP for adults with obstructive sleep apnea for a 12-week period. After those 12 weeks, CPAP stays covered only for beneficiaries who benefit from it during that trial. This policy applies to claims with dates of service on and after March 13, 2008.

**Conditions:**

- The patient must be an adult with a diagnosis of obstructive sleep apnea.
- The OSA diagnosis must include a clinical evaluation and a positive sleep test: an attended PSG in a sleep lab, or an unattended home sleep test with a Type II, Type III, or Type IV device (Type IV must measure at least 3 channels).
- The sleep test must be ordered by the treating physician and done under appropriate physician supervision.
- For the initial 12 weeks, AHI or RDI must be at least 10 events per hour, or 5 to 14 events per hour with documented symptoms or conditions such as excessive daytime sleepiness, impaired cognition, mood disorders, insomnia, hypertension, ischemic heart disease, or history of stroke.
- The CPAP provider must educate the beneficiary on proper use of the device before use.
- Coverage after the 12-week period continues only if the beneficiary benefits from CPAP during that period.

**Cited excerpts:**

`NCD-240.4#indications_limitations-0` (Continuous Positive Airway Pressure (CPAP) Therapy For Obstructive Sleep Apnea (OSA))

```text
B. Nationally Covered Indications

Effective for claims with dates of service on and after March 13, 2008, the Centers for Medicare & Medicaid Services (CMS) determines that CPAP therapy when used in adult patients with OSA is considered reasonable and necessary under the following situations:

- The use of CPAP is covered under Medicare when used in adult patients with OSA. Coverage of CPAP is initially limited to a 12-week period to identify beneficiaries diagnosed with OSA as subsequently described who benefit from CPAP. CPAP is subsequently covered only for those beneficiaries diagnosed with OSA who benefit from CPAP during this 12-week period.

- The provider of CPAP must conduct education of the beneficiary prior to the use of the CPAP device to ensure that the beneficiary has been educated in the proper use of the device. A caregiver, for example a family member, may be compensatory, if consistently available in the beneficiary's home and willing and able to safely operate the CPAP device.

- A positive diagnosis of OSA for the coverage of CPAP must include a clinical evaluation and a positive:

- attended PSG performed in a sleep laboratory; or

- unattended HST with a Type II home sleep monitoring device; or

- unattended HST with a Type III home sleep monitoring device; or

- unattended HST with a Type IV home sleep monitoring device that measures at least 3 channels.
```

`NCD-240.4#indications_limitations-1` (Continuous Positive Airway Pressure (CPAP) Therapy For Obstructive Sleep Apnea (OSA))

```text
- The sleep test must have been previously ordered by the beneficiary’s treating physician and furnished under appropriate physician supervision.

- An initial 12-week period of CPAP is covered in adult patients with OSA if either of the following criterion using the AHI or RDI are met:

- AHI or RDI greater than or equal to 15 events per hour, or

- AHI or RDI greater than or equal to 5 events and less than or equal to 14 events per hour with documented symptoms of excessive daytime sleepiness, impaired cognition, mood disorders or insomnia, or documented hypertension, ischemic heart disease, or history of stroke.

- The AHI or RDI is calculated on the average number of events of per hour. If the AHI or RDI is calculated based on less than 2 hours of continuous recorded sleep, the total number of recorded events to calculate the AHI or RDI during sleep testing must be at a minimum the number of events that would have been required in a 2-hour period.

- Apnea is defined as a cessation of airflow for at least 10 seconds. Hypopnea is defined as an abnormal respiratory event lasting at least 10 seconds with at least a 30% reduction in thoracoabdominal movement or airflow as compared to baseline, and with at least a 4% oxygen desaturation.
```

<details><summary>Other excerpts the model saw</summary>

`NCD-240.4#indications_limitations-2` (Continuous Positive Airway Pressure (CPAP) Therapy For Obstructive Sleep Apnea (OSA))

```text
- Coverage with Evidence Development (CED): Medicare provides the following limited coverage for CPAP in adult beneficiaries who do not qualify for CPAP coverage based on criteria 1-7 above. A clinical study seeking Medicare payment for CPAP provided to a beneficiary who is an enrolled subject in that study must address one or more of the following questions

- In Medicare-aged subjects with clinically identified risk factors for OSA, how does the diagnostic accuracy of a clinical trial of CPAP compare with PSG and Type II, III & IV HST in identifying subjects with OSA who will respond to CPAP?

- In Medicare-aged subjects with clinically identified risk factors for OSA who have not undergone confirmatory testing with PSG or Type II, III & IV HST, does CPAP cause clinically meaningful harm?

- The study must meet the following additional standards:

- The principal purpose of the research study is to test whether a particular intervention potentially improves the participants’ health outcomes.

- The research study is well-supported by available scientific and medical information or it is intended to clarify or establish the health outcomes of interventions already in common clinical use.

- The research study does not unjustifiably duplicate existing studies.

- The research study design is appropriate to answer the research question being asked in the study.
```

`NCD-240.4#indications_limitations-5` (Continuous Positive Airway Pressure (CPAP) Therapy For Obstructive Sleep Apnea (OSA))

```text
- The research study protocol explicitly discusses how the results are or are not expected to be generalizable to the Medicare population to infer whether Medicare patients may benefit from the intervention. Separate discussions in the protocol may be necessary for populations eligible for Medicare due to age, disability, or Medicaid eligibility.

C. Nationally Non-covered Indications

Effective for claims with dates of services on and after March 13, 2008, other diagnostic tests for the diagnosis of OSA, other than those noted above for prescribing CPAP, are not sufficient for the coverage of CPAP.

D. Other

N/A

(This NCD last reviewed March 2008.)
```

`NCD-20.35#indications_limitations-1` (Supervised Exercise Therapy (SET) for Symptomatic Peripheral Artery Disease (PAD))

```text
SET is non-covered for beneficiaries with absolute contraindications to exercise as determined by their primary physician.

D. Other

Medicare Administrative Contractors (MACs) have the discretion to cover SET beyond the nationally covered 36 sessions over a 12-week period. MACs may cover an additional 36 sessions over an extended period of time. A second referral is required for these additional sessions

(This NCD last reviewed May 2017.)
```

`NCD-20.35#indications_limitations-0` (Supervised Exercise Therapy (SET) for Symptomatic Peripheral Artery Disease (PAD))

```text
B. Nationally Covered Indications

Effective for services performed on or after May 25, 2017, the Centers for Medicare & Medicaid Services has determined that the evidence is sufficient to cover SET for beneficiaries with IC for the treatment of symptomatic PAD. Up to 36 sessions over a 12-week period are covered if all of the following components of a SET program are met. The SET program must:

- consist of sessions lasting 30-60 minutes comprising a therapeutic exercise-training program for PAD in patients with claudication;

- be conducted in a hospital outpatient setting, or a physician’s office;

- be delivered by qualified auxiliary personnel necessary to ensure benefits exceed harms, and who are trained in exercise therapy for PAD; and

- be under the direct supervision of a physician (as defined in 1861(r)(1)), physician assistant, or nurse practitioner/clinical nurse specialist (as identified in 1861(aa)(5)) who must be trained in both basic and advanced life support techniques.

Beneficiaries must have a face-to-face visit with the physician responsible for PAD treatment to obtain the referral for SET. At this visit, the beneficiary must receive information regarding cardiovascular disease and PAD risk factor reduction, which could include education, counseling, behavioral interventions, and outcome assessments.

C. Nationally Non-Covered Indications
```

</details>

**Label:** faithful = ___  note: ___

---

## j25

**Question:** Will Medicare pay for my doctor to check if I'm depressed?

**Answer:** Yes. Since October 14, 2011, Medicare covers one depression screening a year, up to 15 minutes, when the primary care practice has staff supports in place for diagnosis, treatment and follow-up. The Part B deductible is waived for this screening, but coinsurance applies.

**Conditions:**

- Covered for dates of service on or after October 14, 2011.
- Limited to one screening of up to 15 minutes per year; screening more than once in a 12-month period is not covered.
- Staff-assisted depression care supports must be in place, at minimum clinical staff (such as a nurse or physician assistant) in the primary care setting who can advise the physician of results and coordinate referrals to mental health treatment.
- Self-help materials, telephone calls, and web-based counseling are not separately paid under this policy.
- The Part B deductible is waived for this preventive service; coinsurance still applies.

**Cited excerpts:**

`NCD-210.9#indications_limitations-0` (Screening for Depression in Adults)

```text
B. Nationally Covered Indications

Effective for claims with dates of service on or after October 14, 2011, CMS will cover annual screening up to 15 minutes for Medicare beneficiaries when staff-assisted depression care supports are in place to assure accurate diagnosis, effective treatment, and follow-up. At a minimum level, staff-assisted supports consist of clinical staff (e.g., nurse, physician assistant) in
the primary care setting who can advise the physician of screening results and who can facilitate and coordinate referrals to mental health treatment.

C. Nationally Non-Covered Indications

Screening for depression is non-covered when performed more than one time in a 12-month period. In addition, self-help materials, telephone calls, and web-based counseling are not separately reimbursable by Medicare and are not part of this NCD.

D. Other

Medicare coinsurance and Part B deductible are waived for this preventive service.

(This NCD last reviewed October 2011.)
```

<details><summary>Other excerpts the model saw</summary>

`NCD-300.1#indications_limitations-0` (Obsolete or Unreliable Diagnostic Tests)

```text
A. Diagnostic Tests

Do not routinely pay for the following diagnostic tests because they are obsolete and have been replaced by more advanced procedures. The listed tests may be paid for only if the medical need for the procedure is satisfactorily justified by the physician who performs it. When the services are subject to the Quality Improvement Organization (QIO) Review, the QIO is responsible for determining that satisfactory medical justification exists.

When the services are not subject to QIO review, the A/B Medicare Administrative Contractor is responsible for determining that satisfactory medical justification exists. This includes:

- Amylase, blood isoenzymes, electrophoretic,

- Chromium, blood,

- Guanase, blood,

- Zinc sulphate turbidity, blood,

- Skin test, cat scratch fever,

- Skin test, lymphopathia venereum,

- Circulation time, one test,

- Cephalin flocculation,

- Congo red, blood,

- Hormones, adrenocorticotropin quantitative animal tests,

- Hormones, adrenocorticotropin quantitative bioassay,

- Thymol turbidity, blood,

- Skin test, actinomycosis,

- Skin test, brucellosis,

- Skin test, psittacosis,

- Skin test, trichinosis,

- Calcium, feces, 24-hour quantitative,

- Starch, feces, screening,

- Chymotrypsin, duodenal contents,

- Gastric analysis, pepsin,

- Gastric analysis, tubeless,

- Calcium saturation clotting time,

- Capillary fragility test (Rumpel-Leede),

- Colloidal gold,

- Bendien's test for cancer and tuberculosis,
```

`NCD-310.1#indications_limitations-7` (Routine Costs in Clinical Trials)

```text
Should CMS find that a trial's principal investigator misrepresented that the trial met the necessary qualifying criteria in order to gain Medicare coverage of routine costs, Medicare coverage of the routine costs would be denied under §1862(a)(1)(E) of the Act. In the case of such a denial, the Medicare beneficiaries enrolled in the trial would not be held liable (i.e., would be held harmless from collection) for the costs consistent with the provisions of §§1879, 1842(l), or 1834(j)(4) of the Act, as applicable. Where appropriate, the billing providers would be held liable for the costs and fraud investigations of the billing providers and the trial's principal investigator may be pursued.

Medicare regulations require Medicare+Choice (M+C) organizations to follow CMS NCDs. This NCD raises special issues that require some modification of most M+C organizations' rules governing provision of items and services in and out of network. The items and services covered under this NCD are inextricably linked to the clinical trials with which they are associated and cannot be covered outside of the context of those clinical trials. M+C organizations therefore must cover these services regardless of whether they are available through in-network providers. M+C organizations may have reporting requirements when enrollees participate in clinical trials, in order to track and coordinate their members' care, but cannot require prior authorization or approval.
```

`NCD-230.4#indications_limitations-0` (Diagnosis and Treatment of Impotence)

```text
Program payment may be made for diagnosis and treatment of sexual impotence. Since causes and, therefore, appropriate treatment vary, if abuse is suspected it may be necessary to request documentation of appropriateness in individual cases. If treatment is furnished to patients (other than hospital inpatients) in connection with a mental condition, apply the psychiatric service limitation described in the Medicare General Information, Eligibility, and Entitlement Manual, Chapter 3.
```

`NCD-210.3#indications_limitations-1` (Colorectal Cancer Screening Tests)

```text
Medicare covers one screening FOBT per annum for the early detection of colorectal cancer. This means that Medicare will cover one gFOBT or one iFOBT at a frequency of every 12 months; i.e., at least 11 months have passed following the month in which the last covered screening FOBT was performed, for beneficiaries aged 45 years and older. The beneficiary completes the existing gFOBT by taking samples from two different sites of three consecutive stools; the beneficiary completes the iFOBT by taking the appropriate number of stool samples according to the specific manufacturer’s instructions. This screening requires a written order from the beneficiary’s attending physician (“Attending physician” means a doctor of medicine or osteopathy (as defined in §1861(r)(1) of the Act), physician assistant, nurse practitioner, or clinical nurse specialist who is fully knowledgeable about the beneficiary’s medical condition, and who would be responsible for using the results of any examination performed in the overall management of the beneficiary’s specific medical problem.)

The minimum age for FOBT is reduced to 45 years and older.

2. Non-Invasive Biomarker Tests
```

`NCD-210.9#item_service_description-0` (Screening for Depression in Adults)

```text
A. General

Among persons older than 65 years, one in six suffers from depression. Depression in older adults is estimated to occur in 25% of those with other illness including cancer, arthritis, stroke, chronic lung disease, and cardiovascular disease. Other stressful events, such as the loss of friends and loved ones, are also risk factors for depression. Opportunities are missed to improve health outcomes when mental illness is under-recognized and under-treated in primary care settings.

Older adults have the highest risk of suicide of all age groups. These patients are important in the primary care setting because 50-75% of older adults who commit suicide saw their medical doctor during the prior month for general medical care, and 39% were seen during the week prior to their death. Symptoms of major depression that are felt nearly every day include, but are limited to, feeling sad or empty; less interest in daily activities; weight loss or gain when not dieting; less ability to think or concentrate; tearfulness, feelings of worthlessness, and thoughts of death or suicide.
```

`NCD-310.1#indications_limitations-0` (Routine Costs in Clinical Trials)

```text
Effective for items and services furnished on or after July 9, 2007, Medicare covers the routine costs of qualifying clinical trials, as such costs are defined below, as well as reasonable and necessary items and services used to diagnose and treat complications arising from participation in all clinical trials. All other Medicare rules apply.

Routine costs of a clinical trial include all items and services that are otherwise generally available to Medicare beneficiaries (i.e., there exists a benefit category, it is not statutorily excluded, and there is not a national non-coverage decision) that are provided in either the experimental or the control arms of a clinical trial except:

- The investigational item or service, itself unless otherwise covered outside of the clinical trial;

- Items and services provided solely to satisfy data collection and analysis needs and that are not used in the direct clinical management of the patient (e.g., monthly CT scans for a condition usually requiring only a single scan); and

- Items and services customarily provided by the research sponsors free-of-charge for any enrollee in the trial.

Routine costs in clinical trials include:

- Items or services that are typically provided absent a clinical trial (e.g., conventional care);
```

`NCD-210.3#indications_limitations-0` (Colorectal Cancer Screening Tests)

```text
B. Nationally Covered Indications

1. Fecal Occult Blood Tests (FOBT) (effective January 1, 2004)

Fecal occult blood tests (FOBTs) are generally divided into two types: immunoassay and guaiac types. Immunoassay (or immunochemical) fecal occult blood tests (iFOBT) use “antibodies directed against human globin epitopes. While most iFOBTs use spatulas to collect stool samples, some use a brush to collect toilet water surrounding the stool. Most iFOBTs require laboratory processing.

Guaiac fecal occult blood tests (gFOBT) use a peroxidase reaction to indicate presence of the heme portion of hemoglobin. Guaiac turns blue after oxidation by oxidants or peroxidases in the presence of an oxygen donor such as hydrogen peroxide. Most FOBTs use sticks to collect stool samples and may be developed in a physician’s office or a laboratory. In 1998, Medicare began reimbursement for guaiac FOBTs, but not immunoassay type tests for colorectal cancer screening. Since the fundamental process is similar for other iFOBTs, the Centers for Medicare & Medicaid Services evaluated colorectal cancer screening using immunoassay FOBTs in general.
```

</details>

**Label:** faithful = ___  note: ___

---

## j26

**Question:** Will Medicare pay for an oxygen tank at home because my oxygen levels are low?

**Answer:** Yes, Medicare covers oxygen therapy and oxygen equipment at home when you have low blood oxygen (hypoxemia) that meets the policy's definition, whether the condition is short- or long-term. Your treating practitioner must order and evaluate a test of your oxygen level, either a blood gas test or pulse or ear oximetry, to support the first claim. The exact oxygen-level cutoffs are not in the excerpts provided, so the reviewer should check the full NCD 240.2 text.

**Conditions:**

- You must have low blood oxygen (hypoxemia) as defined in the policy. Coverage can be for acute or chronic conditions, short- or long-term.
- The initial claim must be based on a clinical test that your treating practitioner ordered and evaluated.
- A pulse or ear oximetry reading is acceptable only if your practitioner ordered and evaluated it and it was done under their supervision or by a qualified lab provider or supplier.
- The oxygen equipment (DME) supplier does not count as a qualified lab for the oximetry test.
- If a blood gas test and an oximetry test give conflicting results, the blood gas test is the preferred evidence of need.
- If you move around at home, your Medicare contractor may also cover a portable oxygen system, either by itself or in addition to a stationary system.

**Cited excerpts:**

`NCD-240.2#indications_limitations-0` (Home Use of Oxygen)

```text
B. Nationally Covered Indications

Oxygen therapy and oxygen equipment is covered in the home for acute or chronic conditions, short- or long- term, when the patient exhibits hypoxemia as defined below.

Initial claims for oxygen therapy for hypoxemic patients must be based on the results of a clinical test that has been ordered and evaluated by the treating practitioner. Such a test is usually in the form of a measurement of the partial pressure of oxygen (PO2) in arterial blood. A measurement of arterial oxygen saturation obtained by ear or pulse oximetry, however, is also acceptable when ordered and evaluated by the treating practitioner and performed under his or her supervision or when performed by a qualified provider or supplier of laboratory services. A durable medical equipment (DME) supplier is not considered a qualified provider or supplier of laboratory services for purposes of this National Coverage Determination (NCD). This prohibition does not extend to the results of blood gas tests conducted by a hospital certified to do such tests.

When the arterial blood gas and the oximetry studies are both used to document the need for home oxygen therapy and the results are conflicting, the arterial blood gas study is the preferred source of documenting medical need.
```

`NCD-240.2#indications_limitations-4` (Home Use of Oxygen)

```text
- Terminal illnesses unless they affect the ability to breathe.

D. Other

The MAC may determine reasonable and necessary coverage of oxygen therapy and oxygen equipment in the home for patients who are not described in subsection B or precluded by subsection C of this NCD. Initial coverage for patients with other conditions may be limited to the shorter of 90 days or the number of days included in the practitioner prescription at MAC discretion. Oxygen coverage may be renewed if deemed medically necessary by the MAC.

MACs may also allow beneficiaries who are mobile in the home and would benefit from the use of a portable oxygen system in the home to qualify for coverage of a portable oxygen system either (1) by itself, or, (2) to use in addition to a stationary oxygen system.

(This NCD was last reviewed July 2022.)

(See §280.1 and the Medicare Benefit Policy Manual, Chapter 15, "Covered Medical and Other Health Services," §110.)
```

<details><summary>Other excerpts the model saw</summary>

`NCD-240.2#indications_limitations-3` (Home Use of Oxygen)

```text
- Dependent edema suggesting congestive heart failure; or,

- Pulmonary hypertension or cor pulmonale, determined by measurement of pulmonary artery pressure, gated blood pool scan, echocardiogram, or "P" pulmonale on EKG (P wave greater than 3 mm in standard leads II, III, or AVFL; or,

- Erythrocythemia with a hematocrit greater than 56%.

In reviewing the arterial PO2 levels and the arterial oxygen saturation percentages specified above, the Medicare Administrative Contractors (MACs) must take into account variations in oxygen measurements that may result from such factors as the patient's age, the patient’s skin pigmentation, the altitude level, or the patient's decreased oxygen carrying capacity.

C. Nationally Non-Covered Indications

The Centers for Medicare & Medicaid Services will not cover oxygen therapy and oxygen equipment in the home in the following circumstances:

- Angina pectoris in the absence of hypoxemia. This condition is generally not the result of a low oxygen level in the blood, and there are other preferred treatments; or,

- Breathlessness without cor pulmonale or evidence of hypoxemia. Although intermittent oxygen use is sometimes prescribed to relieve this condition, it is potentially harmful and psychologically addicting; or,

- Severe peripheral vascular disease resulting in clinically evident desaturation in one or more extremities. There is no evidence that increased PO2 improves the oxygenation of tissues with impaired circulation; or,
```

`NCD-240.2.1#item_service_description-0` (Home Use of Oxygen in Approved Clinical Trials)

```text
A. General

Oxygen is a colorless, odorless gas that comprises 21 percent of the atmospheric gases at sea level. Historically, long term supplemental oxygen has been administered in higher than atmospheric concentrations to patients with chronic hypoxemia, generally resulting from cardiac and/or pulmonary disease. The need for supplemental oxygen is assessed by direct or indirect measurement of the partial pressure of oxygen (conventionally expressed in millimeters of mercury, mmHg) and the oxygen saturation of hemoglobin in arterial blood (expressed as a percent). Chronic oxygen therapy is generally administered via nasal cannulae, face mask, or tracheostomy, from a stationary or portable oxygen tank or an oxygen concentrator.

The medical literature documents health benefits as well as serious adverse events associated with supplemental oxygen use. In this light, it is clear that the decision to initiate, continue, or discontinue the use of supplemental oxygen should be guided by high quality scientific evidence.
```

`NCD-240.2.1#indications_limitations-0` (Home Use of Oxygen in Approved Clinical Trials)

```text
B. Nationally Covered Indications

Effective for services performed on or after March 20, 2006 the home use of oxygen is covered for those beneficiaries with arterial oxygen partial pressure measurements from 56 to 65 mmHg or oxygen saturation at or above 89% who are enrolled subjects in clinical trials approved by the Centers for Medicare & Medicaid Services and sponsored by the National Heart, Lung & Blood Institute (NHLBI).

C. Nationally Non-Covered Indications

N/A

D. Other

This policy does not alter Medicare coverage for items and service that may be covered or non-covered according to the existing national coverage determination for the home use of oxygen provided outside the context of approved clinical trials (National Coverage Determination Manual, section 240.2 and 310.1).

(This NCD was last reviewed April 2006)
```

`NCD-240.2.2#indications_limitations-0` (Home Oxygen Use to Treat Cluster Headache (CH) - RETIRED)

```text
240.2.2 - Home Oxygen Use to Treat Cluster Headache (CH) (RETIRED)

(Rev. 11892; Issued: 03-09-23; Effective: 04-10-23; Implementation: 04-10-23)

Effective September 27, 2021, the Centers for Medicare & Medicaid Services removed the national coverage determination (NCD) for home oxygen use to treat cluster headaches. In the absence of an NCD, coverage determinations will be made by the Medicare Administrative Contractors under section 1862(a)(1)(A) of the Social Security Act, as allowed and described in Chapter 1, Section 240.2 (Home Use of Oxygen), Subsection D, of Publication 100-03 of the NCD Manual.
```

</details>

**Label:** faithful = ___  note: ___

---

## j27

**Question:** My diabetes is well controlled. How often will Medicare pay for my A1c test?

**Answer:** For a patient whose diabetes is controlled, Medicare does not consider an A1c (glycated hemoglobin) test reasonable and necessary more often than every three months. More frequent testing may be justified for uncontrolled diabetes or pregnancy, but medical necessity documentation must support it.

**Conditions:**

- For a controlled diabetic patient, A1c testing is limited to no more often than every three months.
- Diabetic pregnant women may be tested up to once a month, but not more frequently.
- Uncontrolled type 1 or type 2 diabetes may require testing more than four times a year.
- Testing beyond these guidelines must be supported by medical necessity documentation.

**Cited excerpts:**

`NCD-190.21#indications_limitations-0` (Glycated Hemoglobin/Glycated Protein)

```text
Indications

Glycated hemoglobin/protein testing is widely accepted as medically necessary for the management and control of diabetes. It is also valuable to assess hyperglycemia, a history of hyperglycemia or dangerous hypoglycemia. Glycated protein testing may be used in place of glycated hemoglobin in the management of diabetic patients, and is particularly useful in patients who have abnormalities of erythrocytes such as hemolytic anemia or hemoglobinopathies.

Limitations

It is not considered reasonable and necessary to perform glycated hemoglobin tests more often than every three months on a controlled diabetic patient to determine whether the patient's metabolic control has been on average within the target range. It is not considered reasonable and necessary for these tests to be performed more frequently than once a month for diabetic pregnant women. Testing for uncontrolled type one or two diabetes mellitus may require testing more than four times a year. The above Description Section provides the clinical basis for those situations in which testing more frequently than four times per annum is indicated, and medical necessity documentation must support such testing in excess of the above guidelines.
```

<details><summary>Other excerpts the model saw</summary>

`NCD-70.2.1#indications_limitations-1` (Services Provided for the Diagnosis and Treatment of Diabetic Sensory Neuropathy with Loss of Protective Sensation (aka Diabetic Peripheral Neuropathy))

```text
Effective for services furnished on or after July 1, 2002, Medicare covers, as a physician service, an evaluation (examination and treatment) of the feet no more often than every six months for individuals with a documented diagnosis of diabetic sensory neuropathy and LOPS, as long as the beneficiary has not seen a foot care specialist for some other reason in the interim. LOPS shall be diagnosed through sensory testing with the 5.07 monofilament using established guidelines, such as those developed by the National Institute of Diabetes and Digestive and Kidney Diseases guidelines. Five sites should be tested on the plantar surface of each foot, according to the National Institute of Diabetes and Digestive and Kidney Diseases guidelines. The areas must be tested randomly since the loss of protective sensation may be patchy in distribution, and the patient may get clues if the test is done rhythmically. Heavily callused areas should be avoided. As suggested by the American Podiatric Medicine Association, an absence of sensation at two or more sites out of 5 tested on either foot when tested with the 5.07 Semmes-Weinstein monofilament must be present and documented to diagnose peripheral neuropathy with loss of protective sensation.


The examination includes:

- A patient history, and

- A physical examination that must consist of at least the following elements:

- Visual inspection of forefoot and hindfoot (including toe web spaces);

- Evaluation of protective sensation;
```

`NCD-40.1#indications_limitations-0` (Diabetes Outpatient Self-Management Training)

```text
Please refer to 42 CFR 410.140 - 410.146 for conditions that must be met for Medicare coverage.
```

`NCD-190.23#indications_limitations-2` (Lipid Testing)

```text
Lipid panel and hepatic panel testing may be used for patients with severe psoriasis which has not responded to conventional therapy and for which the retinoid etretinate has been prescribed and who have developed hyperlipidemia or hepatic toxicity. Specific examples include erythrodermia and generalized pustular type and psoriasis associated with arthritis.

Routine screening and prophylactic testing for lipid disorder are not covered by Medicare. While lipid screening may be medically appropriate, Medicare by statute does not pay for it. Lipid testing in asymptomatic individuals is considered to be screening regardless of the presence of other risk factors such as family history, tobacco use, etc.

Once a diagnosis is established, one or several specific tests are usually adequate for monitoring the course of the disease. Less specific diagnoses (for example, other chest pain) alone do not support medical necessity of these tests.

When monitoring long term anti-lipid dietary or pharmacologic therapy and when following patients with borderline high total or LDL cholesterol levels, it is reasonable to perform the lipid panel annually. A lipid panel at a yearly interval will usually be adequate while measurement of the serum total cholesterol or a measured LDL should suffice for interim visits if the patient does not have hypertriglyceridemia.
```

`NCD-190.20#indications_limitations-0` (Blood Glucose Testing)

```text
Indications

Blood glucose values are often necessary for the management of patients with diabetes mellitus, where hyperglycemia and hypoglycemia are often present. They are also critical in the determination of control of blood glucose levels in the patient with impaired fasting glucose (FPG 110-125 mg/dL), the patient with insulin resistance syndrome and/or carbohydrate intolerance (excessive rise in glucose following ingestion of glucose or glucose sources of food), in the patient with a hypoglycemia disorder such as nesidioblastosis or insulinoma, and in patients with a catabolic or malnutrition state. In addition to those conditions already listed, glucose testing may be medically necessary in patients with tuberculosis, unexplained chronic or recurrent infections, alcoholism, coronary artery disease (especially in women), or unexplained skin conditions (including pruritis, local skin infections, ulceration and gangrene without an established cause).

Many medical conditions may be a consequence of a sustained elevated or depressed glucose level. These include comas, seizures or epilepsy, confusion, abnormal hunger, abnormal weight loss or gain, and loss of sensation. Evaluation of glucose may also be indicated in patients on medications known to affect carbohydrate metabolism.
```

`NCD-70.2.1#indications_limitations-0` (Services Provided for the Diagnosis and Treatment of Diabetic Sensory Neuropathy with Loss of Protective Sensation (aka Diabetic Peripheral Neuropathy))

```text
Diabetic sensory neuropathy with LOPS is a localized illness of the feet and falls within the regulation's exception to the general exclusionary rule (see 42 CFR §411.15(l)(1)(i)). Foot exams for people with diabetic sensory neuropathy with LOPS are reasonable and necessary to allow for early intervention in serious complications that typically afflict diabetics with the disease.
```

`NCD-190.23#indications_limitations-0` (Lipid Testing)

```text
Indications

The medical community recognizes lipid testing as appropriate for evaluating atherosclerotic cardiovascular disease. Conditions in which lipid testing may be indicated include:

- Assessment of patients with atherosclerotic cardiovascular disease.

- Evaluation of primary dyslipidemia.

- Any form of atherosclerotic disease, or any disease leading to the formation of atherosclerotic disease.

- Diagnostic evaluation of diseases associated with altered lipid metabolism, such as: nephrotic syndrome, pancreatitis, hepatic disease, and hypo and hyperthyroidism.

- Secondary dyslipidemia, including diabetes mellitus, disorders of gastrointestinal absorption, chronic renal failure.

- Signs or symptoms of dyslipidemias, such as skin lesions.

- As follow-up to the initial screen for coronary heart disease (total cholesterol + HDL cholesterol) when total cholesterol is determined to be high (>240 mg/dL), or borderline-high (200-240 mg/dL) plus two or more coronary heart disease risk factors, or an HDL cholesterol, <35 mg/dl.

To monitor the progress of patients on anti-lipid dietary management and pharmacologic therapy for the treatment of elevated blood lipid disorders, total cholesterol, HDL cholesterol and LDL cholesterol may be used. Triglycerides may be obtained if this lipid fraction is also elevated or if the patient is put on drugs (for example, thiazide diuretics, beta blockers, estrogens, glucocorticoids, and tamoxifen) which may raise the triglyceride level.
```

</details>

**Label:** faithful = ___  note: ___

---

## j28

**Question:** I'm 62 and smoked a pack a day for 25 years but quit 5 years ago. Can I get a scan for lung cancer?

**Answer:** Based on what you've shared, you appear to meet the age, smoking-history and quit-date requirements for Medicare Part B's yearly low-dose CT lung cancer screening, covered for dates of service on or after February 10, 2022. You must also have no signs or symptoms of lung cancer and have an order for the scan. Before your first scan, you need a counseling and shared decision-making visit, documented in your medical records.

**Conditions:**

- Must be age 50 to 77 (62 qualifies).
- Must have at least 20 pack-years of smoking history. One pack a day for 25 years is 25 pack-years.
- Must be a current smoker or have quit within the last 15 years (quitting 5 years ago qualifies).
- Must have no signs or symptoms of lung cancer.
- Must have an order for lung cancer screening with low-dose CT.
- Before the first screening, must have a counseling and shared decision-making visit, documented in the medical records. The visit includes an eligibility check and use of one or more decision aids.
- Screening is covered once a year (annual).

**Cited excerpts:**

`NCD-210.14#indications_limitations-0` (Lung Cancer Screening with Low Dose Computed Tomography (LDCT))

```text
B. Nationally Covered Indications

Effective for claims with dates of service on or after February 10, 2022, CMS has determined that the evidence is sufficient to cover, under Medicare Part B, a lung cancer screening counseling and shared decision-making visit, and for appropriate beneficiaries, annual screening for lung cancer with LDCT, as an additional preventive service benefit under the Medicare program, only if all of the following eligibility criteria are met.

Beneficiary Eligibility Criteria

Beneficiaries must meet all of the following eligibility criteria:

- Age 50 - 77 years;

- Asymptomatic (no signs or symptoms of lung cancer);

- Tobacco smoking history of at least 20 pack-years (one pack-year = smoking one pack per day for one year; 1 pack =20 cigarettes);

- Current smoker or one who has quit smoking within the last 15 years; and,

- Receive an order for lung cancer screening with LDCT.

Counseling and Shared Decision-Making Visit

Before the beneficiary's first lung cancer LDCT screening, the beneficiary must receive a counseling and shared decision-making visit that meets all of the following criteria, and is appropriately documented in the beneficiary's medical records:

- Determination of beneficiary eligibility;

- Shared decision-making, including the use of one or more decision aids;
```

<details><summary>Other excerpts the model saw</summary>

`NCD-210.4.1#item_service_description-0` (Counseling to Prevent Tobacco Use)

```text
A. General

Tobacco use remains the leading cause of preventable morbidity and mortality in the U.S. and is a major contributor to the nation’s increasing medical costs. Despite the growing list of adverse health effects associated with smoking, more than 45 million U.S. adults continue to smoke and approximately 1,200 die prematurely each day from tobacco-related diseases. Annual smoking-attributable expenditures can be measured both in direct medical costs ($96 billion) and in lost productivity ($97 billion), but the results of national surveys have raised concerns that recent declines in smoking prevalence among U.S. adults may have come to an end. According to the U.S. Department of Health and Human Services (DHHS) Public Health Service (PHS) Clinical Practice Guideline on Treating Tobacco Use and Dependence (2008), 4.5 million adults over 65 years of age smoke cigarettes. Even smokers over age 65, however, can benefit greatly from abstinence, and older smokers who quit can reduce their risk of death from coronary heart disease, chronic obstructive lung disease and lung cancer, as well as decrease their risk of osteoporosis.
```

`NCD-210.14#item_service_description-0` (Lung Cancer Screening with Low Dose Computed Tomography (LDCT))

```text
A. General

Lung cancer is the third most common cancer and the leading cause of cancer deaths in the United States. Cancer of the lung and bronchus accounted for over 130,000 deaths in 2021 (more than the total number of estimated deaths from colon, breast and prostate cancer combined) with a median age at death of 72 years. Computed tomography (CT) is an imaging procedure that uses specialized x-ray equipment to create detailed pictures of areas inside the body. Low dose computed tomography (LDCT) is a chest CT scan performed at settings to minimize radiation exposure compared to a standard chest CT. Under §1861(ddd) of the Social Security Act (the Act), the Centers for Medicare & Medicaid Services(CMS) has the authority to add coverage of “additional preventive services” through the Medicare national coverage determination (NCD) process if certain statutory requirements are met: (1) reasonable and necessary for the prevention or early detection of illness or disability, (2) recommended with a grade of A or B by the United States Preventive Services Task Force (USPSTF), and (3) appropriate for individuals entitled to benefits under Part A or enrolled under Part B.
```

`NCD-210.2#indications_limitations-0` (Screening Pap Smears and Pelvic Examinations for Early Detection of Cervical or Vaginal Cancer)

```text
Screening Pap Smear

A screening pap smear and related medically necessary services provided to a woman for the early detection of cervical cancer (including collection of the sample of cells and a physician’s interpretation of the test results) and pelvic examination (including clinical breast examination) are covered under Medicare Part B when ordered by a physician (or authorized practitioner) under one of the following conditions:

- She has not had such a test during the preceding two years or is a woman of childbearing age (§1861(nn) of the Social Security Act (the Act).

- There is evidence (on the basis of her medical history or other findings) that she is at high risk of developing cervical cancer and her physician (or authorized practitioner) recommends that she have the test performed more frequently than every two years.

High risk factors for cervical and vaginal cancer are:

- Early onset of sexual activity (under 16 years of age)

- Multiple sexual partners (five or more in a lifetime)

- History of sexually transmitted disease (including HIV infection)

- Fewer than three negative or any pap smears within the previous seven years; and

- DES (diethylstilbestrol) - exposed daughters of women who took DES during pregnancy.

NOTE: Claims for pap smears must indicate the beneficiary’s low or high risk status by including the appropriate diagnosis code on the line item (Item 24E of the Form CMS-1500).

Definitions
```

`NCD-220.6.2#indications_limitations-0` (FDG PET for Lung Cancer (Replaced with Section 220.6.17) - RETIRED)

```text
220.6.2 - FDG PET for Lung Cancer (RETIRED)

(Rev. 11892; Issued: 03-09-23; Effective: 04-10-23; Implementation: 04-10-23)

Please note section 220.6.2 has been removed from the NCD Manual and replaced with section 220.6.17 effective April 3, 2009.
```

`NCD-210.4.1#indications_limitations-1` (Counseling to Prevent Tobacco Use)

```text
Inpatient hospital stays with the principal diagnosis of tobacco use disorder are not reasonable and necessary for the effective delivery of tobacco cessation counseling services. Therefore, we will not cover tobacco cessation services if tobacco cessation is the primary reason for the patient’s hospital stay.

D. Other

Section 4104 of the Affordable Care Act provided for a waiver of the Medicare coinsurance and Part B deductible requirements for this service effective on or after January 1, 2011. Until that time, this service will continue to be subject to the standard Medicare coinsurance and Part B deductible requirements.

(This NCD last reviewed December 2016.)
```

`NCD-210.4.1#indications_limitations-0` (Counseling to Prevent Tobacco Use)

```text
B. Nationally Covered Indications

Effective for claims with dates of service on or after August 25, 2010, CMS will cover tobacco cessation counseling for outpatient and hospitalized Medicare beneficiaries

- Who use tobacco, regardless of whether they have signs or symptoms of tobacco-related disease;

- Who are competent and alert at the time that counseling is provided; and,

- Whose counseling is furnished by a qualified physician or other Medicare-recognized practitioner.

Intermediate and intensive smoking cessation counseling services will be covered under Medicare Part B when the above conditions of coverage are met, subject to frequency and other limitations. That is, similar to existing tobacco cessation counseling for symptomatic individuals, CMS will allow 2 individual tobacco cessation counseling attempts per 12-month period. Each attempt may include a maximum of 4 intermediate OR intensive sessions, with a total benefit covering up to 8 sessions per 12-month period per Medicare beneficiary who uses tobacco. The practitioner and patient have the flexibility to choose between intermediate (more than 3 minutes but less than 10 minutes), or intensive (more than 10 minutes) cessation counseling sessions for each attempt.

C. Nationally Non-Covered Indications
```

</details>

**Label:** faithful = ___  note: ___

---

## j29

**Question:** Can I get a hospital-type bed at home after my back surgery?

**Answer:** Medicare may cover a hospital bed at home if a physician's prescription and supporting records show it is medically necessary, either because your condition requires body positioning not possible in an ordinary bed or because you need special attachments that can't be used on an ordinary bed. The policy doesn't name back surgery specifically, so coverage depends on whether your documentation meets these criteria. After back surgery, a hospital bed is covered for the first 30 days without further documentation. Electric head and foot adjustments and side rails have their own extra requirements.

**Conditions:**

- A physician's prescription, plus any additional documentation the Medicare Administrative Contractor (MAC) requests, such as medical records, must establish medical necessity.
- Your condition must require positioning of the body (for example, to relieve pain or keep good body alignment) in ways not feasible in an ordinary bed, or require special attachments that cannot be used on an ordinary bed.
- The prescription must accompany the initial claim.
- If the reason is positioning, the prescription or other documentation must describe the medical condition and the severity and frequency of its symptoms.
- If the reason is special attachments, the prescription must describe the condition and specify the attachments that require a hospital bed.
- Electric powered head and foot adjustments may be covered only when MAC medical staff decide your condition requires frequent or immediate changes in body position, and you can operate the controls yourself (exceptions are possible for spinal cord injury and brain damaged patients).
- Side rails can be covered when your condition requires them and they are part of, or an accessory to, a hospital bed.

**Cited excerpts:**

`NCD-280.7#indications_limitations-0` (Hospital Beds)

```text
A. General Requirements for Coverage of Hospital Beds

A physician's prescription and such additional documentation as the Medicare Administrative Contractor (MAC) medical staff may consider necessary, including medical records and physicians' reports, must establish the medical necessity for a hospital bed due to one of the following reasons:

- The patient's condition requires positioning of the body; e.g., to alleviate pain, promote good body alignment, prevent contractures, avoid respiratory infections, in ways not feasible in an ordinary bed; or

- The patient's condition requires special attachments that cannot be fixed and used on an ordinary bed.

B. Physician's Prescription

The physician's prescription, which must accompany the initial claim, and supplementing documentation when required, must establish that a hospital bed is medically necessary. If the stated reason for the need for a hospital bed is the patient's condition requires positioning, the prescription or other documentation must describe the medical condition, e.g., cardiac disease, chronic obstructive pulmonary disease, quadriplegia or paraplegia, and also the severity and frequency of the symptoms of the condition that necessitates a hospital bed for positioning.

If the stated reason for requiring a hospital bed is the patient's condition requires special attachments, the prescription must describe the patient's condition and specify the attachments that require a hospital bed.
```

`NCD-280.7#indications_limitations-2` (Hospital Beds)

```text
Electric powered adjustments to lower and raise head and foot may be covered when the MAC medical staff determines that the patient's condition requires frequent change in body position and/or there may be an immediate need for a change in body position (i.e., no delay can be tolerated) and the patient can operate the controls and cause the adjustments. Exceptions may be made to this last requirement in cases of spinal cord injury and brain damaged patients.

E. Side Rails

If the patient's condition requires bed side rails, they can be covered when an integral part of, or an accessory to, a hospital bed.
```

<details><summary>Other excerpts the model saw</summary>

`NCD-280.1#indications_limitations-entry-12` (Durable Medical Equipment Reference List)

```text
Bed Pans (autoclavable hospital type)
Covered if patient is bed confined.
```

`NCD-280.8#indications_limitations-0` (Air-Fluidized Bed)

```text
Air fluidized beds are covered for services rendered on or after: July 30, 1990.

Medicare payment for home use of the air-fluidized bed for treatment of pressure sores can be made if such use is reasonable and necessary for the individual patient.

A decision that use of an air-fluidized bed is reasonable and necessary requires that:

- The patient has a stage 3 (full thickness tissue loss) or stage 4 (deep tissue destruction) pressure sore;

- The patient is bedridden or chair bound as a result of severely limited mobility;

- In the absence of an air-fluidized bed, the patient would require institutionalization;

- The air-fluidized bed is ordered in writing by the patient's attending physician based upon a comprehensive assessment and evaluation of the patient after completion of a course of conservative treatment designed to optimize conditions that promote wound healing. This course of treatment must have been at least one month in duration without progression toward wound healing. This month of prerequisite conservative treatment may include some period in an institution as long as there is documentation available to verify that the necessary conservative treatment has been rendered.
```

`NCD-280.8#indications_limitations-2` (Air-Fluidized Bed)

```text
- Debridement by any means (including wet to dry dressings-which does not require an occulsive covering) to remove devitalized tissue from the wound bed;

- Maintenance of a clean, moist bed of granulation tissue with appropriate moist dressings protected by an occlusive covering, while the wound heals.

Home use of the air-fluidized bed is not covered under any of the following circumstances:

- The patient has coexisting pulmonary disease (the lack of firm back support makes coughing ineffective and dry air inhalation thickens pulmonary secretions);

- The patient requires treatment with wet soaks or moist wound dressings that are not protected with an impervious covering such as plastic wrap or other occlusive material;

- The caregiver is unwilling or unable to provide the type of care required by the patient on an air-fluidized bed;

- Structural support is inadequate to support the weight of the air-fluidized bed system (it generally weighs 1600 pounds or more);

- Electrical system is insufficient for the anticipated increase in energy consumption; or

- Other known contraindications exist.

Coverage of an air-fluidized bed is limited to the equipment itself. Payment for this covered item may only be made if the written order from the attending physician is furnished to the supplier prior to the delivery of the equipment. Payment is not included for the caregiver or for architectural adjustments such as electrical or structural improvement.
```

</details>

**Label:** faithful = ___  note: ___

---

## j30

**Question:** After cataract surgery, is the new lens they put in my eye covered?

**Answer:** Yes, the artificial lens put in after cataract surgery (an intraocular lens) and the services to implant it may be covered by Medicare when reasonable and necessary for you. Implantation services can include hospital, surgical and other medical services, including the pre-implant A-scan eye measurement.

**Conditions:**

- The lens and implantation must be reasonable and necessary for the individual patient.
- Covered implantation services may include hospital, surgical and other medical services, including a pre-implantation ultrasound (A-scan) measurement of one or both eyes.
- Where the only diagnosis is cataract, Medicare does not routinely cover pre-surgery testing beyond one comprehensive eye exam and an A-scan (or a B-scan if medically justified); additional tests are denied unless there is an additional diagnosis and the need is fully documented.

**Cited excerpts:**

`NCD-80.12#item_service_description-0` (Intraocular Lenses (IOLs))

```text
An intraocular lens, or pseudophakos, is an artificial lens which may be implanted to replace the natural lens after cataract surgery.
```

`NCD-80.12#indications_limitations-0` (Intraocular Lenses (IOLs))

```text
Intraocular lens implantation services, as well as the lens itself, may be covered if reasonable and necessary for the individual. Implantation services may include hospital, surgical, and other medical services, including pre-implantation ultrasound (A-scan) eye measurement of one or both eyes.
```

`NCD-10.1#indications_limitations-0` (Use of Visual Tests Prior to and General Anesthesia during Cataract Surgery)

```text
A. Pre-Surgery Evaluations

Cataract surgery with an intraocular lens (IOL) implant is a high volume Medicare procedure. Along with the surgery, a substantial number of preoperative tests are available to the surgeon. In most cases, a comprehensive eye examination (ocular history and ocular examination) and a single scan to determine the appropriate pseudophakic power of the IOL are sufficient. In most cases involving a simple cataract, a diagnostic ultrasound A-scan is used. For patients with a dense cataract, an ultrasound B-scan may be used.

Accordingly, where the only diagnosis is cataract(s), Medicare does not routinely cover testing other than one comprehensive eye examination (or a combination of a brief/intermediate examination not to exceed the charge of a comprehensive examination) and an A-scan or, if medically justified, a B-scan. Claims for additional tests are denied as not reasonable and necessary unless there is an additional diagnosis and the medical need for the additional tests is fully documented.

Because cataract surgery is an elective procedure, the patient may decide not to have the surgery until later, or to have the surgery performed by a physician other than the diagnosing physician. In these situations, it may be medically appropriate for the operating physician to conduct another examination. To the extent the additional tests are considered reasonable and necessary by A/B Medicare Administrative Contractor's medical staff, they are covered.
```

<details><summary>Other excerpts the model saw</summary>

`NCD-80.8#indications_limitations-0` (Endothelial Cell Photography)

```text
Endothelial cell photography is a covered procedure under Medicare when reasonable and necessary for patients who meet one or more of the following criteria:

- Have slit lamp evidence of endothelial dystrophy (cornea guttata),

- Have slit lamp evidence of corneal edema (unilateral or bilateral),

- Are about to undergo a secondary intraocular lens implantation,

- Have had previous intraocular surgery and require cataract surgery,

- Are about to undergo a surgical procedure associated with a higher risk to corneal endothelium; i.e., phacoemulsification, or refractive surgery (see §80.7 for excluded refractive procedures),

- With evidence of posterior polymorphous dystrophy of the cornea or irido-corneal-endothelium syndrome, or

- Are about to be fitted with extended wear contact lenses after intraocular surgery.

When a pre-surgical examination for cataract surgery is performed and the conditions of this section are met, if the only visual problem is cataracts, endothelial cell photography is covered as part of the presurgical comprehensive eye examination or combination brief/intermediate examination provided prior to cataract surgery, and not in addition to it. (See §10.1.)
```

`NCD-80.7#indications_limitations-0` (Refractive Keratoplasty)

```text
The correction of common refractive errors by eyeglasses, contact lenses or other prosthetic devices is specifically excluded from coverage. The use of radial keratotomy and/or keratoplasty for the purpose of refractive error compensation is considered a substitute or alternative to eye glasses or contact lenses, which are specifically excluded by §1862(a)(7) of the Act (except in certain cases in connection with cataract surgery). In addition, many in the medical community consider such procedures cosmetic surgery, which is excluded by section §1862(a)(10) of the Act. Therefore, radial keratotomy and keratoplasty to treat refractive defects are not covered.

Keratoplasty that treats specific lesions of the cornea, such as phototherapeutic keratectomy that removes scar tissue from the visual field, deals with an abnormality of the eye and is not cosmetic surgery. Such cases may be covered under §1862(a)(1)(A) of the Act.

The use of lasers to treat ophthalmic disease constitutes opthalmalogic surgery. Coverage is restricted to practitioners who have completed an approved training program in ophthalmologic surgery.
```

</details>

**Label:** faithful = ___  note: ___

---
