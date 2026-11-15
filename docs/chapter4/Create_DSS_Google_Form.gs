/**
 * Google Apps Script to Automatically Create the University Admission DSS
 * Usability, SUS & TAM Evaluation Survey in Google Forms.
 *
 * Research Project:
 * Development of a Hybridised Constraint-Based and NLP-Driven
 * Decision Support System for University Admission
 *
 * Candidate: Daramola Ayobami (Matric No: 253640)
 * Supervisor: Professor Daramola, Oladunni
 * Department of Computer Science / Faculty of Computing, University of Ibadan
 *
 * HOW TO RUN THIS SCRIPT (Takes ~15 seconds):
 * 1. Open your browser and go to: https://script.google.com
 * 2. Click "+ New project" (top left).
 * 3. Delete any code in Code.gs and paste the entire contents of this file.
 * 4. Click the Save icon (floppy disk) or press Ctrl+S / Cmd+S.
 * 5. In the toolbar, ensure "createDSSGoogleForm" is selected in the function dropdown,
 *    then click "Run".
 * 6. Google will prompt for review permissions ("Authorization Required") - click
 *    "Review Permissions", select your Google account, click "Advanced", then
 *    "Go to Untitled project (unsafe)" and "Allow". (This grants permission to create
 *    a Form and Sheet in your own Google Drive).
 * 7. View the "Execution log" at the bottom: it will display:
 *    - The Edit URL (to manage the form)
 *    - The Public Respondent URL (to share with participants)
 *    - The Google Sheet URL (where responses are collected in real-time)
 *    - The Direct CSV Export URL (to feed into sync_and_analyse_user_study.py)
 */

function createDSSGoogleForm() {
  var title = "University Admission Decision Support System (DSS) — Usability & Acceptance Evaluation";
  
  var form = FormApp.create(title);
  
  form.setDescription(
    "MSc Software Engineering Research Study\n" +
    "Title: Development of a Hybridised Constraint-Based and NLP-Driven Decision Support System for University Admission\n" +
    "Institution: University of Ibadan, Faculty of Computing\n\n" +
    "PURPOSE:\n" +
    "This research evaluation measures genuine adult users' perceived usability, usefulness, ease of use, transparency, " +
    "and intention to use the developed University Admission Decision Support System (DSS).\n\n" +
    "DISCLAIMER & PRIVACY:\n" +
    "• This is an academic research prototype; outputs evaluate published regulatory guidelines and do not constitute an official university admission offer.\n" +
    "• Participation is 100% voluntary and anonymous.\n" +
    "• DO NOT submit any personally identifying information (names, emails, passwords, student IDs, or actual private academic records).\n" +
    "• Only individuals aged 18 or older are eligible to complete this questionnaire."
  );
  
  form.setAllowResponseEdits(false);
  form.setCollectEmail(false);
  form.setIsQuiz(false);
  form.setProgressBar(true);
  form.setShowLinkToRespondAgain(false);

  // =========================================================================
  // SECTION 1: ELIGIBILITY & VOLUNTARY INFORMED CONSENT
  // =========================================================================
  // Page break for Section 2 (Participant Profile)
  var pageProfile = form.addPageBreakItem()
    .setTitle("Section A: Participant Profile")
    .setHelpText("Please tell us about your background and the device you used to interact with the DSS.");

  // Consent Question with logic branching
  var consentItem = form.addMultipleChoiceItem();
  consentItem.setTitle("Informed Consent & Age Verification (18+)")
    .setHelpText("Do you confirm that you are aged 18 or older and consent voluntarily to participate in this anonymous research evaluation?")
    .setRequired(true);

  var consentYes = consentItem.createChoice(
    "Yes, I confirm I am 18+ and voluntarily consent to participate",
    FormApp.PageNavigationType.CONTINUE
  );
  var consentNo = consentItem.createChoice(
    "No, I do not consent / I am under 18 (Exit survey)",
    FormApp.PageNavigationType.SUBMIT
  );
  consentItem.setChoices([consentYes, consentNo]);

  // =========================================================================
  // SECTION 2: PARTICIPANT BACKGROUND
  // =========================================================================
  form.addTextItem()
    .setTitle("Anonymous Participant Code (Optional)")
    .setHelpText("If assigned a study ID (e.g., P01, RESP-12), enter it here. Otherwise, leave blank.")
    .setRequired(false);

  form.addMultipleChoiceItem()
    .setTitle("1. Primary Stakeholder Role")
    .setHelpText("Select the category that best describes your primary perspective.")
    .setChoiceValues([
      "Prospective University Applicant (18+)",
      "Current Undergraduate Student",
      "Postgraduate Student / Academic Researcher",
      "University Admission Officer / Academic Staff",
      "Secondary School Counsellor / Parent / Other Adult"
    ])
    .setRequired(true);

  form.addMultipleChoiceItem()
    .setTitle("2. Primary Device Used to Interact with the DSS")
    .setHelpText("Select the device you used during the evaluation session.")
    .setChoiceValues([
      "Laptop or Desktop Computer",
      "Smartphone (Mobile Device)",
      "Tablet"
    ])
    .setRequired(true);

  form.addMultipleChoiceItem()
    .setTitle("3. Familiarity with Nigerian University Admission Requirements")
    .setHelpText("How familiar are you with JAMB brochure guidelines, UTME subject combinations, and O'Level credit rules?")
    .setChoiceValues([
      "Beginner (Little or no prior experience)",
      "Intermediate (Some familiarity with JAMB/WAEC guidelines)",
      "Experienced (Very familiar with departmental cutoff rules and brochure policies)"
    ])
    .setRequired(true);

  // =========================================================================
  // SECTION 3: PRACTICAL TASKS WALKTHROUGH
  // =========================================================================
  var pageTasks = form.addPageBreakItem()
    .setTitle("Section B: Hands-On Evaluation Tasks")
    .setHelpText("Before answering the questionnaire, please attempt the following 3 practical tasks using fictional or trial profile credentials on the DSS.");

  var taskChoices = [
    "Completed independently",
    "Completed with guidance / assistance",
    "Partially completed",
    "Could not complete",
    "Not attempted"
  ];

  form.addMultipleChoiceItem()
    .setTitle("Task 1: Profile Entry & Eligibility Assessment")
    .setHelpText("Selected an institution and programme, supplied UTME score, 4 UTME subjects, sitting count, and 5 O'Level grades, then ran the eligibility check.")
    .setChoiceValues(taskChoices)
    .setRequired(true);

  form.addMultipleChoiceItem()
    .setTitle("Task 2: Verdict & Reasoning Inspection")
    .setHelpText("Reviewed the rendered status verdict banner (Eligible / Ineligible / Indeterminate), inspected requirement deficiency chips (if any), and expanded the statutory citation audit trace.")
    .setChoiceValues(taskChoices)
    .setRequired(true);

  form.addMultipleChoiceItem()
    .setTitle("Task 3: Alternative Programme Exploration / Profile Adjustment")
    .setHelpText("Adjusted a subject/grade to observe decision changes OR inspected suggested feasible alternative degree programmes.")
    .setChoiceValues(taskChoices)
    .setRequired(true);

  // =========================================================================
  // SECTION 4: SYSTEM USABILITY SCALE (SUS) — BROOKE (1996)
  // =========================================================================
  var pageSUS = form.addPageBreakItem()
    .setTitle("Section C: System Usability Scale (SUS)")
    .setHelpText(
      "Standard 10-item System Usability Scale (Brooke, 1996).\n" +
      "Please respond to all 10 statements based on your experience with the DSS.\n" +
      "Rating Scale: 1 = Strongly Disagree | 2 = Disagree | 3 = Neutral | 4 = Agree | 5 = Strongly Agree"
    );

  var susItems = [
    { title: "SUS 1. I think that I would like to use this system frequently." },
    { title: "SUS 2. I found the system unnecessarily complex." },
    { title: "SUS 3. I thought the system was easy to use." },
    { title: "SUS 4. I think that I would need the support of a technical person to be able to use this system." },
    { title: "SUS 5. I found the various functions in this system were well integrated." },
    { title: "SUS 6. I thought there was too much inconsistency in this system." },
    { title: "SUS 7. I would imagine that most people would learn to use this system very quickly." },
    { title: "SUS 8. I found the system very cumbersome to use." },
    { title: "SUS 9. I felt very confident using the system." },
    { title: "SUS 10. I needed to learn a lot of things before I could get going with this system." }
  ];

  for (var i = 0; i < susItems.length; i++) {
    form.addScaleItem()
      .setTitle(susItems[i].title)
      .setBounds(1, 5)
      .setLabels("Strongly Disagree", "Strongly Agree")
      .setRequired(true);
  }

  // =========================================================================
  // SECTION 5: TECHNOLOGY ACCEPTANCE MODEL (TAM) & TRUST ITEMS
  // =========================================================================
  var pageTAM = form.addPageBreakItem()
    .setTitle("Section D: Technology Acceptance Model (TAM) & System Trust")
    .setHelpText(
      "Project-adapted Technology Acceptance Model items (Davis, 1989) evaluating Perceived Usefulness (PU), " +
      "Perceived Ease of Use (PEOU), Transparency & Trust (TR), and Behavioural Intention to Use (BI).\n" +
      "Rating Scale: 1 = Strongly Disagree | 2 = Disagree | 3 = Neutral | 4 = Agree | 5 = Strongly Agree"
    );

  var tamItems = [
    {
      code: "PU1",
      subscale: "Perceived Usefulness",
      text: "PU1. The DSS helps me verify stated university admission requirements efficiently."
    },
    {
      code: "PU2",
      subscale: "Perceived Usefulness",
      text: "PU2. The alternative-programme recommendations help explore viable courses when primary criteria are not met."
    },
    {
      code: "PU3",
      subscale: "Perceived Usefulness",
      text: "PU3. Using the DSS substantially reduces the time spent searching through dense admission brochures."
    },
    {
      code: "PEOU1",
      subscale: "Perceived Ease of Use",
      text: "PEOU1. Entering UTME scores and WAEC/NECO grades into the wizard interface is straightforward."
    },
    {
      code: "PEOU2",
      subscale: "Perceived Ease of Use",
      text: "PEOU2. Navigating between assessment steps and the eligibility results is smooth and clear."
    },
    {
      code: "TR1",
      subscale: "Transparency & Trust",
      text: "TR1. The natural-language explanations clearly communicate why the system rendered its eligibility verdict."
    },
    {
      code: "TR2",
      subscale: "Transparency & Trust",
      text: "TR2. The statutory policy citations (brochure section, institution, year) increase confidence in the decision."
    },
    {
      code: "TR3",
      subscale: "Transparency & Trust",
      text: "TR3. The interface makes it immediately clear when criteria are unverified or information is missing (Indeterminate state)."
    },
    {
      code: "BI1",
      subscale: "Behavioural Intention",
      text: "BI1. I would consider using this DSS for admission guidance before submitting an official university application."
    }
  ];

  for (var j = 0; j < tamItems.length; j++) {
    form.addScaleItem()
      .setTitle(tamItems[j].text)
      .setHelpText("Construct: " + tamItems[j].subscale)
      .setBounds(1, 5)
      .setLabels("Strongly Disagree", "Strongly Agree")
      .setRequired(true);
  }

  // =========================================================================
  // SECTION 6: QUALITATIVE FEEDBACK
  // =========================================================================
  var pageFeedback = form.addPageBreakItem()
    .setTitle("Section E: Qualitative Feedback")
    .setHelpText("Optional open-ended comments to help us improve the system design.");

  form.addParagraphTextItem()
    .setTitle("1. What features did you find most helpful or intuitive?")
    .setHelpText("e.g., speed, grade dropdowns, explanation drawer, recommendation cards, etc.")
    .setRequired(false);

  form.addParagraphTextItem()
    .setTitle("2. What was confusing, cumbersome, or missing?")
    .setHelpText("e.g., terminology, grade errors, mobile layout, missing subjects, etc.")
    .setRequired(false);

  form.addParagraphTextItem()
    .setTitle("3. What one improvement would enhance the DSS most?")
    .setRequired(false);

  // =========================================================================
  // LINK TO GOOGLE SPREADSHEET FOR REAL-TIME RESPONSE LOGGING
  // =========================================================================
  var sheetTitle = "DSS_Usability_SUS_TAM_Survey_Responses";
  var ss = SpreadsheetApp.create(sheetTitle);
  form.setDestination(FormApp.DestinationType.SPREADSHEET, ss.getId());

  var editUrl = form.getEditUrl();
  var pubUrl = form.getPublishedUrl();
  var sheetUrl = ss.getUrl();
  var csvExportUrl = "https://docs.google.com/spreadsheets/d/" + ss.getId() + "/export?format=csv";

  Logger.log("\n=================================================================");
  Logger.log("✅ GOOGLE FORM CREATED SUCCESSFULLY!");
  Logger.log("=================================================================");
  Logger.log("Form Title: " + form.getTitle());
  Logger.log("Form Edit / Manage URL:\n" + editUrl);
  Logger.log("-----------------------------------------------------------------");
  Logger.log("Public Respondent URL (Share this with participants):\n" + pubUrl);
  Logger.log("-----------------------------------------------------------------");
  Logger.log("Google Sheet URL (Real-time responses):\n" + sheetUrl);
  Logger.log("-----------------------------------------------------------------");
  Logger.log("Direct CSV Export URL (For sync_and_analyse_user_study.py):\n" + csvExportUrl);
  Logger.log("=================================================================\n");

  return {
    formId: form.getId(),
    editUrl: editUrl,
    publishedUrl: pubUrl,
    sheetId: ss.getId(),
    sheetUrl: sheetUrl,
    csvExportUrl: csvExportUrl
  };
}
