#!/usr/bin/env python3
"""Generates all static HTML pages for the Ragan Consulting Solutions site
(Life Sciences regulatory consulting + talent staffing positioning)."""

import os

OUT_DIR = "/home/claude/ragan-site"

PHONE = "+1 (848) 248-3098"
PHONE_HREF = "tel:+18482483098"
EMAIL = "support@raganconsultingsolutions.com"
ADDRESS_LINE1 = "10119 Valley Forge Circle Unit 119"
ADDRESS_LINE2 = "King Of Prussia, PA 19406"

SERVICES = {
    "capa-fda-consent-decree": {
        "title": "CAPA Management & FDA Consent Decree",
        "icon": "icon-capa.svg",
        "card_desc": "Specialized support for CAPA programs and FDA Consent Decree or Warning Letter remediation.",
        "intro": "We help medical device companies design, execute, and sustain effective Corrective and Preventive Action (CAPA) programs and provide specialized support for organizations navigating the high-stakes demands of an FDA Consent Decree or Warning Letter remediation.",
        "groups": [
            {
                "heading": "CAPA Management",
                "items": [
                    ("CAPA System Design & Optimization", "We assess your existing CAPA process against FDA 21 CFR Part 820 and ISO 13485 requirements and implement improvements that ensure problems are identified, investigated, resolved, and prevented systemically."),
                    ("Root Cause Analysis (RCA) Facilitation", "We lead structured root cause investigations using proven methodologies including Fishbone/Ishikawa, 5-Why, Fault Tree Analysis, and Is/Is Not to identify true root causes rather than symptoms."),
                    ("CAPA Documentation & Closure", "We develop thorough, defensible CAPA records that document problem statements, root causes, corrective actions, effectiveness checks, and closure criteria in a format that satisfies regulatory scrutiny."),
                    ("Effectiveness Verification", "We design and execute effectiveness check plans to confirm that implemented actions have eliminated the root cause and prevented recurrence, a common area of FDA observation."),
                    ("CAPA Backlog Remediation", "We triage, prioritize, and close aged or stalled CAPAs, reducing backlog and restoring confidence in your quality system."),
                    ("CAPA Training", "We train your quality and operational teams on best practices for initiating, investigating, and closing CAPAs to build internal capability and reduce repeat findings."),
                ],
            },
            {
                "heading": "FDA Consent Decree & Warning Letter Remediation",
                "items": [
                    ("Gap Assessment & Remediation Planning", "We conduct a thorough assessment against the specific requirements outlined in your Consent Decree or Warning Letter and develop a prioritized, actionable remediation plan with clear ownership and timelines."),
                    ("Third-Party Expert Support", "We provide the independent expertise and documentation that FDA and court-appointed experts require, helping you demonstrate credible, sustainable corrective action."),
                    ("System-Wide Quality Remediation", "We lead comprehensive remediation of quality system elements including design controls, complaint handling, supplier quality, production controls, and records management to meet the elevated scrutiny of a Consent Decree environment."),
                    ("FDA Communication & Submission Support", "We assist in preparing responses to FDA, including Written Responses to Warning Letters, status reports to Consent Decree monitors, and certification packages required for resumed operations."),
                    ("Sustainable Compliance Infrastructure", "We don't just fix the immediate problem. We help you build the quality culture, processes, and metrics needed to maintain compliance long after the Consent Decree is lifted."),
                ],
            },
        ],
        "why_it_matters": "A poorly managed CAPA system is one of the most frequently cited FDA observations and a leading indicator of deeper quality system failures. For companies under a Consent Decree, the stakes are even higher: operations may be restricted, product may be detained, and reputational damage can be severe. Effective, well-documented remediation is the only path back to full operational status and restored regulatory standing.",
        "who_we_serve": "We work with medical device manufacturers facing FDA Warning Letters, Consent Decrees, import alerts, and 483 observations, as well as companies proactively strengthening their CAPA systems before the next inspection.",
    },
    "fda-483-warning-letter": {
        "title": "FDA 483 & Warning Letter Response",
        "icon": "icon-warning-letter.svg",
        "card_desc": "Strategic, credible response support when you've received an FDA Form 483 or Warning Letter.",
        "intro": "Receiving an FDA Form 483 or Warning Letter is one of the most time-sensitive and consequential events a medical device company can face. We provide experienced, strategic support to help you craft responses that are credible, thorough, and demonstrate genuine commitment to sustainable compliance, giving you the best possible outcome with FDA.",
        "groups": [
            {
                "heading": "What We Offer",
                "items": [
                    ("Rapid Response Planning", "Time is critical. We engage quickly to assess the observations or violations cited, help you understand FDA's concerns in context, and develop a structured response strategy before your deadline."),
                    ("483 Response Development", "We prepare well-organized, technically sound responses to FDA Form 483 observations that acknowledge the findings, provide immediate corrective actions taken, and commit to systemic longer-term remediation, reducing the likelihood of escalation to a Warning Letter."),
                    ("Warning Letter Response Development", "We draft comprehensive Warning Letter responses that address each cited violation with specificity, outline your corrective action plan with realistic timelines, and communicate a clear path to full compliance in the formal tone FDA expects."),
                    ("Root Cause Analysis Support", "We lead the investigation behind each observation to identify true root causes, ensuring your response reflects genuine understanding of what went wrong, not just surface-level fixes that FDA will see through."),
                    ("Corrective Action Planning", "We develop detailed, prioritized corrective action plans that map directly to each observation, with defined owners, milestones, and effectiveness verification criteria."),
                    ("Quality System Gap Remediation", "Beyond the response itself, we help you close the underlying quality system gaps that led to the findings, so your commitments to FDA are backed by real, verifiable change."),
                    ("Mock Inspection & Inspection Readiness", "Following a 483 or Warning Letter, we help prepare your team for the inevitable reinspection by conducting mock audits, coaching personnel, and ensuring your remediated systems are ready for scrutiny."),
                    ("Ongoing FDA Communication Support", "We assist with follow-up correspondence, status updates, and any additional information requests from FDA throughout the remediation process."),
                ],
            },
        ],
        "why_it_matters": "FDA expects 483 responses within 15 business days, and Warning Letter responses within 15 working days, leaving little time for a poorly coordinated or inadequate reply. A weak response can accelerate escalation, trigger import alerts, result in product seizure, or lead to a Consent Decree. A strong, well-documented response signals to FDA that your organization takes compliance seriously and has the capability to self-correct, which is exactly what regulators want to see.",
        "who_we_serve": "We support medical device manufacturers of all sizes, from startups facing their first inspection to established companies managing complex, multi-site Warning Letters. Whether you need end-to-end response management or expert review of a draft already in progress, we are ready to help.",
    },
    "supplier-quality": {
        "title": "Supplier Quality",
        "icon": "icon-supplier.svg",
        "card_desc": "Establish and maintain robust supplier quality programs that meet ISO 13485 requirements.",
        "intro": "We help medical device companies establish and maintain robust supplier quality programs that meet the rigorous requirements of ISO 13485. Our services ensure your supply chain supports product safety, regulatory compliance, and consistent quality outcomes.",
        "groups": [
            {
                "heading": "What We Offer",
                "items": [
                    ("Supplier Qualification & Approval", "We develop and implement supplier evaluation processes, including risk-based qualification criteria, to ensure your approved supplier list (ASL) meets ISO 13485 requirements."),
                    ("Supplier Audits", "Our team conducts onsite and remote supplier audits to assess quality system compliance, process capability, and regulatory readiness."),
                    ("Supplier Quality Agreements", "We draft and review quality agreements that clearly define responsibilities, quality expectations, and regulatory obligations between your organization and your suppliers."),
                    ("Incoming Inspection Programs", "We design receiving inspection procedures and sampling plans appropriate to your supplier risk profile and product criticality."),
                    ("Supplier Performance Monitoring", "We establish KPIs, scorecards, and reevaluation processes to continuously monitor supplier performance and drive improvement."),
                    ("Corrective Action Support (SCAR)", "We manage supplier corrective action requests and verify effectiveness to resolve nonconformances and prevent recurrence."),
                    ("Supply Chain Risk Management", "We identify and mitigate supply chain risks that could impact product quality, delivery, or regulatory compliance."),
                ],
            },
        ],
        "why_it_matters": "ISO 13485 places direct responsibility on medical device manufacturers for the quality of purchased products and services. A well-managed supplier quality program reduces risk, prevents nonconformances, and demonstrates due diligence to regulators, including FDA, Notified Bodies, and other global authorities.",
        "who_we_serve": "We support medical device manufacturers, contract manufacturers, and suppliers at any stage, from initial certification to audit readiness and ongoing compliance maintenance.",
    },
}

SERVICES["design-controls"] = {
    "title": "Design Controls",
    "icon": "icon-design-controls.svg",
    "card_desc": "QMSR & ISO 13485 design control expertise spanning the full development lifecycle.",
    "intro": "ISO 13485 Section 7.3 governs Design and Development controls for medical devices. The intent is to ensure that products are systematically designed, reviewed, verified, and validated before release. We help organizations build and execute design control programs that satisfy regulators and stand up under audit.",
    "groups": [
        {
            "heading": "QMSR & ISO 13485 Design Controls \u2014 Key Stages",
            "items": [
                ("Planning (7.3.2)", "Define design phases, review/verification/validation activities, responsibilities, and interfaces between groups involved in design."),
                ("Inputs (7.3.3)", "Document functional, performance, regulatory, and safety requirements that the design must satisfy. Inputs must be reviewed for adequacy."),
                ("Outputs (7.3.4)", "Produce documented results (drawings, specs, procedures) that can be verified against inputs, including acceptance criteria and safety-critical characteristics."),
                ("Review (7.3.5)", "Conduct formal, planned reviews at defined stages to evaluate whether design results meet requirements and identify problems. Records must be maintained."),
                ("Verification (7.3.6)", "Confirm that design outputs meet design inputs, in other words, did we build it right. Must be documented with results and conclusions."),
                ("Validation (7.3.7)", "Confirm that the final device meets user needs and intended use under defined operating conditions, in other words, did we build the right thing. Includes clinical evaluation where applicable."),
                ("Transfer (7.3.8)", "Ensure design outputs are translated into production specifications before full manufacturing begins."),
                ("Changes (7.3.9)", "Any design changes must be identified, reviewed, verified or validated as appropriate, and approved before implementation."),
                ("Design History File (DHF)", "All of the above must be documented and maintained in a DHF, or equivalent record structure, to demonstrate compliance throughout the product lifecycle."),
            ],
        },
    ],
    "why_it_matters": "The overarching goal is traceability, from user need to design input to design output to verification to validation, so that every requirement is demonstrably met before the device reaches the market. Gaps in design controls are among the most common and consequential FDA and Notified Body findings.",
    "who_we_serve": "We support medical device manufacturers building new products, transferring legacy designs, or remediating design history files in advance of audits, submissions, or due diligence reviews.",
}

SERVICES["risk-management"] = {
    "title": "Risk Management",
    "icon": "icon-risk.svg",
    "card_desc": "ISO 14971 risk management programs built into your product lifecycle, not bolted on.",
    "intro": "We help medical device companies build and maintain comprehensive risk management programs that satisfy the requirements of ISO 14971, the internationally recognized standard for risk management applied to medical devices.",
    "groups": [
        {
            "heading": "What We Offer",
            "items": [
                ("Risk Management Planning", "We develop risk management plans tailored to your device, defining scope, responsibilities, acceptability criteria, and the overall risk management process for your product lifecycle."),
                ("Hazard Identification & Risk Analysis", "We facilitate structured risk analysis activities including FMEA, FTA, and preliminary hazard analysis to systematically identify hazards, hazardous situations, and sequences of events that could lead to harm."),
                ("Risk Evaluation & Estimation", "We help you estimate and evaluate risks using your defined criteria, ensuring decisions are documented, defensible, and aligned with state-of-the-art expectations."),
                ("Risk Control Implementation", "We guide the selection and documentation of risk control measures in accordance with the ISO 14971 hierarchy, and verify their effectiveness through testing and analysis."),
                ("Residual Risk & Benefit-Risk Analysis", "We support the evaluation of residual risks, overall residual risk acceptability, and benefit/risk determinations required for regulatory submissions and design files."),
                ("Risk Management File Development", "We compile and organize your risk management file to ensure it is complete, traceable, and audit-ready for FDA, Notified Bodies, and other regulatory authorities."),
                ("Post-Market Surveillance Integration", "We connect your risk management process to post-market surveillance activities, ensuring real-world data feeds back into your risk file and supports ongoing lifecycle risk reviews."),
            ],
        },
    ],
    "why_it_matters": "ISO 14971 compliance is a prerequisite for CE marking under EU MDR, FDA 510(k) and PMA submissions, and global market access. Regulators expect risk management to be proactive, systematic, and woven throughout the entire product lifecycle, not treated as a one-time checkbox. A strong risk management program protects patients, reduces liability, and accelerates regulatory approval.",
    "who_we_serve": "We work with medical device manufacturers, startups, and contract development organizations across all device classifications, from concept and design through postmarket surveillance and product updates.",
}

SERVICES["complaint-handling-pms"] = {
    "title": "Complaint Handling & PMS",
    "icon": "icon-complaint.svg",
    "card_desc": "Compliant complaint handling and post-market surveillance systems aligned to FDA, ISO 13485, and EU MDR.",
    "intro": "We help medical device companies build and maintain compliant, effective complaint handling and postmarket surveillance systems that meet FDA, ISO 13485, and EU MDR requirements, transforming real-world product data into actionable quality and safety intelligence.",
    "groups": [
        {
            "heading": "Complaint Handling",
            "items": [
                ("Complaint System Design & Implementation", "We design complaint handling procedures and workflows that meet the requirements of 21 CFR Part 820, ISO 13485, and EU MDR, ensuring complaints are captured, evaluated, and closed in a consistent, audit-ready manner."),
                ("Complaint Intake & Triage", "We establish clear criteria for what constitutes a complaint and how to distinguish complaints from general inquiries, to prioritize investigations based on severity and regulatory reportability."),
                ("MDR & Vigilance Reportability Determination", "We evaluate complaints for Medical Device Report (MDR) reportability under 21 CFR 803 and EU Vigilance reporting obligations, ensuring timely and accurate submissions to regulatory authorities."),
                ("Complaint Investigation Support", "We conduct or facilitate thorough complaint investigations, including root cause analysis, trend evaluation, and documentation that satisfies both internal quality standards and external regulatory expectations."),
                ("Complaint Backlog Remediation", "We triage and close aged complaint records, reducing compliance risk in advance of audits or inspections."),
            ],
        },
        {
            "heading": "Post-Market Surveillance (PMS)",
            "items": [
                ("PMS Plan Development", "We develop proactive, risk-based PMS plans aligned with ISO 13485 and EU MDR expectations, defining data sources, collection methods, evaluation methods, and reporting outputs."),
                ("Post-Market Surveillance Reports (PMSR) & PSURs", "We author Post-Market Surveillance Reports and Periodic Safety Update Reports (PSURs) required under EU MDR, synthesizing complaint data, literature, registry data, and field performance into a comprehensive safety narrative."),
                ("Post-Market Clinical Follow-Up (PMCF)", "We support the design and execution of PMCF plans and reports that demonstrate ongoing clinical performance and safety for your device."),
                ("Trend Analysis & Signal Detection", "We analyze complaint, service, and field data to identify emerging trends and safety signals, enabling proactive risk management before issues escalate to recalls or regulatory action."),
                ("Field Safety Corrective Action (FSCA) Support", "We assist in evaluating the need for field safety corrective actions and recalls, and support the planning, execution, and regulatory notification process."),
                ("PMS & QMS Integration", "We connect your postmarket surveillance outputs to your risk management file, CAPA system, and design controls, creating a closed-loop quality system that continuously improves product safety and performance."),
            ],
        },
    ],
    "why_it_matters": "Complaint handling and postmarket surveillance are among the most frequently cited areas in FDA inspections and EU MDR technical file reviews. Beyond regulatory compliance, well-functioning PMS is your earliest warning system for product safety issues, protecting patients, reducing liability, and preserving your brand. Under EU MDR, PMS requirements are significantly more rigorous than under the previous MDD, making expert support more important than ever.",
    "who_we_serve": "We partner with medical device manufacturers at every stage, from companies building their first complaint handling system to established organizations remediating PMS gaps ahead of EU MDR technical file reviews or FDA inspections.",
}

SERVICES["validation-iqoqpq-csv"] = {
    "title": "Validation (IQ/OQ/PQ) and CSV",
    "icon": "icon-validation.svg",
    "card_desc": "Process, equipment, and computer system validation aligned to FDA 21 CFR Part 820, ISO 13485, and GAMP 5.",
    "intro": "We help medical device companies plan, execute, and document validation activities that demonstrate your processes, equipment, and computer systems perform consistently and as intended, meeting the requirements of FDA 21 CFR Part 820, ISO 13485, and GAMP 5 guidelines.",
    "groups": [
        {
            "heading": "Process & Equipment Validation (IQ/OQ/PQ)",
            "items": [
                ("Validation Master Planning", "We develop Validation Master Plans (VMPs) that define your overall validation strategy, scope, responsibilities, risk-based prioritization, and documentation standards across your facility and product lines."),
                ("Installation Qualification (IQ)", "We verify and document that equipment and systems are installed correctly, in accordance with manufacturer specifications, approved drawings, and facility requirements."),
                ("Operational Qualification (OQ)", "We establish and execute test protocols confirming that equipment and processes operate within defined limits and perform as intended under anticipated operating conditions."),
                ("Performance Qualification (PQ)", "We demonstrate through documented evidence that processes and equipment consistently produce results meeting predetermined acceptance criteria under real-world production conditions."),
                ("Process Validation", "We support validation of manufacturing processes, including sterilization, molding, welding, coating, and packaging, using prospective, concurrent, or retrospective approaches as appropriate."),
                ("Cleaning & Sterilization Validation", "We design and execute validation protocols for cleaning processes and sterilization methods (EO, gamma, steam, eBeam) to meet FDA and ISO 11135/11137 requirements."),
                ("Test Method Validation", "We validate analytical and inspection methods to ensure your measurement systems are accurate, repeatable, and suitable for their intended use."),
            ],
        },
        {
            "heading": "Computer System Validation (CSV)",
            "items": [
                ("CSV Strategy & Planning", "We develop CSV plans aligned with GAMP 5 risk-based approaches and FDA 21 CFR Part 11, categorizing systems by complexity and criticality to focus validation effort where it matters most."),
                ("Software & System Validation", "We validate computerized systems used in manufacturing, quality, and laboratory environments, including ERP, MES, LIMS, and eQMS platforms, with complete documentation packages."),
                ("21 CFR Part 11 Compliance", "We assess and remediate electronic records and electronic signature (ERES) compliance gaps in your computerized systems, ensuring audit trail, access control, and data integrity requirements are met."),
                ("Data Integrity Assessments", "We evaluate your systems and processes against ALCOA+ principles (Attributable, Legible, Contemporaneous, Original, Accurate) to identify and address data integrity vulnerabilities before they become regulatory findings."),
                ("Validation of Off-the-Shelf (OTS) Software", "We help validate approaches for commercial off-the-shelf software, developing User Requirement Specifications (URS), traceability matrices, and test scripts appropriate to the system's GxP impact."),
                ("Revalidation & Change Control Support", "We manage revalidation impact assessments and revalidation activities triggered by equipment changes, software upgrades, facility moves, or process modifications."),
            ],
        },
    ],
    "why_it_matters": "Validation is a cornerstone of FDA and ISO 13485 compliance and a frequent focus of inspections and audits. Inadequate validation documentation is a leading cause of 483 observations, Warning Letters, and product quality failures. A well-executed validation program not only satisfies regulators, it reduces process variability, prevents costly deviations, and gives your organization confidence in every product that leaves your facility.",
    "who_we_serve": "We support medical device manufacturers, contract manufacturers, and laboratory operations that need experienced validation expertise, whether launching a new process, qualifying new equipment, implementing a new software system, or remediating existing validation gaps.",
}

SERVICES["merger-acquisition-integration"] = {
    "title": "Merger & Acquisition Integration",
    "icon": "icon-merger.svg",
    "card_desc": "Quality and regulatory due diligence and integration support across the M&A lifecycle.",
    "intro": "Medical device mergers, acquisitions, and divestitures carry significant quality and regulatory risk that can directly impact deal value, integration timelines, and postclosure standing. We provide specialized quality and regulatory expertise to help buyers, sellers, and investors make informed decisions and execute seamless transitions.",
    "groups": [
        {
            "heading": "Pre-Transaction Due Diligence",
            "items": [
                ("Quality System Due Diligence", "We conduct an independent assessment of the target company's quality management system against FDA 21 CFR Part 820, ISO 13485, and applicable global standards, identifying gaps, risks, and liabilities that could affect deal valuation or require post-close remediation investment."),
                ("Regulatory Compliance Assessment", "We evaluate the target's regulatory history, including FDA inspection records, Warning Letters, 483 observations, consent decrees, import alerts, and global compliance standing, surfacing material risks before the deal closes."),
                ("Product Portfolio Review", "We assess the regulatory status of the target's product portfolio, including 510(k), PMA, and CE marking status, technical file completeness, and the viability of maintaining or transferring existing approvals."),
                ("Risk Quantification & Remediation Scoping", "We translate quality and regulatory findings into actionable summaries and cost estimates for remediation, giving deal teams and leadership the information needed to negotiate terms, structure escrow, or make go/no-go decisions."),
            ],
        },
        {
            "heading": "Post-Transaction Integration & Separation",
            "items": [
                ("QMS Integration Planning & Execution", "We lead the integration of acquired quality management systems with the parent organization's QMS framework, harmonizing procedures, records, and quality infrastructure while maintaining continuity of regulatory compliance."),
                ("Site & Product Transfer Support", "We manage the quality and regulatory workstreams associated with manufacturing site transfers, product line migrations, and supply chain transitions, including design history file transfers, process revalidation, and regulatory notification obligations."),
                ("Divestiture Readiness", "We prepare quality systems, technical documentation, and quality files for clean separation, ensuring the divested entity or product line is positioned for a smooth handoff with full regulatory continuity."),
                ("Regulatory Transfer & Notification Management", "We manage the transfer of FDA registrations, device listings, 510(k) clearances, PMAs, and CE certificates, coordinating with FDA, Notified Bodies, and international authorities to maintain uninterrupted market access throughout the transaction."),
                ("Standalone Quality Infrastructure Build", "We lead structured remediation programs to address quality and regulatory gaps needed to operate as an independent, fully compliant medical device company from day one."),
                ("Post-Close Remediation Program Management", "We lead and implement the quality management infrastructure identified during due diligence, managing timelines, resources, and deliverables to resolve issues efficiently and restore full compliance."),
            ],
        },
    ],
    "why_it_matters": "Quality and regulatory issues are among the most common sources of deal risk in medical device transactions, yet frequently underestimated or discovered too late. Unresolved compliance gaps can trigger FDA enforcement actions, delay product approvals, restrict manufacturing operations, and erode the value of a deal post-close. Conversely, a well-executed deal with a clean compliance profile commands greater confidence from buyers and sellers and accelerates your path to value.",
    "who_we_serve": "We work with medical device companies, private equity firms, investment banks, and corporate development teams on the buy side, sell side, and postclose integration, across transactions of all sizes and complexity levels.",
}

SERVICES["eu-mdr-compliance"] = {
    "title": "EU MDR Compliance",
    "icon": "icon-eumdr.svg",
    "card_desc": "Gap assessments, technical documentation, and transition support for the EU Medical Device Regulation.",
    "intro": "We help medical device companies navigate the complexity of the EU Medical Device Regulation (EU MDR 2017/745), from initial gap assessments and technical file development to ongoing postmarket obligations. Whether you are transitioning legacy MDD-certified devices or bringing new products to the European market, we provide the expertise to get you there efficiently and compliantly.",
    "groups": [
        {
            "heading": "What We Offer",
            "items": [
                ("EU MDR Gap Assessment", "We conduct a comprehensive assessment of your current quality system, technical documentation, and clinical evidence against EU MDR requirements, delivering a prioritized remediation roadmap with clear timelines and resource needs."),
                ("Technical Documentation Development", "We author and compile the full technical documentation package required under EU MDR Annexes II and III, including device descriptions, design and manufacturing information, performance and safety data, and postmarket surveillance documentation."),
                ("Clinical Evaluation Reports (CER)", "We develop rigorous Clinical Evaluation Reports in accordance with EU MDR Article 61 and MEDDEV 2.7/1 Rev. 4, systematically reviewing equivalence claims and clinical evidence approaches that meet Notified Body expectations."),
                ("Post-Market Surveillance & PMCF", "We develop compliant PMS plans, Post-Market Surveillance Reports (PMSR), Periodic Safety Update Reports (PSURs), and Post-Market Clinical Follow-Up (PMCF) plans and reports, among the most demanding new requirements under EU MDR."),
                ("Declaration of Conformity & Labeling Compliance", "We prepare Declarations of Conformity and review labeling, IFUs, and UDI requirements to ensure full compliance with EU MDR Annex I General Safety and Performance Requirements (GSPRs)."),
                ("UDI Implementation", "We guide you through European UDI requirements, including EUDAMED registration, UDI-DI and UDI-PI assignment, and labeling updates across your product portfolio."),
                ("EUDAMED Registration Support", "We assist with actor, device, and certificate registration in the European database for medical devices (EUDAMED), ensuring your submissions are accurate, timely, and complete."),
                ("Notified Body Submission Management", "We manage the preparation and submission of conformity assessment dossiers to your Notified Body, coordinate audit preparation, prepare responses to queries, and support deadline tracking."),
                ("QMS Alignment to EU MDR", "We assess and update your ISO 13485-based quality management system to address EU MDR-specific requirements, including roles of economic operators, Authorised Representatives, and importers/distributors."),
                ("MDD-to-MDR Transition Support", "We provide a structured transition program for legacy MDD-certified devices, prioritizing by risk and Notified Body deadline to ensure no disruption to your European market access."),
            ],
        },
    ],
    "why_it_matters": "EU MDR significantly raises the bar for clinical evidence, postmarket surveillance, and technical documentation compared to its predecessor, the MDD. Notified Body capacity remains constrained, timelines are long, and the consequences of non-compliance include loss of CE marking and withdrawal from the European market. Companies that begin the transition early with a structured, expert-led approach are far better positioned to maintain market access and avoid costly delays.",
    "who_we_serve": "We partner with U.S. and global medical device manufacturers seeking or maintaining CE marking under EU MDR, from small companies entering the European market for the first time to established manufacturers managing large legacy portfolios through the MDD-to-MDR transition.",
}

SERVICES["program-management-delivery"] = {
    "title": "Project & Program Management",
    "icon": "icon-pm-delivery.svg",
    "card_desc": "Experienced project leadership, staff augmentation, and IT delivery support for medical device companies.",
    "intro": "We provide experienced project and program management leadership to help medical device companies deliver complex initiatives on time, within budget, and in full compliance with regulatory requirements. From single-product launches to enterprisewide quality system transformations, we bring structure, accountability, and deep industry expertise to every engagement.",
    "groups": [
        {
            "heading": "Project & Program Management",
            "items": [
                ("New Product Development (NPD) Program Management", "We lead cross-functional teams through the full product development lifecycle, managing design controls, stage gate planning, regulatory timelines, and reporting from concept through commercialization."),
                ("Regulatory Submission Project Management", "We coordinate and manage the preparation of FDA submissions (510(k), PMA, De Novo) and CE marking technical files, keeping teams aligned and submissions on schedule."),
                ("Quality System Implementation & Remediation", "We manage the planning, execution, and closure of quality system implementation or remediation projects, ensuring all deliverables are completed, documented, and audit-ready."),
                ("Cross-Functional Team Leadership", "We facilitate alignment across engineering, quality, regulatory, operations, and clinical teams, driving clear ownership, decision-making, and communication throughout the project."),
                ("Schedule & Risk Management", "We develop and maintain project schedules, identify risks early, and implement mitigation strategies to protect timelines and minimize downstream impacts on product launch or approval."),
                ("Program Governance & Reporting", "We establish governance frameworks, KPIs, and executive reporting cadences that give leadership real-time visibility into program health, milestones, and critical issues."),
                ("Vendor & Contract Management", "We manage relationships with CROs, CMOs, consultants, and other third-party partners to ensure deliverables are met and standards are maintained throughout the supply and development chain."),
            ],
        },
        {
            "heading": "Staff Augmentation & Delivery Model",
            "items": [
                ("IT Staff Augmentation & Process Engineering", "We offer best-in-class IT Staff Augmentation and Process Engineering for companies large and small, whether they need a single resource or a full team. We maintain a comprehensive database of pre-qualified candidates with varied specializations and sector experience."),
                ("Flexible Engagement Models", "We offer flexible budget and project-specific placement models, including staff augmentation, T&M, and SOW-based team services, to help you quickly develop your team to meet your business and company goals."),
                ("Global Recruiting & Remote Teams", "Our global recruiting model can help you build dedicated teams that work together remotely from anywhere in the world. Our retention rates are second to none, and our domain- and skill-specific approach is tailored to meet each client's unique needs."),
            ],
        },
        {
            "heading": "IT Consulting & System Upgrades",
            "items": [
                ("Technology Strategy Advisory", "We provide advisory services that help clients assess different technology strategies and, in doing so, align their technology strategies with their business or process strategies."),
                ("Modern Delivery Practices", "We help build a culture, a set of operating principles, and practices that enable application development teams to deliver code changes more frequently and reliably."),
                ("Quality & Engineering Support", "We support quality assurance and quality control needs across program workstreams, helping ensure deliverables meet both technical specifications and regulatory expectations."),
            ],
        },
    ],
    "why_it_matters": "Medical device development is uniquely challenging: regulatory complexity, design control requirements, and cross-functional dependencies create significant project risk. Without experienced program management, timelines slip, costs escalate, and compliance gaps emerge. Our leadership keeps your projects moving forward with the rigor and discipline the industry demands, backed by a flexible delivery model that scales from a single specialist to a full dedicated team.",
    "who_we_serve": "We partner with medical device startups, growing manufacturers, and established companies that need experienced program leadership and skilled talent, whether as a fractional resource, interim support, dedicated project management for a critical initiative, or a fully staffed delivery team.",
}

SERVICE_ORDER = [
    "capa-fda-consent-decree",
    "fda-483-warning-letter",
    "supplier-quality",
    "design-controls",
    "risk-management",
    "complaint-handling-pms",
    "validation-iqoqpq-csv",
    "merger-acquisition-integration",
    "eu-mdr-compliance",
    "program-management-delivery",
]

HIGHLIGHTS = [
    (279, "", "Projects Delivered"),
    (95, "%", "On-Time / Ahead of Schedule"),
    (50, "+", "Active Workforce Professionals"),
    (0, "", "National Presence Across All USA"),
    (0, "", "Multi-Industry Regulatory Expertise"),
]

TESTIMONIALS = [
    ("VP of Quality, Leading Medical Device Company",
     "Ragan Consulting Solutions has been an invaluable partner in our FDA remediation efforts. Their expertise in regulatory compliance, CAPA management, and quality systems helped us successfully navigate a consent decree and restore our operations ahead of schedule. Their team's professionalism and depth of knowledge are unmatched in the industry.",
     5, "02.19.2019"),
    ("Quality Director, Orthopedic Device Manufacturer",
     "When we received a Warning Letter, we needed partners who understood both the regulatory stakes and the operational reality of a manufacturing environment. Ragan Consulting Solutions guided us through every CAPA, strengthened our design controls program, and helped us rebuild FDA confidence from the ground up. Their responsiveness and technical depth are unlike anything we've experienced with outside consultants.",
     4, "05.29.2026"),
    ("Sr. Manager, Biotechnology Company",
     "Ragan Consulting Solutions delivered exactly what we needed at a critical moment. Their validation expertise, from IQ/OQ/PQ protocol development through CSV and 21 CFR Part 11 compliance, gave our team the structure and confidence to pass our FDA inspection without a single observation related to our systems. They didn't just execute the work, they transferred knowledge that made our internal team stronger.",
     5, "12.21.2023"),
    ("Board Member, Medical Device Company",
     "Ragan Consulting Solutions played a decisive role in our Warning Letter response and the supplier quality remediation program that followed. Their risk management expertise helped us prioritize the right fixes in the right order, preventing further escalation while we worked through the broader systemic issues. The board had full confidence in the roadmap they built, and the results bore that out.",
     5, "09.26.2025"),
    ("Sr. Director, PMO \u2014 Medical Device Manufacturer",
     "We engaged Ragan Consulting Solutions to lead our complaint handling and PMS remediation while simultaneously standing up a program management office to coordinate across six concurrent workstreams. They delivered both. Their SMEs brought deep regulatory knowledge, and their program management discipline kept everything on schedule, on budget, and visible to leadership. A rare combination in this industry.",
     5, "12.23.2024"),
]

def parse_jobs_file(path):
    """Parses the plain-text jobs.txt file into a list of job dicts.
    Format: a line starting with '### ' begins a new job (title),
    followed by 'Label: value' lines. Blank line or next '### ' ends it.
    Lines starting with # (but not ###) are comments and are skipped."""
    jobs = []
    current = None
    if not os.path.exists(path):
        return jobs
    with open(path) as f:
        for raw_line in f:
            line = raw_line.rstrip("\n")
            stripped = line.strip()
            if stripped.startswith("### "):
                if current:
                    jobs.append(current)
                current = {"title": stripped[4:].strip()}
            elif stripped.startswith("#"):
                continue
            elif ":" in stripped and current is not None:
                label, _, value = stripped.partition(":")
                key = label.strip().lower()
                current[key] = value.strip()
    if current:
        jobs.append(current)
    return jobs


def stars_html(n):
    return "&#9733;" * n + "&#9734;" * (5 - n)


def nav_html(active=""):
    sub = "".join(
        f'<li><a href="{slug}.html">{SERVICES[slug]["title"]}</a></li>' for slug in SERVICE_ORDER
    )
    services_active = active == "services.html" or active in [f"{s}.html" for s in SERVICE_ORDER]
    services_cls = ' class="active"' if services_active else ""

    home_cls = ' class="active"' if active == "index.html" else ""
    about_cls = ' class="active"' if active == "about.html" else ""
    careers_cls = ' class="active"' if active == "careers.html" else ""
    contact_cls = ' class="active"' if active == "contact.html" else ""

    return (
        f'<li><a href="index.html"{home_cls}>Home</a></li>'
        f'<li><a href="about.html"{about_cls}>About Us</a></li>'
        f'<li class="has-dropdown"><a href="services.html"{services_cls}>Services</a>'
        f'<ul class="dropdown">{sub}</ul></li>'
        f'<li><a href="careers.html"{careers_cls}>Careers</a></li>'
        f'<li><a href="contact.html"{contact_cls}>Contact Us</a></li>'
    )


def header(active=""):
    return f"""  <header class="site-header">
    <div class="header-inner">
      <a href="index.html" class="logo"><img src="assets/images/logo-main.svg" alt="Ragan Consulting Solutions"></a>
      <nav class="main-nav">
        <ul>{nav_html(active)}</ul>
      </nav>
      <div class="header-cta">
        <a href="contact.html" class="btn btn-primary"><span>Get In Touch</span></a>
        <button class="menu-toggle" aria-label="Toggle menu">&#9776;</button>
      </div>
    </div>
  </header>
"""


def footer():
    service_links = "".join(
        f'<li><a href="{slug}.html">{SERVICES[slug]["title"]}</a></li>' for slug in SERVICE_ORDER[:6]
    )
    return f"""  <footer class="site-footer">
    <div class="container">
      <div class="footer-grid">
        <div>
          <img src="assets/images/logo-white.svg" alt="Ragan Consulting Solutions">
          <p>Ragan Consulting Solutions is a premier consulting and talent acquisition firm delivering specialized expertise across Life Sciences, Automotive, Aerospace, AI, and Software industries.</p>
          <div class="social-row">
            <a href="https://facebook.com" aria-label="Facebook">f</a>
            <a href="https://x.com" aria-label="Twitter / X">x</a>
            <a href="https://instagram.com" aria-label="Instagram">ig</a>
            <a href="https://youtube.com" aria-label="YouTube">yt</a>
          </div>
        </div>
        <div class="footer-col">
          <h5>Quick Links</h5>
          <ul>
            <li><a href="index.html">Home</a></li>
            <li><a href="about.html">About Us</a></li>
            <li><a href="services.html">Services</a></li>
            <li><a href="contact.html">Contact Us</a></li>
            <li><a href="careers.html">Careers</a></li>
          </ul>
        </div>
        <div class="footer-col">
          <h5>Our Services</h5>
          <ul>
{service_links}
          </ul>
        </div>
        <div class="footer-col">
          <h5>Contact Us</h5>
          <p style="margin-bottom:14px;">We are happy to get connected!</p>
          <div class="contact-line">&#9742; <a href="{PHONE_HREF}">{PHONE}</a></div>
          <div class="contact-line">&#9993; <a href="mailto:{EMAIL}">{EMAIL}</a></div>
          <div class="contact-line">&#9679; {ADDRESS_LINE1}, {ADDRESS_LINE2}</div>
        </div>
      </div>
      <div class="footer-bottom">
        <span>&copy; 2026 Ragan Consulting Solutions. All rights reserved.</span>
        <span>Other website: <a href="https://www.raganconsultingsolutions.com">raganconsultingsolutions.com</a></span>
      </div>
    </div>
  </footer>
"""


def page_shell(title, description, active, body, extra_head=""):
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} | Ragan Consulting Solutions</title>
  <meta name="description" content="{description}">
  <link rel="icon" type="image/svg+xml" href="assets/images/favicon.svg">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="assets/css/style.css">
  {extra_head}
</head>
<body>
{header(active)}
{body}
{footer()}
  <script src="assets/js/main.js"></script>
</body>
</html>
"""


def breadcrumb(title, crumbs):
    crumb_html = ""
    for i, (label, href) in enumerate(crumbs):
        if href:
            crumb_html += f'<a href="{href}">{label}</a>'
        else:
            crumb_html += f"<span>{label}</span>"
        if i < len(crumbs) - 1:
            crumb_html += " &nbsp;/&nbsp; "
    return f"""  <div class="breadcrumb-bar">
    <div class="container">
      <h1>{title}</h1>
      <div class="crumbs">{crumb_html}</div>
    </div>
  </div>
"""


def contact_info_card():
    return f"""      <aside class="contact-info-card">
        <div class="info-item">
          <h4>Phone</h4>
          <a href="{PHONE_HREF}">{PHONE}</a>
        </div>
        <div class="info-item">
          <h4>Email</h4>
          <a href="mailto:{EMAIL}">{EMAIL}</a>
        </div>
        <div class="info-item">
          <h4>Office</h4>
          <span>{ADDRESS_LINE1}<br>{ADDRESS_LINE2}</span>
        </div>
      </aside>
"""


def services_grid_cards(slugs):
    cards = ""
    for slug in slugs:
        s = SERVICES[slug]
        cards += f"""        <div class="service-card">
          <img src="assets/images/{s['icon']}" alt="{s['title']} icon">
          <h3><a href="{slug}.html">{s['title']}</a></h3>
          <p>{s['card_desc']}</p>
          <a href="{slug}.html" class="read-more">Read More &rarr;</a>
        </div>
"""
    return cards


def related_services_html(current_slug):
    others = [s for s in SERVICE_ORDER if s != current_slug][:3]
    cards = ""
    for slug in others:
        s = SERVICES[slug]
        cards += f"""        <div class="service-card">
          <img src="assets/images/{s['icon']}" alt="{s['title']} icon">
          <h3><a href="{slug}.html">{s['title']}</a></h3>
          <a href="{slug}.html" class="read-more">Learn More &rarr;</a>
        </div>
"""
    return f"""  <section class="section section-alt">
    <div class="container">
      <div class="section-head center">
        <h2>Related Services</h2>
      </div>
      <div class="services-grid">
{cards}      </div>
    </div>
  </section>
"""


def render_service_detail_page(slug):
    s = SERVICES[slug]
    groups_html = ""
    for group in s["groups"]:
        items_html = "".join(
            f"            <li><strong>{name}</strong> &mdash; {desc}</li>\n"
            for name, desc in group["items"]
        )
        groups_html += f"""          <h3>{group['heading']}</h3>
          <ul class="detail-list">
{items_html}          </ul>
"""
    body = breadcrumb(s["title"], [("Home", "index.html"), ("Our Services", "services.html"), (s["title"], None)])
    body += f"""  <section class="section">
    <div class="container">
      <div class="detail-grid">
        <div class="detail-content">
          <img src="assets/images/{s['icon']}" alt="{s['title']} icon" style="width:64px;height:64px;margin-bottom:24px;">
          <h2>{s['title']}</h2>
          <p>{s['intro']}</p>
{groups_html}
          <h3>Why It Matters</h3>
          <p>{s['why_it_matters']}</p>
          <h3>Who We Serve</h3>
          <p>{s['who_we_serve']}</p>
          <a href="services.html" class="btn btn-outline">&larr; Back to Services</a>
        </div>
{contact_info_card()}
      </div>
    </div>
  </section>
{related_services_html(slug)}"""
    out = page_shell(s["title"], s["card_desc"], f"{slug}.html", body)
    with open(os.path.join(OUT_DIR, f"{slug}.html"), "w") as f:
        f.write(out)

def highlights_html():
    out = ""
    for num, suffix, label in HIGHLIGHTS:
        if num:
            out += f'<div class="value-card" style="text-align:center;"><div class="stat-num" style="color:var(--color-primary);font-size:30px;" data-count="{num}" data-suffix="{suffix}">0{suffix}</div><div class="stat-label" style="color:var(--color-text-muted);">{label}</div></div>\n'
        else:
            out += f'<div class="value-card" style="text-align:center;"><div style="font-size:22px;color:var(--color-orange);">&#9733;</div><div class="stat-label" style="color:var(--color-text-muted);">{label}</div></div>\n'
    return out


def testimonials_html(items):
    out = ""
    for role, text, rating, date in items:
        out += f"""        <div class="testimonial-card">
          <div class="testimonial-author">{role}</div>
          <p>&ldquo;{text}&rdquo;</p>
          <div style="display:flex;justify-content:space-between;align-items:center;">
            <span style="color:#D9842A;letter-spacing:2px;">{stars_html(rating)}</span>
            <span class="testimonial-role">{date}</span>
          </div>
        </div>
"""
    return out


def render_home():
    body = f"""  <section class="hero">
    <div class="container hero-inner">
      <div>
        <span class="eyebrow" style="color:#4FD9C7;">Ragan Consulting Solutions</span>
        <h1>Connecting World-Class Talent with Life Sciences, Automotive, Aerospace, AI &amp; Software Industries</h1>
        <p class="lead">Specialized consulting and talent acquisition for Medical Device, Pharmaceutical &amp; Biotechnology manufacturing, and other high-impact, regulated industries.</p>
        <div class="hero-actions">
          <a href="contact.html" class="btn btn-primary">Send Message</a>
          <a href="{PHONE_HREF}" class="btn btn-outline" style="border-color:#fff;color:#fff;">{PHONE}</a>
        </div>
      </div>
      <div class="hero-art">
        <img src="assets/images/about-home.svg" alt="Illustration of regulatory and quality systems">
      </div>
    </div>
  </section>

  <div class="container">
    <div class="value-grid" style="grid-template-columns:repeat(5,1fr);">
{highlights_html()}    </div>
  </div>

  <section class="section">
    <div class="container">
      <div class="about-grid">
        <div>
          <span class="eyebrow">About Us</span>
          <h2>Executive-Level Talent Solutions Across High-Impact Industries</h2>
          <p>Ragan Consulting Solutions is a premier consulting and talent acquisition firm delivering specialized expertise across Life Sciences (Medical Device, Pharmaceutical &amp; Biotechnology Manufacturing), Automotive, Aerospace, AI, and Software industries. With over four decades of combined experience partnering with global organizations, our subject matter experts help companies navigate complex regulatory challenges, remediate quality systems, and build the teams they need to succeed.</p>
          <p><strong>Our Mission &amp; Commitment</strong><br>Our mission is to be the premier partner for organizations seeking specialized consulting talent and strategic advisory services across regulated and high-technology industries. We are committed to delivering professionals of exceptional caliber who drive innovation, ensure compliance, and create lasting value.</p>
          <a href="about.html" class="btn btn-primary">Read More</a>
          <div class="call-box">
            <div class="icon-circle">&#9742;</div>
            <div>
              <span>Call Us</span>
              <a href="{PHONE_HREF}">{PHONE}</a>
            </div>
          </div>
        </div>
        <img src="assets/images/about-page.svg" alt="Illustration representing regulatory and quality consulting">
      </div>
    </div>
  </section>

  <section class="section section-alt">
    <div class="container">
      <div class="section-head center">
        <span class="eyebrow">Life Sciences &amp; Regulatory Services</span>
        <h2>Explore Our Services</h2>
      </div>
      <div class="services-grid">
{services_grid_cards(SERVICE_ORDER[:8])}      </div>
      <p style="text-align:center;margin-top:36px;font-size:16px;"><a href="services.html" style="color:var(--color-accent);font-weight:600;">View all services &rarr;</a></p>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head center">
        <span class="eyebrow">Client Testimonials</span>
        <h2>What Our Clients Say</h2>
      </div>
      <div class="testimonial-grid">
{testimonials_html(TESTIMONIALS[:4])}      </div>
    </div>
  </section>

  <section class="section section-alt">
    <div class="container">
      <div class="mission">
        <div>
          <span class="eyebrow">Areas Covered</span>
          <h2>National Presence Across All USA \u2014 and Beyond</h2>
          <p>North America, South America, Europe, APAC, and the Middle East. Our global recruiting model and remote-first delivery approach mean we can build dedicated teams that work together from anywhere in the world.</p>
          <a href="contact.html" class="btn btn-light">Contact Us</a>
        </div>
        <div class="mission-side">
          <h4>Multi-Industry Regulatory Expertise.</h4>
          <p>Life Sciences, Automotive, Aerospace, AI &amp; Software.</p>
        </div>
      </div>
    </div>
  </section>
"""
    out = page_shell(
        "Home",
        "Ragan Consulting Solutions connects world-class talent with Life Sciences, Automotive, Aerospace, AI & Software industries.",
        "index.html",
        body,
    )
    with open(os.path.join(OUT_DIR, "index.html"), "w") as f:
        f.write(out)


def render_about():
    body = breadcrumb("About Us", [("Home", "index.html"), ("About Us", None)])
    body += f"""  <section class="section">
    <div class="container">
      <div class="about-grid">
        <div>
          <span class="eyebrow">About Us</span>
          <h2>Executive-Level Talent Solutions Across High-Impact Industries</h2>
          <p>Ragan Consulting Solutions is a premier consulting and talent acquisition firm delivering specialized expertise across Life Sciences (Medical Device, Pharmaceutical &amp; Biotechnology Manufacturing), Automotive, Aerospace, AI, and Software industries.</p>
          <p>With over four decades of combined experience partnering with global organizations, our subject matter experts help companies navigate complex regulatory challenges, from FDA Consent Decrees and Warning Letters to EU MDR transitions and supplier quality remediation. We combine deep technical expertise with a proven talent delivery model, giving our clients both the strategic guidance and the skilled people needed to execute.</p>
          <p>Our consultants and placed professionals bring direct, hands-on experience inside regulated manufacturing environments, not just advisory theory. That combination of regulatory depth and operational reality is what allows us to deliver results other consultancies can't.</p>
          <a href="services.html" class="btn btn-primary">Explore Our Services</a>
        </div>
        <img src="assets/images/about-page.svg" alt="Illustration representing regulatory and quality consulting">
      </div>
    </div>
  </section>

  <section class="section section-alt">
    <div class="container">
      <div class="about-grid">
        <img src="assets/images/about-home.svg" alt="Illustration of connected quality systems" style="order:2;">
        <div>
          <span class="eyebrow">Our Mission &amp; Commitment</span>
          <h2>Premier Partner for Specialized Consulting Talent</h2>
          <p>Our mission is to be the premier partner for organizations seeking specialized consulting talent and strategic advisory services across regulated and high-technology industries. We are committed to delivering professionals of exceptional caliber who drive innovation, ensure compliance, and create lasting value.</p>
          <p>We measure our success not just in projects completed, but in consent decrees lifted, inspections passed without observation, and quality systems strengthened for the long term.</p>
        </div>
      </div>
    </div>
  </section>

  <div class="container">
    <div class="value-grid" style="grid-template-columns:repeat(5,1fr);">
{highlights_html()}    </div>
  </div>

  <section class="section">
    <div class="container">
      <div class="section-head center">
        <span class="eyebrow">Life Sciences &amp; Regulatory Services</span>
        <h2>Explore Our Services</h2>
      </div>
      <div class="services-grid">
{services_grid_cards(SERVICE_ORDER[:8])}      </div>
      <p style="text-align:center;margin-top:36px;font-size:16px;"><a href="services.html" style="color:var(--color-accent);font-weight:600;">View all services &rarr;</a></p>
    </div>
  </section>

  <section class="section section-alt">
    <div class="container">
      <div class="section-head center">
        <span class="eyebrow">Client Testimonials</span>
        <h2>What Our Clients Say</h2>
      </div>
      <div class="testimonial-grid">
{testimonials_html(TESTIMONIALS[1:5])}      </div>
    </div>
  </section>
"""
    out = page_shell(
        "About Us",
        "Ragan Consulting Solutions is a premier consulting and talent acquisition firm across Life Sciences, Automotive, Aerospace, AI, and Software industries.",
        "about.html",
        body,
    )
    with open(os.path.join(OUT_DIR, "about.html"), "w") as f:
        f.write(out)


def render_services_hub():
    body = breadcrumb("Our Services", [("Home", "index.html"), ("Our Services", None)])
    body += f"""  <section class="section">
    <div class="container">
      <div class="section-head center">
        <span class="eyebrow">Life Sciences &amp; Regulatory Services</span>
        <h2>What We Do</h2>
        <p style="margin:0 auto;">Specialized regulatory, quality, and program delivery expertise for medical device, pharmaceutical, and biotechnology companies.</p>
      </div>
      <div class="services-grid-9">
{services_grid_cards(SERVICE_ORDER)}      </div>
    </div>
  </section>
"""
    out = page_shell(
        "Services",
        "Explore Ragan Consulting Solutions' full range of Life Sciences regulatory, quality, and program management services.",
        "services.html",
        body,
    )
    with open(os.path.join(OUT_DIR, "services.html"), "w") as f:
        f.write(out)

def render_contact():
    body = breadcrumb("Contact Us", [("Home", "index.html"), ("Contact Us", None)])
    body += f"""  <section class="section">
    <div class="container">
      <div class="section-head center">
        <span class="eyebrow">Get In Touch</span>
        <h2>We'd Love to Hear From You</h2>
        <p style="margin:0 auto;">Have a project, an open role, or a question about our services? Reach out directly and a member of our team will get back to you promptly.</p>
      </div>
      <div class="contact-grid" style="grid-template-columns: 1fr 1fr; align-items: stretch;">
        <div class="contact-info-card" style="display:flex;flex-direction:column;justify-content:center;text-align:center;">
          <div class="icon-circle" style="margin:0 auto 16px;width:56px;height:56px;font-size:24px;">&#9742;</div>
          <h4 style="margin-bottom:10px;">Call Us</h4>
          <a href="{PHONE_HREF}" style="font-size:22px;">{PHONE}</a>
          <p style="margin-top:10px;font-size:14px;">Monday &ndash; Friday, all day</p>
        </div>
        <div class="contact-info-card" style="display:flex;flex-direction:column;justify-content:center;text-align:center;">
          <div class="icon-circle" style="margin:0 auto 16px;width:56px;height:56px;font-size:24px;">&#9993;</div>
          <h4 style="margin-bottom:10px;">Email Us</h4>
          <a href="mailto:{EMAIL}" style="font-size:20px;">{EMAIL}</a>
          <p style="margin-top:10px;font-size:14px;">We typically respond within one business day.</p>
        </div>
      </div>
      <div class="contact-info-card" style="margin-top:24px;display:flex;justify-content:space-around;flex-wrap:wrap;gap:24px;text-align:center;">
        <div class="info-item" style="margin-bottom:0;">
          <h4>Office Location</h4>
          <span>{ADDRESS_LINE1}<br>{ADDRESS_LINE2}</span>
        </div>
        <div class="info-item" style="margin-bottom:0;">
          <h4>Areas Covered</h4>
          <span>North America, South America, Europe, APAC, Middle East</span>
        </div>
      </div>
      <div class="map-embed">
        <iframe loading="lazy" src="https://www.google.com/maps?q=10119+Valley+Forge+Circle+Unit+119+King+Of+Prussia+PA+19406&output=embed" allowfullscreen></iframe>
      </div>
    </div>
  </section>
"""
    out = page_shell(
        "Contact Us",
        "Get in touch with Ragan Consulting Solutions for Life Sciences regulatory, quality, and consulting talent services.",
        "contact.html",
        body,
    )
    with open(os.path.join(OUT_DIR, "contact.html"), "w") as f:
        f.write(out)


def jobs_to_html(jobs):
    if not jobs:
        return """      <div class="job-card">
        <p>There are no open positions at this time. Check back soon, or send us your resume below and we'll reach out when a matching role opens up.</p>
      </div>
"""
    cards = ""
    for job in jobs:
        title = job.get("title", "Open Position")
        job_type = job.get("type", "")
        location = job.get("location", "")
        posted = job.get("posted", "")
        qualification = job.get("qualification", "")
        description = job.get("description", "")
        meta_parts = [p for p in [job_type, location] if p]
        meta = " &middot; ".join(meta_parts)
        cards += f"""      <div class="job-card">
        <div class="job-card-head">
          <div>
            <h3>{title}</h3>
            <div class="job-meta">{meta}</div>
          </div>
        </div>
"""
        if qualification:
            cards += f"""        <div class="qual-label">Qualification</div>
        <p>{qualification}</p>
"""
        if description:
            cards += f"""        <div class="qual-label">Job Description</div>
        <p>{description}</p>
"""
        cards += f"""        <div class="job-footer">
          <span class="job-date">{'Posted ' + posted if posted else ''}</span>
          <a href="#career-apply" class="btn btn-outline">Apply Now</a>
        </div>
      </div>
"""
    return cards


def render_careers():
    jobs = parse_jobs_file(os.path.join(os.path.dirname(__file__), "jobs.txt"))
    jobs_html = jobs_to_html(jobs)
    default_position = jobs[0]["title"] if jobs else "Open Position"

    body = breadcrumb("Careers", [("Home", "index.html"), ("Careers", None)])
    body += f"""  <section class="section">
    <div class="container">
      <div class="career-hero">
        <div>
          <span class="eyebrow">Join Our Team</span>
          <h2>Build Your Career with Ragan Consulting Solutions</h2>
          <p>At Ragan Consulting Solutions, you will work alongside experienced regulatory, quality, and program management professionals serving some of the most demanding industries in the world: Life Sciences, Automotive, Aerospace, AI, and Software.</p>
          <p>We value integrity, technical excellence, and accountability. If you're passionate, skilled, and ready to make an impact in regulated industries, you're welcome here.</p>
          <a href="#open-positions" class="btn btn-primary">View Open Positions</a>
        </div>
        <img src="assets/images/career.svg" alt="Illustration representing a team collaborating">
      </div>
    </div>
  </section>

  <section class="section section-alt">
    <div class="container">
      <div class="section-head center">
        <span class="eyebrow">Why Choose Us</span>
        <h2>Work With a Company That Values You</h2>
      </div>
      <div class="why-grid">
        <div class="why-card">
          <div class="icon-circle">&#8593;</div>
          <h4>Growth Opportunities</h4>
          <p>Advance your career working on high-stakes, high-impact projects across regulated industries.</p>
        </div>
        <div class="why-card">
          <div class="icon-circle">&#9737;</div>
          <h4>Strong Work Culture</h4>
          <p>Join a global, remote-first team built on retention, trust, and domain expertise.</p>
        </div>
        <div class="why-card">
          <div class="icon-circle">&#9670;</div>
          <h4>Work on Big Challenges</h4>
          <p>Help medical device and biotech companies navigate FDA remediation, EU MDR, and complex M&amp;A.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section" id="open-positions">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Open Positions</span>
        <h2>Current Openings</h2>
      </div>
{jobs_html}    </div>
  </section>

  <section class="section section-alt" id="career-apply">
    <div class="container">
      <div class="section-head center">
        <span class="eyebrow">Apply Now</span>
        <h2>Ready to Join Us?</h2>
        <p style="margin:0 auto;">Email us your resume and the position you're interested in, and our team will follow up with next steps.</p>
      </div>
      <div class="apply-card" style="text-align:center;">
        <div class="icon-circle" style="margin:0 auto 16px;width:56px;height:56px;font-size:24px;">&#9993;</div>
        <h4 style="margin-bottom:10px;">Send Your Resume To</h4>
        <a href="mailto:{EMAIL}?subject=Application: {default_position}" style="font-size:20px;font-weight:700;">{EMAIL}</a>
        <p style="margin-top:14px;font-size:14px;">Or call us at <a href="{PHONE_HREF}" style="font-weight:600;">{PHONE}</a> to speak with our team directly.</p>
      </div>
    </div>
  </section>
"""
    out = page_shell(
        "Careers",
        "Join Ragan Consulting Solutions and build your career across Life Sciences, Automotive, Aerospace, AI, and Software industries.",
        "careers.html",
        body,
    )
    with open(os.path.join(OUT_DIR, "careers.html"), "w") as f:
        f.write(out)


if __name__ == "__main__":
    render_home()
    render_about()
    render_services_hub()
    render_contact()
    render_careers()
    for slug in SERVICE_ORDER:
        render_service_detail_page(slug)
    print(f"Generated {5 + len(SERVICE_ORDER)} pages.")
