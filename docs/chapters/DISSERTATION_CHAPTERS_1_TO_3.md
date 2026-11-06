# Dissertation Chapters One, Two, and Three: Authoritative Methodological Text

**Project**: Development of a Hybridised Constraint-Based and Natural Language Processing Driven Decision Support System for University Admission  
**Author**: Daramola Ayobami  
**Degree**: Master of Science (MSc) in Software Engineering  
**Department**: Department of Software Engineering, Faculty of Computing, University of Ibadan, Nigeria  

---

# CHAPTER ONE: INTRODUCTION

## 1.1 Background to the Study
Decision-making in public and organisational settings often involves evaluating several interrelated conditions before an acceptable conclusion can be reached. Some decisions are highly structured because the relevant rules and procedures are clearly defined, while others depend substantially on human interpretation and judgement. Between these categories are semi-structured decisions, in which certain components can be formalised and processed computationally, while others still require human oversight. Simon (1960) identified this distinction as fundamental to understanding how information systems can support decision-making. Gorry and Scott Morton (1971) subsequently developed the idea further by showing how computer-based systems could address the structured elements of a decision problem while assisting human users with the less structured elements.

Decision Support Systems (DSS) emerged as interactive computer-based systems designed to improve the quality and consistency of decision-making without removing the authority of the responsible human decision-maker. They support users by combining data, documents, analytical models, and formalised knowledge to evaluate alternatives (Power, 2002). DSS may be data-driven, model-driven, document-driven, communication-driven or knowledge-driven, depending on the resources used to produce decision support. The proposed system is principally knowledge-driven because admission requirements will be represented as formal rules against which candidate profiles can be evaluated. It also incorporates document-driven functions because those rules must first be identified and structured from admission brochures, prospectuses and related policy materials.

Within education, DSS have been applied to academic advising, learning analytics, student performance monitoring, institutional planning, and administrative decision-making. Zawacki-Richter et al. (2019) identified profiling and prediction, assessment and evaluation, adaptive systems, and intelligent tutoring as major areas of artificial intelligence application in higher education. These developments demonstrate that educational technologies are increasingly capable of providing personalised support rather than merely storing student records. Nevertheless, many educational systems remain institution-facing, concentrating on administrative processing after students have already entered an application or enrolment process.

University admissions represent a suitable context for DSS because they combine explicit eligibility criteria with broader institutional selection considerations. In Nigeria, undergraduate applicants commonly need to satisfy UTME subject and score requirements, relevant O-Level subject and grade conditions, and published institution- or programme-specific screening requirements. JAMB admission guidelines establish a national framework within which participating institutions conduct their admission exercises, while institutions may publish additional conditions for particular programmes (Joint Admissions and Matriculation Board [JAMB], 2021). Eligibility may therefore depend on the interaction of several variables, including the candidate’s selected UTME subjects, examination score, O-Level subjects and grades, number of sittings, intended programme and institution.

The existence of admission information does not necessarily make its application straightforward. Relevant requirements may be distributed across JAMB brochures, institutional prospectuses, screening notices and departmental publications. These documents may use different formats and may be revised between admission cycles. Candidates and guidance counsellors must therefore locate the relevant provisions, distinguish between compulsory requirements and preference-related criteria, interpret exceptions, and determine how multiple rules apply to an individual profile. Research on guidance and counselling in Nigerian secondary schools also points to challenges involving professional capacity, resources and programme implementation, suggesting that counsellors may benefit from supplementary technological support rather than being replaced by it (Ibrahim et al., 2024; Sahabi et al., 2024).

Previous technological interventions demonstrate the feasibility of computerising aspects of the Nigerian admission process. Aigbe (2008) developed a web-based neural-network model for admission and placement, while Samuel and Rabi (2023) designed the Automated Admission Ranking Information System to assist institutional admission committees in retrieving and ranking applicant data. Ozuruonye and Jibril (2024) also developed an online admission management system for the Abia State College of Education (Technical). More recently, Nnodi and Eze (2026) proposed a machine-learning course-recommendation system for Nigerian secondary-school students. These studies contribute to admissions administration, ranking, and recommendation; however, their principal focus is not on a unified candidate-facing system that evaluates a prospective applicant’s complete profile against verified programme- and institution-specific requirements before an application is made.

Natural Language Processing (NLP) offers methods for identifying useful information from textual policy documents and natural-language user queries. Transformer-based models such as BERT can be fine-tuned for tasks including entity recognition and text classification (Devlin et al., 2019). In the proposed context, NLP may assist in recognising institutions, programmes, subjects, grades, score thresholds and conditional expressions contained in admission documents. General-purpose Large Language Models also offer accessible conversational interfaces, but their probabilistic outputs create reliability concerns in rule-governed settings. Foundation models may reproduce weaknesses inherited from their training data, while hallucination research shows that such models can generate plausible but unsupported information (Bommasani et al., 2021; Huang et al., 2023). Consequently, a language model should not serve as the sole mechanism for deciding whether a candidate satisfies an admission rule.

Constraint-based reasoning provides a complementary mechanism for formal eligibility assessment. A Constraint Satisfaction Problem represents a decision through variables, their permissible values and the conditions that valid solutions must satisfy (Rossi et al., 2006). Admission variables such as UTME score, selected subjects, O-Level grades, number of sittings, programme and institution can therefore be evaluated against formally encoded requirements. Once the applicable rules have been correctly extracted, verified, and stored, a constraint engine can apply them consistently and identify which conditions are satisfied or violated. Soft or valued constraints may additionally support the ranking of alternative programmes or institutions, while hard requirements remain mandatory.

The complementary capabilities of NLP and constraint-based reasoning therefore provide the basis for the proposed hybrid DSS. NLP will support the extraction and structuring of admission rules from heterogeneous policy documents and the interpretation of candidate queries, while human reviewers will validate extracted rules before their activation in the policy knowledge base. The constraint engine will then evaluate candidate profiles deterministically against the approved rules and generate traceable explanations of its conclusions. The proposed system is consequently intended to support pre-application eligibility assessment and informed programme selection, not to predict or determine final admission decisions. Its development responds to the need for a candidate-facing system that combines accessible natural-language interaction with formal, policy-grounded and auditable admission guidance.

## 1.2 Statement of the Problem
Admission into Nigerian universities is governed by several interrelated requirements that candidates must satisfy before they can be considered for a particular programme. These requirements may include the appropriate UTME subject combination, relevant O-Level subjects and grades, minimum score thresholds, permitted sitting arrangements, and institution- or programme-specific screening conditions. JAMB provides the national admission framework, while participating institutions may apply additional published requirements within that framework. Eligibility therefore depends on the combined application of several rules rather than on examination score alone.

The main problem is that the information required to determine eligibility is distributed across JAMB brochures, university prospectuses, screening notices, and departmental publications. These sources are not ordinarily organised as a single, candidate-specific, machine-readable rule base. Applicants and guidance counsellors must therefore locate, interpret, and combine provisions from different documents before deciding whether a candidate’s profile satisfies the requirements of a particular programme and institution. Variations in terminology, document structure, and admission cycle increase the possibility that relevant conditions may be misunderstood, overlooked, or applied using outdated information.

This creates a pre-application guidance gap. A candidate may select an unsuitable UTME subject combination or apply for a programme without possessing a compulsory O-Level subject, an acceptable grade, or another published requirement. Such an error may render the candidate ineligible for the selected programme, even if other qualifications are satisfactory. Guidance counsellors remain important in helping students make informed choices, but studies on guidance and counselling in Nigerian secondary schools identify ongoing limitations in professional provision, resources, training, and programme implementation. These limitations indicate the need for a supplementary decision-support tool that can help candidates and counsellors apply admission requirements consistently.

Existing Nigerian admission technologies have not fully resolved this problem. Earlier systems have largely focused on institutional functions such as application management, placement, screening, and applicant ranking. Aigbe developed a web-based admissions and placement model, while Samuel and Rabi designed the Automated Admission Ranking Information System to help admission committees retrieve and rank applicant records. Although these systems improve institutional processing, they are not primarily designed to provide candidate-facing eligibility validation before an application is submitted. Similarly, machine-learning course-recommendation systems may suggest suitable programmes based on a candidate’s profile, but such recommendations do not establish that all compulsory admission conditions have been satisfied.

General-purpose Large Language Models may offer accessible conversational guidance, but they are not reliable as the sole mechanism for enforcing admission rules. Their responses are generated probabilistically and may contain unsupported, outdated, or inaccurate information. Research on foundation models shows that limitations in broadly trained models can be transferred to downstream applications, while hallucination studies demonstrate that fluent responses are not always factually correct. In a rule-governed admission context, such uncertainty is problematic because an apparently plausible answer may still misrepresent a compulsory requirement.

The unresolved problem is therefore the absence of a unified, candidate-facing Decision Support System capable of converting admission policies into validated computational rules, evaluating an individual candidate profile against the applicable requirements, and explaining the basis of the resulting eligibility determination. This study addresses that gap through a hybrid approach that combines Natural Language Processing for policy-rule extraction with constraint-based reasoning for deterministic and traceable eligibility assessment. The proposed system is intended to support informed pre-application decisions and the identification of appropriate alternatives, while leaving final admission and selection decisions to JAMB and the participating institutions.

## 1.3 Aim and Objectives of the Study

### 1.3.1 Aim of the Study
The aim of this study is to design, implement, and evaluate a hybrid Decision Support System that integrates Natural Language Processing and constraint-based reasoning to provide accurate, verifiable, explainable, and candidate-facing admission guidance for Nigerian secondary-school leavers navigating UTME, O-Level, and publicly available institutional admission requirements.

### Specific Objectives
The study seeks to:
1. develop an NLP-based method for extracting, normalising, and formally representing admission requirements from JAMB brochures, official O-Level guidance, university prospectuses, screening guidelines, and departmental admission documents;
2. design and implement an integrated hybrid Decision Support System that evaluates candidate profiles against the validated admission constraints and provides eligibility verdicts, policy-grounded explanations, and suitable alternative programme or institution recommendations through a web-based interface; and
3. evaluate the performance and usability of the proposed system by comparing its extraction accuracy, eligibility-decision accuracy, consistency, response time, explanation quality, and user acceptance with expert-validated determinations and selected LLM-based tools.

## 1.4 Research Questions
The study will be guided by the following research questions:
1. How accurately can Natural Language Processing techniques extract admission entities and rules from JAMB brochures, official O-Level guidance, university prospectuses, screening guidelines, and departmental admission documents?
2. How can the extracted admission requirements be normalised and represented as structured, machine-readable constraints?
3. How can the validated policy knowledge base and constraint-based reasoning engine be integrated into a web-based Decision Support System for candidate-facing eligibility assessment?
4. To what extent can the proposed system provide accurate eligibility verdicts, traceable explanations, and appropriate recommendations for alternative programmes or institutions?
5. How does the proposed hybrid system compare with expert-validated determinations and selected LLM-based tools in terms of accuracy, consistency, response time, explanation quality, usability, and user trust?

## 1.5 Significance of the Study
This study is significant to prospective Nigerian university applicants because it is expected to provide clearer pre-application guidance on UTME subject combinations, O-Level requirements, score thresholds, and institution-specific admission conditions. By comparing a candidate’s profile with verified policy rules, the proposed system may help identify eligibility gaps before an application is made and suggest appropriate alternatives where necessary.

The study may also support secondary-school guidance counsellors by providing a structured, policy-grounded tool for checking programme and institutional requirements. This could improve the consistency of admission guidance and reduce dependence on memory, informal advice, or manual searches across several documents. The system is intended to complement, rather than replace, professional counselling.

For JAMB and participating universities, the research may demonstrate the value of organising admission policies in a structured, machine-readable, and traceable form. Improved pre-application guidance could also encourage better alignment between applicants’ qualifications and their programme choices, although the system will not replace institutional screening or final admission decisions.

Academically, the study contributes to research on explainable Decision Support Systems and neuro-symbolic Artificial Intelligence by combining NLP-based policy extraction with deterministic constraint reasoning. The resulting framework, knowledge base, and evaluation approach may also support future research in other rule-governed educational processes.

## 1.6 Justification of the Study
This study is justified by the need for more reliable pre-application guidance in the Nigerian university admissions process. Although admission requirements are published by JAMB and individual institutions, candidates often need to consult several documents to determine whether they meet the conditions for a particular programme. The resulting process is time-consuming and depends heavily on the candidate’s ability to correctly interpret subject combinations, grade requirements, score thresholds, sitting conditions, and institutional variations. Official admission guidance therefore exists, but it is not always presented in a form that supports personalised and immediate eligibility assessment.

Existing technological approaches do not fully address this need. Nigerian admission systems have largely focused on application processing, placement, ranking, or course recommendation rather than candidate-facing validation before application (Aigbe, 2008; Samuel & Rabi, 2023). Similarly, conversational tools and general-purpose Large Language Models can make information easier to access, but their probabilistic outputs may include unsupported or inaccurate responses, making them unsuitable as the sole basis for a high-stakes eligibility decision (Bommasani et al., 2021; Huang et al., 2023).

A purely rule-based system would provide more consistent evaluation, but manually converting numerous, frequently updated policy documents into formal rules would be difficult to maintain. Natural Language Processing is therefore appropriate for identifying and structuring admission information from unstructured and semi-structured documents, while constraint-based reasoning is suitable for evaluating validated rules consistently and transparently. Combining both approaches allows language processing flexibility to be separated from the formal logic of eligibility determination.

The study is therefore necessary because it addresses both the information-extraction and rule-enforcement problems within a single architecture. The proposed hybrid DSS is expected to provide policy-grounded guidance that is more accessible than manual document searches and more auditable than unstructured AI responses. Its development is also appropriate within a Design Science Research framework because the study seeks not only to examine an existing problem but to design and evaluate a practical computational artefact for addressing it.

## 1.7 Scope of the Study
This study focuses on developing a web-based hybrid Decision Support System for pre-application guidance in the Nigerian university admissions process. The system is intended primarily for secondary-school leavers, prospective university applicants, guidance counsellors, and authorised educational administrators.

Geographically, the study is limited to Nigeria. Institutionally, it covers selected universities that participate in the JAMB-administered undergraduate admission system. The prototype will not attempt to represent every Nigerian university or programme; its coverage will depend on the availability of current and verifiable admission documents.

Functionally, the system will assess candidate eligibility using published UTME subject requirements, O-Level subjects and grades, minimum score conditions, sitting requirements, and publicly available institution- or programme-specific screening rules. It will also provide explanations of satisfied and violated conditions and, where applicable, suggest alternative programme or institution options that better match the candidate’s profile.

Technically, the study covers the use of Natural Language Processing to extract and structure admission rules from documents such as JAMB brochures, university prospectuses, screening guidelines, and departmental admission requirements. Extracted rules will undergo human validation before being stored in a structured policy knowledge base. Constraint-based reasoning will then be used to evaluate candidate profiles against the approved rules, while a web interface will support user interaction and the delivery of explanations.

The study is restricted to undergraduate university admission. It excludes postgraduate programmes, polytechnics, colleges of education, scholarships, professional certifications, and admission systems outside Nigeria. It will not predict a candidate’s probability of admission, determine final admission outcomes, or model unpublished institutional discretion. It will also not replace JAMB, university screening procedures, or professional guidance counselling.

The scope is therefore limited to policy-grounded pre-application eligibility assessment and decision support based on publicly available and human-validated admission requirements.

## 1.8 Limitations of the Study
The study is subject to limitations arising from the nature of the admission documents used to construct the policy knowledge base. Relevant requirements may be published in heterogeneous formats, including PDF, HTML, scanned tables, and plain text, with differences in terminology, structure, and level of detail across institutions. These variations may complicate document preprocessing and rule extraction.

The Natural Language Processing component may also produce extraction errors when processing ambiguous clauses, programme-specific exceptions, abbreviations, or poorly structured documents. Consequently, extracted rules cannot be activated automatically without verification. Human review, confidence thresholds, entity normalisation, and schema validation will therefore be incorporated to reduce the risk of incorrect constraint encoding.

Another limitation concerns policy volatility. JAMB guidelines, institutional screening conditions, score thresholds, and departmental requirements may change between admission cycles. The accuracy of the system will therefore depend on the availability of current authoritative documents and the timely updating of the knowledge base. Each encoded rule will retain its source and effective date to support traceability and version control.

The prototype will cover selected universities and programmes rather than the entire Nigerian university system. Its results may therefore not be generalisable to all institutions, programmes, or future admission cycles. In addition, the system will assess eligibility only on the basis of published requirements; it will not account for unpublished institutional discretion, competition for available places, quota administration, or other factors affecting final selection. An eligible verdict will consequently indicate compliance with the encoded rules, not a guarantee of admission.

Finally, the evaluation may be limited by the number and composition of experts and prospective applicants available for testing. Measures such as explanation quality, usability, trust, and satisfaction may also involve subjective judgement. Standardised evaluation criteria and comparison with manually verified cases will be used to improve the reliability of the findings.

## 1.9 Definition of Terms
- **Admission Eligibility**: The extent to which a candidate satisfies the published requirements for consideration for a specific programme in a particular institution.
- **Candidate Profile**: The structured set of information used to assess eligibility, including UTME score and subjects, O-Level subjects and grades, number of sittings, intended programme, institution, and entry route.
- **Constraint**: A formal rule that specifies the conditions a candidate profile must satisfy, such as a minimum score, a compulsory subject, a required grade, or a permitted number of sittings.
- **Constraint-Based Reasoning**: The process of evaluating a candidate profile against a set of formally encoded admission rules in order to determine whether the applicable conditions are satisfied.
- **Constraint Satisfaction Problem**: A computational model comprising variables, their possible values, and constraints that specify acceptable combinations of those values.
- **Decision Support System**: A computer-based system that assists users in making informed decisions by combining data, rules, models, documents, and explanations without replacing human authority.
- **Deterministic Evaluation**: A form of rule processing in which the same validated input and policy version always produce the same result.
- **Educationally Less Developed States**: States recognised within the Nigerian admission framework as eligible for particular consideration under applicable admission policies.
- **Eligibility Explanation**: A plain-language account of the rules a candidate has satisfied or violated and the policy source on which the decision is based.
- **Entity Extraction**: The identification of relevant items from admission documents or user queries, such as institutions, programmes, subjects, grades, and score thresholds.
- **Entity Normalisation**: The process of mapping different names, abbreviations, or spellings to a standard identifier in the policy knowledge base.
- **Hybrid Decision Support System**: A DSS that combines NLP-based language processing with symbolic constraint reasoning to interpret admission policies and assess eligibility.
- **Knowledge Base**: A structured and versioned repository containing human-validated admission rules, their sources, effective dates, and associated programme and institution information.
- **Large Language Model**: A neural language model trained on large text collections to generate or interpret natural language, but whose outputs are probabilistic rather than guaranteed to comply with a formal policy base.
- **Natural Language Processing**: The use of computational techniques to analyse, interpret, and structure information contained in human language.
- **Near-Miss Analysis**: The process of identifying alternative programmes or institutions for which a candidate meets most, but not necessarily all, of the relevant conditions.
- **Neuro-Symbolic Artificial Intelligence**: An approach that combines neural methods for language or pattern processing with symbolic methods for formal reasoning.
- **O-Level Requirement**: A published condition concerning the subjects, grades, and number of sittings accepted for admission into a programme.
- **Policy-Grounded Explanation**: An explanation that links an eligibility result to a specific validated admission rule and its authoritative source.
- **Post-UTME**: An institution-specific screening or assessment process conducted after UTME, where applicable.
- **Programme–Institution Pair**: A specific combination of an academic programme and the university offering it, against which a candidate’s eligibility is evaluated.
- **Rule Extraction**: The process of identifying and converting admission requirements from policy documents into structured, machine-readable representations.
- **Slot Filling**: The process of identifying required information in a user’s natural-language query and populating predefined fields in the candidate profile.
- **Unified Tertiary Matriculation Examination**: The examination administered by JAMB for candidates seeking admission into Nigerian tertiary institutions.
- **Valued Constraint Satisfaction Problem**: An extension of a standard CSP in which different constraint violations are assigned costs or weights to support ranking and alternative recommendations.

---

# CHAPTER TWO: LITERATURE REVIEW

*(Sections 2.1 to 2.8 provide the Conceptual Review, Theoretical Review, Conceptual Framework, Empirical Review, Synthesis of Reviewed Studies, and Research Gap.)*

### Key Conceptual Anchors:
- **Herbert Simon’s Decision-Making Model** (Intelligence, Design, Choice).
- **Gorry & Scott Morton’s Decision Support Framework** (Semi-structured decisions, partial automation of structured rules).
- **Constraint Satisfaction Theory** (Variables, Domains, Hard Constraints, Kleene Tri-State Logic).
- **Neuro-Symbolic AI**: Decoupling probabilistic NLP extraction from deterministic constraint solving.

---

# CHAPTER THREE: METHODOLOGY

## 3.1 Overview of the Chapter
This chapter presents the methodology adopted for the design, implementation, and evaluation of the proposed Hybridised Constraint-Based and Natural Language Processing Driven Decision Support System for Nigerian university admission guidance. The methodology is organised to reflect the three principal objectives of the study: system design, implementation, and testing. The research is positioned within Design Science Research because the central outcome is a computational artefact developed and evaluated to address an identified decision-support problem (Hevner et al., 2004).

The methodology separates probabilistic language processing from deterministic eligibility reasoning. Natural Language Processing is used to identify and structure admission requirements, while only human-validated rules are activated in the policy knowledge base and evaluated by the constraint engine.

## 3.2 Research Model and Framework
The proposed system adopts a hybrid neuro-symbolic framework in which natural language-processing techniques support policy knowledge acquisition and symbolic constraint reasoning supports formal eligibility assessment. The framework contains two complementary processing paths:
1. Transforms authoritative admission documents into validated, machine-readable rules.
2. Captures and validates a candidate's academic profile.

Both paths converge at the constraint-reasoning engine, which evaluates the candidate against the applicable programme-institution requirements.

## 3.4 Algorithms and Computational Methods
1. **NLP-Based Policy Extraction (Section 3.4.1)**: Implemented through the Hugging Face Transformers ecosystem, supported by spaCy and rule-based text processing. Contextual representations encode admission entities, relations, and rule candidates with extraction-confidence values.
2. **Normalisation and Human Validation (Section 3.4.2)**: Canonical mapping of variants to standard identifiers; schema validation; human review gating rule activation.
3. **Constraint-Based Eligibility Evaluation (Section 3.4.3)**: Constraint Satisfaction Problem $\text{CSP} = \langle X, D, C \rangle$. Decision verdict function:
   $$E(P, q) = \begin{cases} 1, & \text{if all applicable hard constraints are satisfied} \\ 0, & \text{if at least one applicable hard constraint is violated} \\ U, & \text{if eligibility cannot be determined from available data} \end{cases}$$
4. **Alternative Recommendation and Explanation (Section 3.4.4)**: Filtered to $A(P) = \{ q \mid E(P, q) = 1 \}$; ranked using soft preferences (faculty similarity, score buffer headroom, institution affinity).

## 3.5 Implementation Strategy & Technology Stack
- **Backend**: Python 3.10+, FastAPI.
- **NLP Component**: Hugging Face Transformers, spaCy, and Python text processing utilities.
- **Database**: PostgreSQL (SQLAlchemy ORM) storing institutions, programmes, policy documents, policy versions, rules, and candidate assessments.
- **Reasoning**: Python explicit rule predicates and constraint solving.
- **Frontend**: React or Next.js.
- **Versioning**: Each rule references source document and policy version; updates create new policy versions rather than overwriting.

## 3.6 Performance Evaluation Strategy (Authoritative Benchmark Protocols)
- **3.6.1 Functional and Integration Testing**: Component and data-flow validation.
- **3.6.2 NLP Extraction Evaluation**: Precision, Recall, and F1-score on manually annotated policy text; exact-match accuracy for complete rule records.
- **3.6.3 Eligibility-Decision Evaluation**: Evaluated with expert-validated candidate cases. Accuracy, precision, recall, F1-score, and confusion matrix for eligible and ineligible cases; indeterminate cases analysed separately.
- **3.6.4 Consistency, Response Time, and Explanation Quality**:
  - *Consistency*: Repeated assessments under identical conditions yielding identical verdicts and rule traces.
  - *Response Time*: Profile submission to result presentation (microsecond solver latency vs end-to-end API response time).
  - *Explanation Quality*: Traceability, correctness, clarity, relevance, and usefulness.
- **3.6.5 User Evaluation**: Empirical study across prospective candidates, guidance counsellors, and admissions officers assessing Perceived Usefulness, Ease of Use, Clarity, Confidence, Satisfaction, and Willingness to Use (SUS and TAM instruments).
- **3.6.6 Comparative Evaluation with Selected LLM Tools**: Comparison with general-purpose LLMs (e.g. GPT-4o, Gemini) across identical admission scenarios assessing correctness, consistency across repeated prompts, unsupported policy claims (hallucination rate), explanation traceability, and latency.

