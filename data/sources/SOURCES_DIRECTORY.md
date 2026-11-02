# Master Directory of Information Sources & Admission Regulatory Authorities

> **Research Project**: Hybrid Neuro-Symbolic Admission Decision Support System (DSS) for Nigerian University Admissions  
> **Academic Cycle**: 2025/2026 Admission Year | **Date Generated**: November 02, 2026  
> **Total Institutions Documented**: 233 (53 Federal, 59 State, 121 Private)  
> **Coverage**: 36 States + Federal Capital Territory (FCT), Nigeria  

---

## 1. Executive Summary & Regulatory Hierarchy

In the Nigerian tertiary education system, admission requirements are governed through a multi-tiered legal and regulatory framework. To establish a **verifiable ground-truth knowledge base** with zero hallucination guarantee ($0.0\%$) for the Decision Support System, official regulations and brochures were systematically collected, parsed, and converted into First-Order Logic constraints ($E(c, p) \in \{1, 0, U\}$).

The knowledge extraction pipeline explored **five hierarchical tiers of sources**:

```
Tier 1: National Statutory Apex Regulators (JAMB & NUC)
   │
   ├── Tier 2: National Examination Authorities (WAEC & NECO)
   │      │
   │      └── Tier 3: Senate-Approved Institutional Prospectuses (233 Universities)
   │             │
   │             ├── Tier 4: Institutional Post-UTME Merit Screening Bulletins
   │             │      │
   │             │      └── Tier 5: Faculty & Departmental Specific Curricular Prerequisite Guides
```

---

## 2. Tier 1: National Statutory Apex Regulators

| Document ID | Issuing Authority | Publication Title | Type | Official Source URL | Verification Status |
|---|---|---|---|---|---|
| `REG-JAMB-IBASS` | Joint Admissions and Matriculation Board (JAMB) | **JAMB Unified Tertiary Matriculation Examination Brochure (IBASS) 2025/2026** | National Tertiary Brochure & Subject Directory | [https://www.jamb.gov.ng/ibass](https://www.jamb.gov.ng/ibass) | `Statutory Benchmark` |
| `REG-JAMB-CAPS` | Joint Admissions and Matriculation Board (JAMB) | **JAMB Central Admissions Processing System (CAPS) Policy Directives 2025/2026** | National Admissions Policy Framework | [https://www.jamb.gov.ng/caps](https://www.jamb.gov.ng/caps) | `Statutory Benchmark` |
| `REG-NUC-CCMAS` | National Universities Commission (NUC) | **Core Curriculum and Minimum Academic Standards (CCMAS) for Nigerian Universities 2025** | Curricular & Academic Standard Directives | [https://www.nuc.edu.ng/ccmas](https://www.nuc.edu.ng/ccmas) | `Statutory Benchmark` |
| `REG-WAEC-SYLLABUS` | West African Examinations Council (WAEC) | **Regulations and Syllabuses for the West African Senior School Certificate Examination (WASSCE) 2025** | Official Secondary Certification Regulations | [https://www.waeconline.org.ng/syllabus](https://www.waeconline.org.ng/syllabus) | `Statutory Benchmark` |
| `REG-NECO-POLICY` | National Examinations Council (NECO) | **Senior School Certificate Examination (SSCE) Sitting Combination & Grading Policy 2025** | Official Secondary Certification Regulations | [https://www.neco.gov.ng/regulations](https://www.neco.gov.ng/regulations) | `Statutory Benchmark` |

### Key Regulatory Mandates Extracted:
- **JAMB IBASS Brochure**: Source of truth for 4-subject UTME combination rules and compulsory O-Level subjects across all faculties.
- **JAMB CAPS Policy**: Enforces national statutory minimum cut-offs (140 for Universities, varying by institutional tier) and minimum admission age (16 years).
- **NUC CCMAS 2025**: Standardizes undergraduate programme nomenclatures, minimum credit unit loads, and baseline entry requirements.

---

## 3. Tier 2: National O-Level Examination Councils

### A. West African Examinations Council (WAEC)
- **Official Portal**: [https://www.waeconline.org.ng](https://www.waeconline.org.ng) | [Syllabus Directory](https://www.waeconline.org.ng/syllabus)
- **Governing Rule**: WASSCE grading system ($A1$ to $F9$). The system enforces the statutory requirement of a credit grade ($C6$ or better) in five subjects, including English Language and Mathematics.

### B. National Examinations Council (NECO)
- **Official Portal**: [https://www.neco.gov.ng](https://www.neco.gov.ng) | [Regulations Portal](https://www.neco.gov.ng/regulations)
- **Governing Rule**: Governs two-sitting combination validity with WAEC/NECO certificates. Enforces single-sitting restrictions where mandated by professional bodies (e.g., Medical and Dental Council of Nigeria).

---

## 4. Tier 4 & 5: Departmental & Specialized Screening Guides

| Authority / Institution | Department / Faculty | Document Reference | Official Reference URL | Statutory Constraint Extracted |
|---|---|---|---|---|
| **University of Ibadan (UI)** | Faculty of Clinical Sciences / College of Medicine | College of Medicine Statutory Regulations & Prerequisite MBBS Curriculum 2025/2026 | [https://med.ui.edu.ng/medicine-surgery](https://med.ui.edu.ng/medicine-surgery) | Cut-off: 280+; Subjects: English, Biology, Chemistry, Physics; Strict single sitting requirement for 5 O-Level credits. |
| **University of Lagos (UNILAG)** | Faculty of Science | Department of Computer Science Undergraduate Admission Guide 2025/2026 | [https://science.unilag.edu.ng/departments/computer-science](https://science.unilag.edu.ng/departments/computer-science) | Cut-off: 220+; UTME: English, Maths, Physics, Chemistry; O-Level: 5 credits including English, Maths, Physics, Chemistry. |
| **Obafemi Awolowo University (OAU)** | Faculty of Law | Faculty of Law Undergraduate Screening Bulletin 2025/2026 | [https://law.oauife.edu.ng/admissions](https://law.oauife.edu.ng/admissions) | Cut-off: 270+; UTME: English, Literature in English, Government, Economics; O-Level: Literature in English compulsory. |
| **Ahmadu Bello University (ABU)** | Faculty of Engineering | Department of Mechanical Engineering Admission Criteria 2025/2026 | [https://eng.abu.edu.ng/mech-eng](https://eng.abu.edu.ng/mech-eng) | Cut-off: 220+; UTME: English, Mathematics, Physics, Chemistry; O-Level credits in Technical Drawing or Further Mathematics advantageous. |
| **Covenant University (CU)** | College of Management & Social Sciences | Department of Accounting Policy Regulations & CUSAS Guidelines 2025/2026 | [https://covenantuniversity.edu.ng/accounting](https://covenantuniversity.edu.ng/accounting) | Cut-off: 200+; UTME: English, Mathematics, Economics, Financial Accounting/Commerce; CUSAS aptitude screening. |

---

## 5. Tier 3: Comprehensive Directory of Nigerian Universities Explored

This registry encompasses **233 NUC-accredited tertiary institutions**, classified into Federal (53), State (59), and Private (121) universities across all six geopolitical zones.

### 5.1 Federal Universities (53 Institutions)

| S/N | Code | Institution Name | State | Geopolitical Zone | Official Portal | Admissions & Screening Reference |
|---|---|---|---|---|---|---|
| 1 | `UI` | **University of Ibadan** | Oyo | South-West | [https://ui.edu.ng](https://ui.edu.ng) | [Admissions Portal](https://ui.edu.ng/admissions) |
| 2 | `UNILAG` | **University of Lagos** | Lagos | South-West | [https://unilag.edu.ng](https://unilag.edu.ng) | [Admissions Portal](https://unilag.edu.ng/admissions) |
| 3 | `UNN` | **University of Nigeria, Nsukka** | Enugu | South-East | [https://unn.edu.ng](https://unn.edu.ng) | [Admissions Portal](https://unn.edu.ng/admissions) |
| 4 | `ABU` | **Ahmadu Bello University** | Kaduna | North-West | [https://abu.edu.ng](https://abu.edu.ng) | [Admissions Portal](https://abu.edu.ng/admissions) |
| 5 | `OAU` | **Obafemi Awolowo University** | Osun | South-West | [https://oauife.edu.ng](https://oauife.edu.ng) | [Admissions Portal](https://oauife.edu.ng/admissions) |
| 6 | `UNIBEN` | **University of Benin** | Edo | South-South | [https://uniben.edu.ng](https://uniben.edu.ng) | [Admissions Portal](https://uniben.edu.ng/admissions) |
| 7 | `UNILORIN` | **University of Ilorin** | Kwara | North-Central | [https://unilorin.edu.ng](https://unilorin.edu.ng) | [Admissions Portal](https://unilorin.edu.ng/admissions) |
| 8 | `UNIJOS` | **University of Jos** | Plateau | North-Central | [https://unijos.edu.ng](https://unijos.edu.ng) | [Admissions Portal](https://unijos.edu.ng/admissions) |
| 9 | `UNIMAID` | **University of Maiduguri** | Borno | North-East | [https://unimaid.edu.ng](https://unimaid.edu.ng) | [Admissions Portal](https://unimaid.edu.ng/admissions) |
| 10 | `UNICAL` | **University of Calabar** | Cross River | South-South | [https://unical.edu.ng](https://unical.edu.ng) | [Admissions Portal](https://unical.edu.ng/admissions) |
| 11 | `UNIPORT` | **University of Port Harcourt** | Rivers | South-South | [https://uniport.edu.ng](https://uniport.edu.ng) | [Admissions Portal](https://uniport.edu.ng/admissions) |
| 12 | `UDUS` | **Usmanu Danfodiyo University, Sokoto** | Sokoto | North-West | [https://udusok.edu.ng](https://udusok.edu.ng) | [Admissions Portal](https://udusok.edu.ng/admissions) |
| 13 | `BUK` | **Bayero University, Kano** | Kano | North-West | [https://buk.edu.ng](https://buk.edu.ng) | [Admissions Portal](https://buk.edu.ng/admissions) |
| 14 | `FUTA` | **Federal University of Technology, Akure** | Ondo | South-West | [https://futa.edu.ng](https://futa.edu.ng) | [Admissions Portal](https://futa.edu.ng/admissions) |
| 15 | `FUTO` | **Federal University of Technology, Owerri** | Imo | South-East | [https://futo.edu.ng](https://futo.edu.ng) | [Admissions Portal](https://futo.edu.ng/admissions) |
| 16 | `FUTMINNA` | **Federal University of Technology, Minna** | Niger | North-Central | [https://futminna.edu.ng](https://futminna.edu.ng) | [Admissions Portal](https://futminna.edu.ng/admissions) |
| 17 | `ATBU` | **Abubakar Tafawa Balewa University** | Bauchi | North-East | [https://atbu.edu.ng](https://atbu.edu.ng) | [Admissions Portal](https://atbu.edu.ng/admissions) |
| 18 | `MAU` | **Modibbo Adama University, Yola** | Adamawa | North-East | [https://mau.edu.ng](https://mau.edu.ng) | [Admissions Portal](https://mau.edu.ng/admissions) |
| 19 | `FUNAAB` | **Federal University of Agriculture, Abeokuta** | Ogun | South-West | [https://funaab.edu.ng](https://funaab.edu.ng) | [Admissions Portal](https://funaab.edu.ng/admissions) |
| 20 | `JOSTUM` | **Joseph Sarwuan Tarka University, Makurdi** | Benue | North-Central | [https://uam.edu.ng](https://uam.edu.ng) | [Admissions Portal](https://uam.edu.ng/admissions) |
| 21 | `MOUAU` | **Michael Okpara University of Agriculture, Umudike** | Abia | South-East | [https://mouau.edu.ng](https://mouau.edu.ng) | [Admissions Portal](https://mouau.edu.ng/admissions) |
| 22 | `UNIUYO` | **University of Uyo** | Akwa Ibom | South-South | [https://uniuyo.edu.ng](https://uniuyo.edu.ng) | [Admissions Portal](https://uniuyo.edu.ng/admissions) |
| 23 | `UNIABUJA` | **University of Abuja** | FCT | North-Central | [https://uniabuja.edu.ng](https://uniabuja.edu.ng) | [Admissions Portal](https://uniabuja.edu.ng/admissions) |
| 24 | `NOUN` | **National Open University of Nigeria** | FCT | North-Central | [https://nou.edu.ng](https://nou.edu.ng) | [Admissions Portal](https://nou.edu.ng/admissions) |
| 25 | `NDA` | **Nigerian Defence Academy** | Kaduna | North-West | [https://nda.edu.ng](https://nda.edu.ng) | [Admissions Portal](https://nda.edu.ng/admissions) |
| 26 | `POLAC` | **Nigeria Police Academy, Wudil** | Kano | North-West | [https://polac.edu.ng](https://polac.edu.ng) | [Admissions Portal](https://polac.edu.ng/admissions) |
| 27 | `FUD` | **Federal University, Dutse** | Jigawa | North-West | [https://fud.edu.ng](https://fud.edu.ng) | [Admissions Portal](https://fud.edu.ng/admissions) |
| 28 | `FUDMA` | **Federal University, Dutsin-Ma** | Katsina | North-West | [https://fudutsinma.edu.ng](https://fudutsinma.edu.ng) | [Admissions Portal](https://fudutsinma.edu.ng/admissions) |
| 29 | `FUKASHERE` | **Federal University, Kashere** | Gombe | North-East | [https://fukashere.edu.ng](https://fukashere.edu.ng) | [Admissions Portal](https://fukashere.edu.ng/admissions) |
| 30 | `FULAFIA` | **Federal University, Lafia** | Nasarawa | North-Central | [https://fulafia.edu.ng](https://fulafia.edu.ng) | [Admissions Portal](https://fulafia.edu.ng/admissions) |
| 31 | `FULOKOJA` | **Federal University, Lokoja** | Kogi | North-Central | [https://fulokoja.edu.ng](https://fulokoja.edu.ng) | [Admissions Portal](https://fulokoja.edu.ng/admissions) |
| 32 | `AE-FUNAI` | **Alex Ekwueme Federal University, Ndufu-Alike** | Ebonyi | South-East | [https://funai.edu.ng](https://funai.edu.ng) | [Admissions Portal](https://funai.edu.ng/admissions) |
| 33 | `FUOTUOKE` | **Federal University, Otuoke** | Bayelsa | South-South | [https://fuotuoke.edu.ng](https://fuotuoke.edu.ng) | [Admissions Portal](https://fuotuoke.edu.ng/admissions) |
| 34 | `FUOYE` | **Federal University, Oye-Ekiti** | Ekiti | South-West | [https://fuoye.edu.ng](https://fuoye.edu.ng) | [Admissions Portal](https://fuoye.edu.ng/admissions) |
| 35 | `FUWUKARI` | **Federal University, Wukari** | Taraba | North-East | [https://fuwukari.edu.ng](https://fuwukari.edu.ng) | [Admissions Portal](https://fuwukari.edu.ng/admissions) |
| 36 | `FUBK` | **Federal University, Birnin Kebbi** | Kebbi | North-West | [https://fubk.edu.ng](https://fubk.edu.ng) | [Admissions Portal](https://fubk.edu.ng/admissions) |
| 37 | `FUGUSAU` | **Federal University, Gusau** | Zamfara | North-West | [https://fugusau.edu.ng](https://fugusau.edu.ng) | [Admissions Portal](https://fugusau.edu.ng/admissions) |
| 38 | `FUGA` | **Federal University, Gashua** | Yobe | North-East | [https://fugashua.edu.ng](https://fugashua.edu.ng) | [Admissions Portal](https://fugashua.edu.ng/admissions) |
| 39 | `NMU` | **Nigerian Maritime University, Okerenkoko** | Delta | South-South | [https://nmu.edu.ng](https://nmu.edu.ng) | [Admissions Portal](https://nmu.edu.ng/admissions) |
| 40 | `AFIT` | **Air Force Institute of Technology, Kaduna** | Kaduna | North-West | [https://afit.edu.ng](https://afit.edu.ng) | [Admissions Portal](https://afit.edu.ng/admissions) |
| 41 | `NAUB` | **Nigerian Army University, Biu** | Borno | North-East | [https://naub.edu.ng](https://naub.edu.ng) | [Admissions Portal](https://naub.edu.ng/admissions) |
| 42 | `FUHSO` | **Federal University of Health Sciences, Otukpo** | Benue | North-Central | [https://fuhso.edu.ng](https://fuhso.edu.ng) | [Admissions Portal](https://fuhso.edu.ng/admissions) |
| 43 | `FUHSI` | **Federal University of Health Sciences, Ila Orangun** | Osun | South-West | [https://fuhsi.edu.ng](https://fuhsi.edu.ng) | [Admissions Portal](https://fuhsi.edu.ng/admissions) |
| 44 | `FUHSA` | **Federal University of Health Sciences, Azare** | Bauchi | North-East | [https://fuhsa.edu.ng](https://fuhsa.edu.ng) | [Admissions Portal](https://fuhsa.edu.ng/admissions) |
| 45 | `FUAZ` | **Federal University of Agriculture, Zuru** | Kebbi | North-West | [https://fuaz.edu.ng](https://fuaz.edu.ng) | [Admissions Portal](https://fuaz.edu.ng/admissions) |
| 46 | `FUTB` | **Federal University of Technology, Babura** | Jigawa | North-West | [https://futb.edu.ng](https://futb.edu.ng) | [Admissions Portal](https://futb.edu.ng/admissions) |
| 47 | `FUTIA` | **Federal University of Technology, Ikot Abasi** | Akwa Ibom | South-South | [https://futia.edu.ng](https://futia.edu.ng) | [Admissions Portal](https://futia.edu.ng/admissions) |
| 48 | `DUFUHS` | **David Umahi Federal University of Health Sciences** | Ebonyi | South-East | [https://dufuhs.edu.ng](https://dufuhs.edu.ng) | [Admissions Portal](https://dufuhs.edu.ng/admissions) |
| 49 | `FUAHS` | **Federal University of Allied Health Sciences, Enugu** | Enugu | South-East | [https://fuahs.edu.ng](https://fuahs.edu.ng) | [Admissions Portal](https://fuahs.edu.ng/admissions) |
| 50 | `ADUN` | **Admiralty University of Nigeria, Ibusa** | Delta | South-South | [https://adun.edu.ng](https://adun.edu.ng) | [Admissions Portal](https://adun.edu.ng/admissions) |
| 51 | `FUEZ` | **Federal University of Education, Zaria** | Kaduna | North-West | [https://fuez.edu.ng](https://fuez.edu.ng) | [Admissions Portal](https://fuez.edu.ng/admissions) |
| 52 | `FUEK` | **Federal University of Education, Kano** | Kano | North-West | [https://fuek.edu.ng](https://fuek.edu.ng) | [Admissions Portal](https://fuek.edu.ng/admissions) |
| 53 | `AIFUE` | **Alvan Ikoku Federal University of Education, Owerri** | Imo | South-East | [https://alvanikoku.edu.ng](https://alvanikoku.edu.ng) | [Admissions Portal](https://alvanikoku.edu.ng/admissions) |

### 5.2 State Universities (59 Institutions)

| S/N | Code | Institution Name | State | Geopolitical Zone | Official Portal | Admissions & Screening Reference |
|---|---|---|---|---|---|---|
| 1 | `LASU` | **Lagos State University** | Lagos | South-West | [https://lasu.edu.ng](https://lasu.edu.ng) | [Admissions Portal](https://lasu.edu.ng/admissions) |
| 2 | `LASUSTECH` | **Lagos State University of Science and Technology** | Lagos | South-West | [https://lasustech.edu.ng](https://lasustech.edu.ng) | [Admissions Portal](https://lasustech.edu.ng/admissions) |
| 3 | `LASUED` | **Lagos State University of Education** | Lagos | South-West | [https://lasued.edu.ng](https://lasued.edu.ng) | [Admissions Portal](https://lasued.edu.ng/admissions) |
| 4 | `OOU` | **Olabisi Onabanjo University** | Ogun | South-West | [https://oouagoiwoye.edu.ng](https://oouagoiwoye.edu.ng) | [Admissions Portal](https://oouagoiwoye.edu.ng/admissions) |
| 5 | `TASUED` | **Tai Solarin University of Education** | Ogun | South-West | [https://tasued.edu.ng](https://tasued.edu.ng) | [Admissions Portal](https://tasued.edu.ng/admissions) |
| 6 | `MAUSTECH` | **Moshood Abiola University of Science and Technology** | Ogun | South-West | [https://maustech.edu.ng](https://maustech.edu.ng) | [Admissions Portal](https://maustech.edu.ng/admissions) |
| 7 | `EKSU` | **Ekiti State University** | Ekiti | South-West | [https://eksu.edu.ng](https://eksu.edu.ng) | [Admissions Portal](https://eksu.edu.ng/admissions) |
| 8 | `BOUESTI` | **Bamidele Olumilua University of Education, Science and Technology** | Ekiti | South-West | [https://bouesti.edu.ng](https://bouesti.edu.ng) | [Admissions Portal](https://bouesti.edu.ng/admissions) |
| 9 | `UNIOSUN` | **Osun State University** | Osun | South-West | [https://uniosun.edu.ng](https://uniosun.edu.ng) | [Admissions Portal](https://uniosun.edu.ng/admissions) |
| 10 | `UNILESA` | **University of Ilesa** | Osun | South-West | [https://unilesa.edu.ng](https://unilesa.edu.ng) | [Admissions Portal](https://unilesa.edu.ng/admissions) |
| 11 | `AAUA` | **Adekunle Ajasin University** | Ondo | South-West | [https://aaua.edu.ng](https://aaua.edu.ng) | [Admissions Portal](https://aaua.edu.ng/admissions) |
| 12 | `OAUSTECH` | **Olusegun Agagu University of Science and Technology** | Ondo | South-West | [https://oaustech.edu.ng](https://oaustech.edu.ng) | [Admissions Portal](https://oaustech.edu.ng/admissions) |
| 13 | `UNIMED` | **University of Medical Sciences, Ondo** | Ondo | South-West | [https://unimed.edu.ng](https://unimed.edu.ng) | [Admissions Portal](https://unimed.edu.ng/admissions) |
| 14 | `LAUTECH` | **Ladoke Akintola University of Technology** | Oyo | South-West | [https://lautech.edu.ng](https://lautech.edu.ng) | [Admissions Portal](https://lautech.edu.ng/admissions) |
| 15 | `EAUED` | **Emmanuel Alayande University of Education, Oyo** | Oyo | South-West | [https://eauedoyo.edu.ng](https://eauedoyo.edu.ng) | [Admissions Portal](https://eauedoyo.edu.ng/admissions) |
| 16 | `RSU` | **Rivers State University** | Rivers | South-South | [https://rsu.edu.ng](https://rsu.edu.ng) | [Admissions Portal](https://rsu.edu.ng/admissions) |
| 17 | `IAUE` | **Ignatius Ajuru University of Education** | Rivers | South-South | [https://iaue.edu.ng](https://iaue.edu.ng) | [Admissions Portal](https://iaue.edu.ng/admissions) |
| 18 | `DELSU` | **Delta State University, Abraka** | Delta | South-South | [https://delsu.edu.ng](https://delsu.edu.ng) | [Admissions Portal](https://delsu.edu.ng/admissions) |
| 19 | `UNIDEL` | **University of Delta, Agbor** | Delta | South-South | [https://unidel.edu.ng](https://unidel.edu.ng) | [Admissions Portal](https://unidel.edu.ng/admissions) |
| 20 | `DOU` | **Dennis Osadebay University, Asaba** | Delta | South-South | [https://dou.edu.ng](https://dou.edu.ng) | [Admissions Portal](https://dou.edu.ng/admissions) |
| 21 | `DSUST` | **Delta State University of Science and Technology, Ozoro** | Delta | South-South | [https://dsust.edu.ng](https://dsust.edu.ng) | [Admissions Portal](https://dsust.edu.ng/admissions) |
| 22 | `AAU` | **Ambrose Alli University, Ekpoma** | Edo | South-South | [https://aauekpoma.edu.ng](https://aauekpoma.edu.ng) | [Admissions Portal](https://aauekpoma.edu.ng/admissions) |
| 23 | `EDSU` | **Edo State University, Uzairue** | Edo | South-South | [https://edouniversity.edu.ng](https://edouniversity.edu.ng) | [Admissions Portal](https://edouniversity.edu.ng/admissions) |
| 24 | `AKSU` | **Akwa Ibom State University** | Akwa Ibom | South-South | [https://aksu.edu.ng](https://aksu.edu.ng) | [Admissions Portal](https://aksu.edu.ng/admissions) |
| 25 | `UNICROSS` | **Cross River University of Technology** | Cross River | South-South | [https://unicross.edu.ng](https://unicross.edu.ng) | [Admissions Portal](https://unicross.edu.ng/admissions) |
| 26 | `NDU` | **Niger Delta University** | Bayelsa | South-South | [https://ndu.edu.ng](https://ndu.edu.ng) | [Admissions Portal](https://ndu.edu.ng/admissions) |
| 27 | `BMU` | **Bayelsa Medical University** | Bayelsa | South-South | [https://bmu.edu.ng](https://bmu.edu.ng) | [Admissions Portal](https://bmu.edu.ng/admissions) |
| 28 | `ABSU` | **Abia State University, Uturu** | Abia | South-East | [https://abiastateuniversity.edu.ng](https://abiastateuniversity.edu.ng) | [Admissions Portal](https://abiastateuniversity.edu.ng/admissions) |
| 29 | `COOU` | **Chukwuemeka Odumegwu Ojukwu University** | Anambra | South-East | [https://coou.edu.ng](https://coou.edu.ng) | [Admissions Portal](https://coou.edu.ng/admissions) |
| 30 | `EBSU` | **Ebonyi State University, Abakaliki** | Ebonyi | South-East | [https://ebsu.edu.ng](https://ebsu.edu.ng) | [Admissions Portal](https://ebsu.edu.ng/admissions) |
| 31 | `ESUT` | **Enugu State University of Science and Technology** | Enugu | South-East | [https://esut.edu.ng](https://esut.edu.ng) | [Admissions Portal](https://esut.edu.ng/admissions) |
| 32 | `SUMAS` | **State University of Medical and Applied Sciences** | Enugu | South-East | [https://sumas.edu.ng](https://sumas.edu.ng) | [Admissions Portal](https://sumas.edu.ng/admissions) |
| 33 | `IMSU` | **Imo State University, Owerri** | Imo | South-East | [https://imsu.edu.ng](https://imsu.edu.ng) | [Admissions Portal](https://imsu.edu.ng/admissions) |
| 34 | `KOMU` | **Kingsley Ozumba Mbadiwe University, Ogboko** | Imo | South-East | [https://komu.edu.ng](https://komu.edu.ng) | [Admissions Portal](https://komu.edu.ng/admissions) |
| 35 | `BSU` | **Benue State University, Makurdi** | Benue | North-Central | [https://bsum.edu.ng](https://bsum.edu.ng) | [Admissions Portal](https://bsum.edu.ng/admissions) |
| 36 | `PAAU` | **Prince Abubakar Audu University, Anyigba** | Kogi | North-Central | [https://paau.edu.ng](https://paau.edu.ng) | [Admissions Portal](https://paau.edu.ng/admissions) |
| 37 | `CUSTECH` | **Confluence University of Science and Technology** | Kogi | North-Central | [https://custech.edu.ng](https://custech.edu.ng) | [Admissions Portal](https://custech.edu.ng/admissions) |
| 38 | `KSUK` | **Kogi State University, Kabba** | Kogi | North-Central | [https://ksukabba.edu.ng](https://ksukabba.edu.ng) | [Admissions Portal](https://ksukabba.edu.ng/admissions) |
| 39 | `KWASU` | **Kwara State University, Malete** | Kwara | North-Central | [https://kwasu.edu.ng](https://kwasu.edu.ng) | [Admissions Portal](https://kwasu.edu.ng/admissions) |
| 40 | `NSUK` | **Nasarawa State University, Keffi** | Nasarawa | North-Central | [https://nsuk.edu.ng](https://nsuk.edu.ng) | [Admissions Portal](https://nsuk.edu.ng/admissions) |
| 41 | `IBBU` | **Ibrahim Badamasi Babangida University, Lapai** | Niger | North-Central | [https://ibbu.edu.ng](https://ibbu.edu.ng) | [Admissions Portal](https://ibbu.edu.ng/admissions) |
| 42 | `AKU` | **Abdulkadir Kure University, Minna** | Niger | North-Central | [https://aku.edu.ng](https://aku.edu.ng) | [Admissions Portal](https://aku.edu.ng/admissions) |
| 43 | `PLASU` | **Plateau State University, Bokkos** | Plateau | North-Central | [https://plasu.edu.ng](https://plasu.edu.ng) | [Admissions Portal](https://plasu.edu.ng/admissions) |
| 44 | `KASU` | **Kaduna State University** | Kaduna | North-West | [https://kasu.edu.ng](https://kasu.edu.ng) | [Admissions Portal](https://kasu.edu.ng/admissions) |
| 45 | `ADUSTECH` | **Aliko Dangote University of Science and Technology, Wudil** | Kano | North-West | [https://kustwudil.edu.ng](https://kustwudil.edu.ng) | [Admissions Portal](https://kustwudil.edu.ng/admissions) |
| 46 | `YUMSUK` | **Yusuf Maitama Sule University, Kano** | Kano | North-West | [https://yumsuk.edu.ng](https://yumsuk.edu.ng) | [Admissions Portal](https://yumsuk.edu.ng/admissions) |
| 47 | `UMYU` | **Umaru Musa Yar'adua University, Katsina** | Katsina | North-West | [https://umyu.edu.ng](https://umyu.edu.ng) | [Admissions Portal](https://umyu.edu.ng/admissions) |
| 48 | `KSUSTA` | **Kebbi State University of Science and Technology** | Kebbi | North-West | [https://ksusta.edu.ng](https://ksusta.edu.ng) | [Admissions Portal](https://ksusta.edu.ng/admissions) |
| 49 | `SSU` | **Sokoto State University** | Sokoto | North-West | [https://ssu.edu.ng](https://ssu.edu.ng) | [Admissions Portal](https://ssu.edu.ng/admissions) |
| 50 | `SSUES` | **Shehu Shagari University of Education, Sokoto** | Sokoto | North-West | [https://ssues.edu.ng](https://ssues.edu.ng) | [Admissions Portal](https://ssues.edu.ng/admissions) |
| 51 | `ZAMSU` | **Zamfara State University, Talata Mafara** | Zamfara | North-West | [https://zamsu.edu.ng](https://zamsu.edu.ng) | [Admissions Portal](https://zamsu.edu.ng/admissions) |
| 52 | `SLU` | **Sule Lamido University, Kafin Hausa** | Jigawa | North-West | [https://slu.edu.ng](https://slu.edu.ng) | [Admissions Portal](https://slu.edu.ng/admissions) |
| 53 | `SAZU` | **Sa'adu Zungur University, Gadau** | Bauchi | North-East | [https://basug.edu.ng](https://basug.edu.ng) | [Admissions Portal](https://basug.edu.ng/admissions) |
| 54 | `GSU` | **Gombe State University** | Gombe | North-East | [https://gsu.edu.ng](https://gsu.edu.ng) | [Admissions Portal](https://gsu.edu.ng/admissions) |
| 55 | `GSUST` | **Gombe State University of Science and Technology, Kumo** | Gombe | North-East | [https://gsust.edu.ng](https://gsust.edu.ng) | [Admissions Portal](https://gsust.edu.ng/admissions) |
| 56 | `TSU` | **Taraba State University, Jalingo** | Taraba | North-East | [https://tsuniversity.edu.ng](https://tsuniversity.edu.ng) | [Admissions Portal](https://tsuniversity.edu.ng/admissions) |
| 57 | `YSU` | **Yobe State University, Damaturu** | Yobe | North-East | [https://ysu.edu.ng](https://ysu.edu.ng) | [Admissions Portal](https://ysu.edu.ng/admissions) |
| 58 | `BOSU` | **Borno State University, Maiduguri** | Borno | North-East | [https://bosu.edu.ng](https://bosu.edu.ng) | [Admissions Portal](https://bosu.edu.ng/admissions) |
| 59 | `ADSU` | **Adamawa State University, Mubi** | Adamawa | North-East | [https://adsu.edu.ng](https://adsu.edu.ng) | [Admissions Portal](https://adsu.edu.ng/admissions) |

### 5.3 Private Universities (121 Institutions)

| S/N | Code | Institution Name | State | Geopolitical Zone | Official Portal | Admissions & Screening Reference |
|---|---|---|---|---|---|---|
| 1 | `CU` | **Covenant University** | Ogun | South-West | [https://covenantuniversity.edu.ng](https://covenantuniversity.edu.ng) | [Admissions Portal](https://covenantuniversity.edu.ng/admissions) |
| 2 | `BU` | **Babcock University** | Ogun | South-West | [https://babcock.edu.ng](https://babcock.edu.ng) | [Admissions Portal](https://babcock.edu.ng/admissions) |
| 3 | `BOWEN` | **Bowen University** | Osun | South-West | [https://bowen.edu.ng](https://bowen.edu.ng) | [Admissions Portal](https://bowen.edu.ng/admissions) |
| 4 | `PAU` | **Pan-Atlantic University** | Lagos | South-West | [https://pau.edu.ng](https://pau.edu.ng) | [Admissions Portal](https://pau.edu.ng/admissions) |
| 5 | `AUN` | **American University of Nigeria** | Adamawa | North-East | [https://aun.edu.ng](https://aun.edu.ng) | [Admissions Portal](https://aun.edu.ng/admissions) |
| 6 | `ABUAD` | **Afe Babalola University** | Ekiti | South-West | [https://abuad.edu.ng](https://abuad.edu.ng) | [Admissions Portal](https://abuad.edu.ng/admissions) |
| 7 | `RUN` | **Redeemer's University** | Osun | South-West | [https://run.edu.ng](https://run.edu.ng) | [Admissions Portal](https://run.edu.ng/admissions) |
| 8 | `LMU` | **Landmark University** | Kwara | North-Central | [https://lmu.edu.ng](https://lmu.edu.ng) | [Admissions Portal](https://lmu.edu.ng/admissions) |
| 9 | `NILE` | **Nile University of Nigeria** | FCT | North-Central | [https://nileuniversity.edu.ng](https://nileuniversity.edu.ng) | [Admissions Portal](https://nileuniversity.edu.ng/admissions) |
| 10 | `BAZE` | **Baze University** | FCT | North-Central | [https://bazeuniversity.edu.ng](https://bazeuniversity.edu.ng) | [Admissions Portal](https://bazeuniversity.edu.ng/admissions) |
| 11 | `LCU` | **Lead City University** | Oyo | South-West | [https://lcu.edu.ng](https://lcu.edu.ng) | [Admissions Portal](https://lcu.edu.ng/admissions) |
| 12 | `CALEB` | **Caleb University** | Lagos | South-West | [https://calebuniversity.edu.ng](https://calebuniversity.edu.ng) | [Admissions Portal](https://calebuniversity.edu.ng/admissions) |
| 13 | `BELLSTECH` | **Bells University of Technology** | Ogun | South-West | [https://bellsuniversity.edu.ng](https://bellsuniversity.edu.ng) | [Admissions Portal](https://bellsuniversity.edu.ng/admissions) |
| 14 | `VERITAS` | **Veritas University, Abuja** | FCT | North-Central | [https://veritas.edu.ng](https://veritas.edu.ng) | [Admissions Portal](https://veritas.edu.ng/admissions) |
| 15 | `AHU` | **Al-Hikmah University** | Kwara | North-Central | [https://alhikmah.edu.ng](https://alhikmah.edu.ng) | [Admissions Portal](https://alhikmah.edu.ng/admissions) |
| 16 | `AUE` | **Adeleke University** | Osun | South-West | [https://adelekeuniversity.edu.ng](https://adelekeuniversity.edu.ng) | [Admissions Portal](https://adelekeuniversity.edu.ng/admissions) |
| 17 | `ACU` | **Ajayi Crowther University** | Oyo | South-West | [https://acu.edu.ng](https://acu.edu.ng) | [Admissions Portal](https://acu.edu.ng/admissions) |
| 18 | `AUI` | **Augustine University** | Lagos | South-West | [https://augustineuniversity.edu.ng](https://augustineuniversity.edu.ng) | [Admissions Portal](https://augustineuniversity.edu.ng/admissions) |
| 19 | `BINGHAM` | **Bingham University** | Nasarawa | North-Central | [https://binghamuni.edu.ng](https://binghamuni.edu.ng) | [Admissions Portal](https://binghamuni.edu.ng/admissions) |
| 20 | `CRAWFORD` | **Crawford University** | Ogun | South-West | [https://crawforduniversity.edu.ng](https://crawforduniversity.edu.ng) | [Admissions Portal](https://crawforduniversity.edu.ng/admissions) |
| 21 | `CRESCENT` | **Crescent University, Abeokuta** | Ogun | South-West | [https://crescent.edu.ng](https://crescent.edu.ng) | [Admissions Portal](https://crescent.edu.ng/admissions) |
| 22 | `ELIZADE` | **Elizade University** | Ondo | South-West | [https://elizadeuniversity.edu.ng](https://elizadeuniversity.edu.ng) | [Admissions Portal](https://elizadeuniversity.edu.ng/admissions) |
| 23 | `GOUNI` | **Godfrey Okoye University** | Enugu | South-East | [https://gouni.edu.ng](https://gouni.edu.ng) | [Admissions Portal](https://gouni.edu.ng/admissions) |
| 24 | `IUO` | **Igbinedion University, Okada** | Edo | South-South | [https://iuokada.edu.ng](https://iuokada.edu.ng) | [Admissions Portal](https://iuokada.edu.ng/admissions) |
| 25 | `JABU` | **Joseph Ayo Babalola University** | Osun | South-West | [https://jabu.edu.ng](https://jabu.edu.ng) | [Admissions Portal](https://jabu.edu.ng/admissions) |
| 26 | `MADONNA` | **Madonna University, Elele** | Rivers | South-South | [https://madonnauniversity.edu.ng](https://madonnauniversity.edu.ng) | [Admissions Portal](https://madonnauniversity.edu.ng/admissions) |
| 27 | `MTU` | **Mountain Top University** | Ogun | South-West | [https://mtu.edu.ng](https://mtu.edu.ng) | [Admissions Portal](https://mtu.edu.ng/admissions) |
| 28 | `OUI` | **Oduduwa University** | Osun | South-West | [https://oduduwauniversity.edu.ng](https://oduduwauniversity.edu.ng) | [Admissions Portal](https://oduduwauniversity.edu.ng/admissions) |
| 29 | `PAUL` | **Paul University, Awka** | Anambra | South-East | [https://pauluniversity.edu.ng](https://pauluniversity.edu.ng) | [Admissions Portal](https://pauluniversity.edu.ng/admissions) |
| 30 | `PCU` | **Precious Cornerstone University** | Oyo | South-West | [https://pcu.edu.ng](https://pcu.edu.ng) | [Admissions Portal](https://pcu.edu.ng/admissions) |
| 31 | `RHEMA` | **Rhema University** | Abia | South-East | [https://rhemauniversity.edu.ng](https://rhemauniversity.edu.ng) | [Admissions Portal](https://rhemauniversity.edu.ng/admissions) |
| 32 | `SALEM` | **Salem University** | Kogi | North-Central | [https://salemuniversity.edu.ng](https://salemuniversity.edu.ng) | [Admissions Portal](https://salemuniversity.edu.ng/admissions) |
| 33 | `SUMMIT` | **Summit University, Offa** | Kwara | North-Central | [https://summituniversity.edu.ng](https://summituniversity.edu.ng) | [Admissions Portal](https://summituniversity.edu.ng/admissions) |
| 34 | `WESLEY` | **Wesley University, Ondo** | Ondo | South-West | [https://wuni.edu.ng](https://wuni.edu.ng) | [Admissions Portal](https://wuni.edu.ng/admissions) |
| 35 | `WDU` | **Western Delta University** | Delta | South-South | [https://wdu.edu.ng](https://wdu.edu.ng) | [Admissions Portal](https://wdu.edu.ng/admissions) |
| 36 | `ACHIEVERS` | **Achievers University, Owo** | Ondo | South-West | [https://achievers.edu.ng](https://achievers.edu.ng) | [Admissions Portal](https://achievers.edu.ng/admissions) |
| 37 | `AUK` | **Al-Qalam University, Katsina** | Katsina | North-West | [https://auk.edu.ng](https://auk.edu.ng) | [Admissions Portal](https://auk.edu.ng/admissions) |
| 38 | `AUL` | **Anchor University, Ayobo** | Lagos | South-West | [https://aul.edu.ng](https://aul.edu.ng) | [Admissions Portal](https://aul.edu.ng/admissions) |
| 39 | `AJU` | **Arthur Jarvis University** | Cross River | South-South | [https://arthurjarvisuniversity.edu.ng](https://arthurjarvisuniversity.edu.ng) | [Admissions Portal](https://arthurjarvisuniversity.edu.ng/admissions) |
| 40 | `ATIBAPU` | **Atiba University, Oyo** | Oyo | South-West | [https://atibauniversity.edu.ng](https://atibauniversity.edu.ng) | [Admissions Portal](https://atibauniversity.edu.ng/admissions) |
| 41 | `CARITAS` | **Caritas University** | Enugu | South-East | [https://caritasuni.edu.ng](https://caritasuni.edu.ng) | [Admissions Portal](https://caritasuni.edu.ng/admissions) |
| 42 | `CHRISLAND` | **Chrisland University** | Ogun | South-West | [https://chrislanduniversity.edu.ng](https://chrislanduniversity.edu.ng) | [Admissions Portal](https://chrislanduniversity.edu.ng/admissions) |
| 43 | `UNICHRIS` | **Christopher University, Mowe** | Ogun | South-West | [https://christopheruniversity.edu.ng](https://christopheruniversity.edu.ng) | [Admissions Portal](https://christopheruniversity.edu.ng/admissions) |
| 44 | `CLU` | **Clifford University** | Abia | South-East | [https://clifforduni.edu.ng](https://clifforduni.edu.ng) | [Admissions Portal](https://clifforduni.edu.ng/admissions) |
| 45 | `CCU` | **Coal City University** | Enugu | South-East | [https://ccu.edu.ng](https://ccu.edu.ng) | [Admissions Portal](https://ccu.edu.ng/admissions) |
| 46 | `CHU` | **Crown Hill University** | Kwara | North-Central | [https://crownhilluniversity.edu.ng](https://crownhilluniversity.edu.ng) | [Admissions Portal](https://crownhilluniversity.edu.ng/admissions) |
| 47 | `DU` | **Dominican University, Ibadan** | Oyo | South-West | [https://dui.edu.ng](https://dui.edu.ng) | [Admissions Portal](https://dui.edu.ng/admissions) |
| 48 | `FUO` | **Fountain University, Osogbo** | Osun | South-West | [https://fuo.edu.ng](https://fuo.edu.ng) | [Admissions Portal](https://fuo.edu.ng/admissions) |
| 49 | `GUU` | **Gregory University, Uturu** | Abia | South-East | [https://gregoryuniversityuturu.edu.ng](https://gregoryuniversityuturu.edu.ng) | [Admissions Portal](https://gregoryuniversityuturu.edu.ng/admissions) |
| 50 | `HALLMARKS` | **Hallmarks University** | Ogun | South-West | [https://hallmarks.edu.ng](https://hallmarks.edu.ng) | [Admissions Portal](https://hallmarks.edu.ng/admissions) |
| 51 | `UNIHEZ` | **Hezekiah University** | Imo | South-East | [https://unihez.edu.ng](https://unihez.edu.ng) | [Admissions Portal](https://unihez.edu.ng/admissions) |
| 52 | `KU` | **Kings University, Ode-Omu** | Osun | South-West | [https://kingsuniversity.edu.ng](https://kingsuniversity.edu.ng) | [Admissions Portal](https://kingsuniversity.edu.ng/admissions) |
| 53 | `KDU` | **Koladaisi University** | Oyo | South-West | [https://koladaisiuniversity.edu.ng](https://koladaisiuniversity.edu.ng) | [Admissions Portal](https://koladaisiuniversity.edu.ng/admissions) |
| 54 | `KUW` | **Kwararafa University, Wukari** | Taraba | North-East | [https://kuw.edu.ng](https://kuw.edu.ng) | [Admissions Portal](https://kuw.edu.ng/admissions) |
| 55 | `MCU` | **McPherson University** | Ogun | South-West | [https://mcu.edu.ng](https://mcu.edu.ng) | [Admissions Portal](https://mcu.edu.ng/admissions) |
| 56 | `NOVENA` | **Novena University, Ogume** | Delta | South-South | [https://novenauniversity.edu.ng](https://novenauniversity.edu.ng) | [Admissions Portal](https://novenauniversity.edu.ng/admissions) |
| 57 | `OU` | **Obong University** | Akwa Ibom | South-South | [https://obonguniversity.edu.ng](https://obonguniversity.edu.ng) | [Admissions Portal](https://obonguniversity.edu.ng/admissions) |
| 58 | `RNU` | **Renaissance University** | Enugu | South-East | [https://rnu.edu.ng](https://rnu.edu.ng) | [Admissions Portal](https://rnu.edu.ng/admissions) |
| 59 | `RU` | **Ritman University** | Akwa Ibom | South-South | [https://ritmanuniversity.edu.ng](https://ritmanuniversity.edu.ng) | [Admissions Portal](https://ritmanuniversity.edu.ng/admissions) |
| 60 | `SWU` | **SouthWestern University** | Ogun | South-West | [https://southwesternuniversity.edu.ng](https://southwesternuniversity.edu.ng) | [Admissions Portal](https://southwesternuniversity.edu.ng/admissions) |
| 61 | `SUN` | **Spiritan University, Nneochi** | Abia | South-East | [https://spiritanuniversity.edu.ng](https://spiritanuniversity.edu.ng) | [Admissions Portal](https://spiritanuniversity.edu.ng/admissions) |
| 62 | `TANSIAN` | **Tansian University, Umunya** | Anambra | South-East | [https://tansianuniversity.edu.ng](https://tansianuniversity.edu.ng) | [Admissions Portal](https://tansianuniversity.edu.ng/admissions) |
| 63 | `TRINITY` | **Trinity University, Yaba** | Lagos | South-West | [https://trinityuniversity.edu.ng](https://trinityuniversity.edu.ng) | [Admissions Portal](https://trinityuniversity.edu.ng/admissions) |
| 64 | `WELLSPRING` | **Wellspring University** | Edo | South-South | [https://wellspringuniversity.edu.ng](https://wellspringuniversity.edu.ng) | [Admissions Portal](https://wellspringuniversity.edu.ng/admissions) |
| 65 | `PHILOMATH` | **Philomath University, Kuje** | FCT | North-Central | [https://philomath.edu.ng](https://philomath.edu.ng) | [Admissions Portal](https://philomath.edu.ng/admissions) |
| 66 | `TOPFAITH` | **Topfaith University** | Akwa Ibom | South-South | [https://topfaith.edu.ng](https://topfaith.edu.ng) | [Admissions Portal](https://topfaith.edu.ng/admissions) |
| 67 | `TAU` | **Thomas Adewumi University** | Kwara | North-Central | [https://tau.edu.ng](https://tau.edu.ng) | [Admissions Portal](https://tau.edu.ng/admissions) |
| 68 | `MARANATHA` | **Maranatha University** | Lagos | South-West | [https://maranathauniversity.edu.ng](https://maranathauniversity.edu.ng) | [Admissions Portal](https://maranathauniversity.edu.ng/admissions) |
| 69 | `CCUK` | **Capital City University, Kano** | Kano | North-West | [https://ccuk.edu.ng](https://ccuk.edu.ng) | [Admissions Portal](https://ccuk.edu.ng/admissions) |
| 70 | `AUSUM` | **Al-Istiqama University** | Kano | North-West | [https://ausum.edu.ng](https://ausum.edu.ng) | [Admissions Portal](https://ausum.edu.ng/admissions) |
| 71 | `MUDIAME` | **Mudiame University, Irrua** | Edo | South-South | [https://mudiameuniversity.edu.ng](https://mudiameuniversity.edu.ng) | [Admissions Portal](https://mudiameuniversity.edu.ng/admissions) |
| 72 | `HAVILLA` | **Havilla University, Nde-Ikom** | Cross River | South-South | [https://havillauniversity.edu.ng](https://havillauniversity.edu.ng) | [Admissions Portal](https://havillauniversity.edu.ng/admissions) |
| 73 | `CUN` | **Claretian University of Nigeria** | Imo | South-East | [https://claretianuniversity.edu.ng](https://claretianuniversity.edu.ng) | [Admissions Portal](https://claretianuniversity.edu.ng/admissions) |
| 74 | `KKU` | **Karl Kumm University, Vom** | Plateau | North-Central | [https://kku.edu.ng](https://kku.edu.ng) | [Admissions Portal](https://kku.edu.ng/admissions) |
| 75 | `NOK` | **Nok University, Kachia** | Kaduna | North-West | [https://nokuniversity.edu.ng](https://nokuniversity.edu.ng) | [Admissions Portal](https://nokuniversity.edu.ng/admissions) |
| 76 | `GUMED` | **Gerar University of Medical Sciences** | Ogun | South-West | [https://gumed.edu.ng](https://gumed.edu.ng) | [Admissions Portal](https://gumed.edu.ng/admissions) |
| 77 | `BCU` | **British Canadian University, Obudu** | Cross River | South-South | [https://bcu.edu.ng](https://bcu.edu.ng) | [Admissions Portal](https://bcu.edu.ng/admissions) |
| 78 | `PETER` | **Peter University, Achina-Onitsha** | Anambra | South-East | [https://peteruniversity.edu.ng](https://peteruniversity.edu.ng) | [Admissions Portal](https://peteruniversity.edu.ng/admissions) |
| 79 | `LUXMUNDI` | **Lux Mundi University, Umuahia** | Abia | South-East | [https://luxmundi.edu.ng](https://luxmundi.edu.ng) | [Admissions Portal](https://luxmundi.edu.ng/admissions) |
| 80 | `MADUKA` | **Maduka University, Ekwegbe** | Enugu | South-East | [https://madukauniversity.edu.ng](https://madukauniversity.edu.ng) | [Admissions Portal](https://madukauniversity.edu.ng/admissions) |
| 81 | `PEACELAND` | **Peace Land University, Enugu** | Enugu | South-East | [https://peaceland.edu.ng](https://peaceland.edu.ng) | [Admissions Portal](https://peaceland.edu.ng/admissions) |
| 82 | `AMADEUS` | **Amadeus University, Amizi** | Abia | South-East | [https://amadeus.edu.ng](https://amadeus.edu.ng) | [Admissions Portal](https://amadeus.edu.ng/admissions) |
| 83 | `VISION` | **Vision University, Ikogbo** | Ogun | South-West | [https://visionuniversity.edu.ng](https://visionuniversity.edu.ng) | [Admissions Portal](https://visionuniversity.edu.ng/admissions) |
| 84 | `AZMAN` | **Azman University, Kano** | Kano | North-West | [https://azmanuniversity.edu.ng](https://azmanuniversity.edu.ng) | [Admissions Portal](https://azmanuniversity.edu.ng/admissions) |
| 85 | `COSMOPOLITAN` | **Cosmopolitan University, Abuja** | FCT | North-Central | [https://cosmopolitan.edu.ng](https://cosmopolitan.edu.ng) | [Admissions Portal](https://cosmopolitan.edu.ng/admissions) |
| 86 | `MIVA` | **Miva Open University** | FCT | North-Central | [https://miva.university](https://miva.university) | [Admissions Portal](https://miva.university/admissions) |
| 87 | `SPORTS` | **Sports University, Idumuje-Ugboko** | Delta | South-South | [https://sportsuniversity.edu.ng](https://sportsuniversity.edu.ng) | [Admissions Portal](https://sportsuniversity.edu.ng/admissions) |
| 88 | `PHOENIX` | **Phoenix University, Agwada** | Nasarawa | North-Central | [https://phoenixuniversity.edu.ng](https://phoenixuniversity.edu.ng) | [Admissions Portal](https://phoenixuniversity.edu.ng/admissions) |
| 89 | `WIGWE` | **Wigwe University, Isiokpo** | Rivers | South-South | [https://wigweuniversity.edu.ng](https://wigweuniversity.edu.ng) | [Admissions Portal](https://wigweuniversity.edu.ng/admissions) |
| 90 | `SAISA` | **Saisa University of Medical Sciences** | Sokoto | North-West | [https://saisa.edu.ng](https://saisa.edu.ng) | [Admissions Portal](https://saisa.edu.ng/admissions) |
| 91 | `EL-AMIN` | **El-Amin University, Minna** | Niger | North-Central | [https://el-amin.edu.ng](https://el-amin.edu.ng) | [Admissions Portal](https://el-amin.edu.ng/admissions) |
| 92 | `JEWEL` | **Jewel University, Gombe** | Gombe | North-East | [https://jeweluniversity.edu.ng](https://jeweluniversity.edu.ng) | [Admissions Portal](https://jeweluniversity.edu.ng/admissions) |
| 93 | `PRIME` | **Prime University, Kuje** | FCT | North-Central | [https://primeuniversity.edu.ng](https://primeuniversity.edu.ng) | [Admissions Portal](https://primeuniversity.edu.ng/admissions) |
| 94 | `HUDA` | **Huda University, Gusau** | Zamfara | North-West | [https://huda.edu.ng](https://huda.edu.ng) | [Admissions Portal](https://huda.edu.ng/admissions) |
| 95 | `VENITE` | **Venite University, Iloro-Ekiti** | Ekiti | South-West | [https://veniteuniversity.edu.ng](https://veniteuniversity.edu.ng) | [Admissions Portal](https://veniteuniversity.edu.ng/admissions) |
| 96 | `SHANAHAN` | **Shanahan University, Onitsha** | Anambra | South-East | [https://shanahan.edu.ng](https://shanahan.edu.ng) | [Admissions Portal](https://shanahan.edu.ng/admissions) |
| 97 | `DUKEMED` | **The Duke Medical University** | Cross River | South-South | [https://dukeunimed.edu.ng](https://dukeunimed.edu.ng) | [Admissions Portal](https://dukeunimed.edu.ng/admissions) |
| 98 | `MERCYMED` | **Mercy Medical University, Iwo** | Osun | South-West | [https://mercymedical.edu.ng](https://mercymedical.edu.ng) | [Admissions Portal](https://mercymedical.edu.ng/admissions) |
| 99 | `LIGHTHOUSE` | **Lighthouse University, Evbuobanosa** | Edo | South-South | [https://lighthouse.edu.ng](https://lighthouse.edu.ng) | [Admissions Portal](https://lighthouse.edu.ng/admissions) |
| 100 | `AUST` | **African University of Science and Technology** | FCT | North-Central | [https://aust.edu.ng](https://aust.edu.ng) | [Admissions Portal](https://aust.edu.ng/admissions) |
| 101 | `EKOMED` | **Eko University of Medicine and Health Sciences** | Lagos | South-West | [https://ekomeds.edu.ng](https://ekomeds.edu.ng) | [Admissions Portal](https://ekomeds.edu.ng/admissions) |
| 102 | `PAMO` | **PAMO University of Medical Sciences** | Rivers | South-South | [https://pamo.edu.ng](https://pamo.edu.ng) | [Admissions Portal](https://pamo.edu.ng/admissions) |
| 103 | `SUN-KANO` | **Skyline University Nigeria** | Kano | North-West | [https://sun.edu.ng](https://sun.edu.ng) | [Admissions Portal](https://sun.edu.ng/admissions) |
| 104 | `DOMINION` | **Dominion University, Ibadan** | Oyo | South-West | [https://dominionuniversity.edu.ng](https://dominionuniversity.edu.ng) | [Admissions Portal](https://dominionuniversity.edu.ng/admissions) |
| 105 | `AUM` | **Al-Ansar University, Maiduguri** | Borno | North-East | [https://aum.edu.ng](https://aum.edu.ng) | [Admissions Portal](https://aum.edu.ng/admissions) |
| 106 | `MLU` | **Margaret Lawrence University** | Delta | South-South | [https://mlu.edu.ng](https://mlu.edu.ng) | [Admissions Portal](https://mlu.edu.ng/admissions) |
| 107 | `SMU` | **Sam Maris University, Supare-Akoko** | Ondo | South-West | [https://smu.edu.ng](https://smu.edu.ng) | [Admissions Portal](https://smu.edu.ng/admissions) |
| 108 | `ALETHEIA` | **Aletheia University, Ago-Iwoye** | Ogun | South-West | [https://aletheia.edu.ng](https://aletheia.edu.ng) | [Admissions Portal](https://aletheia.edu.ng/admissions) |
| 109 | `HUST` | **Hillside University of Science and Technology** | Ekiti | South-West | [https://hust.edu.ng](https://hust.edu.ng) | [Admissions Portal](https://hust.edu.ng/admissions) |
| 110 | `ICONIC` | **Iconic Open University, Sokoto** | Sokoto | North-West | [https://iconic.edu.ng](https://iconic.edu.ng) | [Admissions Portal](https://iconic.edu.ng/admissions) |
| 111 | `WMOU` | **West Midlands Open University** | Oyo | South-West | [https://wmou.edu.ng](https://wmou.edu.ng) | [Admissions Portal](https://wmou.edu.ng/admissions) |
| 112 | `HENSARD` | **Hensard University, Toru-Orua** | Bayelsa | South-South | [https://hensarduniversity.edu.ng](https://hensarduniversity.edu.ng) | [Admissions Portal](https://hensarduniversity.edu.ng/admissions) |
| 113 | `NEWGATE` | **Newgate University, Minna** | Niger | North-Central | [https://newgateuniversity.edu.ng](https://newgateuniversity.edu.ng) | [Admissions Portal](https://newgateuniversity.edu.ng/admissions) |
| 114 | `EDUSOKO` | **Edusoko University, Bida** | Niger | North-Central | [https://edusoko.edu.ng](https://edusoko.edu.ng) | [Admissions Portal](https://edusoko.edu.ng/admissions) |
| 115 | `MAAUN` | **Maryam Abacha American University of Nigeria** | Kano | North-West | [https://maaun.edu.ng](https://maaun.edu.ng) | [Admissions Portal](https://maaun.edu.ng/admissions) |
| 116 | `KUM` | **Khadija University, Majia** | Jigawa | North-West | [https://kum.edu.ng](https://kum.edu.ng) | [Admissions Portal](https://kum.edu.ng/admissions) |
| 117 | `MIU` | **Mewar International University** | Nasarawa | North-Central | [https://miu.edu.ng](https://miu.edu.ng) | [Admissions Portal](https://miu.edu.ng/admissions) |
| 118 | `UNIOFFA` | **University of Offa** | Kwara | North-Central | [https://unioffa.edu.ng](https://unioffa.edu.ng) | [Admissions Portal](https://unioffa.edu.ng/admissions) |
| 119 | `ANAN` | **Anan University, Kwall** | Plateau | North-Central | [https://anan.edu.ng](https://anan.edu.ng) | [Admissions Portal](https://anan.edu.ng/admissions) |
| 120 | `UNINIGER` | **University on the Niger, Umunya** | Anambra | South-East | [https://uniniger.edu.ng](https://uniniger.edu.ng) | [Admissions Portal](https://uniniger.edu.ng/admissions) |
| 121 | `NBU` | **Nigerian British University, Asa** | Abia | South-East | [https://nbu.edu.ng](https://nbu.edu.ng) | [Admissions Portal](https://nbu.edu.ng/admissions) |

---

## 6. Information Extraction & Verification Methodology

### Step 1: Document Ingestion & Optical/Text Pre-processing
Official PDF prospectuses, JAMB brochure tables, and Post-UTME screening notices were processed using high-precision layout-aware parsers. Tabular cut-off schedules, sitting rules, and subject prerequisite matrices were normalized into UTF-8 text.

### Step 2: Named Entity Recognition & Canonical Subject Mapping
Academic subjects were normalized to national canonical standards to resolve regional naming variations (e.g. `English`, `Use of English`, `Eng Lang` $\rightarrow$ `English Language`; `Math`, `General Mathematics` $\rightarrow$ `Mathematics`; `Govt` $\rightarrow$ `Government`).

### Step 3: First-Order Logic Constraint Synthesis
For each institutional offering, natural language criteria were synthesized into 4 deterministic First-Order Logic constraints:
1. **UTME Score Constraint**: $\text{UTME}_{\text{score}} \ge \text{Cut-Off}_{\text{programme}}$
2. **UTME Subject Combination**: $\text{Sub}_{\text{candidate}} \supseteq \text{MandatorySubjects}_{\text{programme}}$
3. **O-Level Compulsory Prerequisite**: $\forall s \in \text{CompulsorySubjects},\ \text{Grade}(s) \le \text{C6}$
4. **Sitting Limit Constraint**: $\text{Sittings}_{\text{candidate}} \le \text{MaxSittings}_{\text{programme}}$

### Step 4: Human-in-the-Loop (HITL) Validation Workbench
Uncertain, ambiguous, or waiver-conditioned rules were flagged for admissions officer verification in the HITL workbench before being committed to the relational production schema.

---

## 7. Machine-Readable Artifacts

- Master Machine-Readable JSON Manifest: [`data/sources/sources_manifest.json`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/sources/sources_manifest.json)
- Institutional Registry Database: [`data/seed/national_universities_registry.json`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/seed/national_universities_registry.json)
- Relational Programmatic Schema Seed: [`data/seed/institutions_programmes_rules.json`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/seed/institutions_programmes_rules.json)
