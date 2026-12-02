"""Everything the site says lives in this file.

Edit it, then run `python3 build.py` to regenerate the pages and
`python3 check.py` to re-run the publishing checks.

Rules this file follows (from the owner's build brief):
- A project keeps the status label its repository has earned today.
- No number appears as a result unless it has a ledger row behind it.
- An external link is listed in REFS only after the page was opened, with the date.
"""

# --------------------------------------------------------------------------
# Site settings. Empty strings are left off the pages; nothing is invented.
# --------------------------------------------------------------------------
SITE = {
    "display_name": "Shamik Santra",
    "github_username": "techshamiks555",
    "base_url": "https://techshamiks555.github.io",
    "headline": "Evals-first Forward Deployed Engineer",
    # From the CV header.
    "eyebrow": "AI System Builder · GenAI · LLM · RAG",
    "cv_headline": "AI System Builder | GenAI | LLM | RAG | Python | Java | NextJS | Microservices",
    "location": "Mumbai, India · Remote (Worldwide)",
    "positioning": (
        "Deploys agents inside enterprise systems, proves they work with a calibrated judge "
        "and a CI regression gate, and turns failures into training data and environments."
    ),
    "tagline": "I own the loop from customer environment to training signal.",
    "availability": "Based in India, working remotely. Looking for senior remote roles.",
    # Draft wording. The owner approves it by publishing, or edits it here first.
    "ai_note": "AI agents wrote this site's code and text under my direction and review.",
    "updated": "2026-12-02",
    "email": "",                             # left off the site on purpose
    "linkedin_url": "https://www.linkedin.com/in/techshamiks/",
    "resume_path": "assets/resume.pdf",       # CV with phone and email removed
}

# The three labels the brief allows, and what each one means.
STATUS = {
    "design": ("Design (not built)", "A design and its prior art. There is no code to run."),
    "demo": ("Demo on bundled data", "Runs on bundled data that came from real runs."),
    "runnable": ("Runnable", "You can run it yourself, or watch a recording of a real run."),
}

# --------------------------------------------------------------------------
# External links. Each was opened, or checked on the repository's main branch,
# on the date in its comment before being listed.
# --------------------------------------------------------------------------
REFS = {
    "github-profile": ("GitHub profile", "https://github.com/techshamiks555"),
    # Supplied by the owner on 2026-11-30. Not opened by the build: LinkedIn requires sign-in.
    "linkedin": ("LinkedIn profile", "https://www.linkedin.com/in/techshamiks/"),
    # --- Voice-to-eMDR. Opened 2026-12-02: the repository; each folder and file below was
    # checked on its main branch at commit e0989e7 (the remote head on that date).
    "v2e-repo": ("Voice-to-eMDR repository", "https://github.com/techshamiks555/voice-to-emdr"),
    "v2e-product-folder": ("Voice-to-eMDR folder", "https://github.com/techshamiks555/voice-to-emdr/tree/main/product"),
    "v2e-product-demo": ("Voice-to-eMDR demo recording", "https://github.com/techshamiks555/voice-to-emdr/blob/main/product/demo/demo.cast"),
    "v2e-ontology-studio-folder": ("Ontology Studio folder", "https://github.com/techshamiks555/voice-to-emdr/tree/main/ontology-studio"),
    "v2e-ontology-studio-demo": ("Ontology Studio demo recording", "https://github.com/techshamiks555/voice-to-emdr/blob/main/ontology-studio/demo/demo.cast"),
    "v2e-finetune-eval-folder": ("Fine-Tune and Eval folder", "https://github.com/techshamiks555/voice-to-emdr/tree/main/finetune-eval"),
    "v2e-finetune-eval-demo": ("Fine-Tune and Eval demo recording", "https://github.com/techshamiks555/voice-to-emdr/blob/main/finetune-eval/demo/demo.cast"),
    "v2e-agent-harness-folder": ("Agent Harness folder", "https://github.com/techshamiks555/voice-to-emdr/tree/main/agent-harness"),
    "v2e-agent-harness-demo": ("Agent Harness demo recording", "https://github.com/techshamiks555/voice-to-emdr/blob/main/agent-harness/demo/demo.cast"),
    "v2e-enterprise-sandbox-folder": ("Enterprise Sandbox folder", "https://github.com/techshamiks555/voice-to-emdr/tree/main/enterprise-sandbox"),
    "v2e-enterprise-sandbox-demo": ("Enterprise Sandbox demo recording", "https://github.com/techshamiks555/voice-to-emdr/blob/main/enterprise-sandbox/demo/demo.cast"),
    "v2e-voice-intake-folder": ("Voice Intake folder", "https://github.com/techshamiks555/voice-to-emdr/tree/main/voice-intake"),
    "v2e-voice-intake-demo": ("Voice Intake demo recording", "https://github.com/techshamiks555/voice-to-emdr/blob/main/voice-intake/demo/demo.cast"),
    "v2e-release-gate-folder": ("Release Gate folder", "https://github.com/techshamiks555/voice-to-emdr/tree/main/release-gate"),
    "v2e-release-gate-demo": ("Release Gate demo recording", "https://github.com/techshamiks555/voice-to-emdr/blob/main/release-gate/demo/demo.cast"),
    "v2e-workbench-video": ("Workbench walk-through video", "https://github.com/techshamiks555/voice-to-emdr/blob/main/product/demo/workbench.webm"),
    # Source files behind the five capabilities, checked on main at e0989e7 on 2026-12-02.
    "v2e-code-world": ("enterprise_sandbox/world.py", "https://github.com/techshamiks555/voice-to-emdr/blob/main/enterprise-sandbox/src/enterprise_sandbox/world.py"),
    "v2e-code-judge": ("finetune_eval/judge.py", "https://github.com/techshamiks555/voice-to-emdr/blob/main/finetune-eval/src/finetune_eval/judge.py"),
    "v2e-code-triage": ("agent_harness/triage.py", "https://github.com/techshamiks555/voice-to-emdr/blob/main/agent-harness/src/agent_harness/triage.py"),
    "v2e-code-context": ("agent_harness/context.py", "https://github.com/techshamiks555/voice-to-emdr/blob/main/agent-harness/src/agent_harness/context.py"),
    "v2e-code-prefaudit": ("finetune_eval/prefaudit.py", "https://github.com/techshamiks555/voice-to-emdr/blob/main/finetune-eval/src/finetune_eval/prefaudit.py"),
}


# --------------------------------------------------------------------------
# Résumé content, taken from the owner's CV (Master_Resume, 2 December 2026).
# --------------------------------------------------------------------------
CV = {'summary': ['Engineering robust enterprise solutions with 12+ years of experience, specializing in GenAI, '
             'RAG, cloud-native microservices and real-time data platforms. Proven expertise building '
             'scalable Java and Spring Boot services for Fortune 100 and Fortune 500 companies, including a '
             'high-volume platform analysing 5TB+ of time-series data daily.',
             'Successfully pivoted to GenAI, currently architecting advanced LLM, RAG, LLM Eval and RLHF '
             'systems following the Caltech Post Graduate Program in AI and Machine Learning.',
             'Located in the UTC+5:30 time zone and willing to work with significant overlap with US, UK and '
             'Europe time zones.'],
 'stats': [('12+', 'years building production software'),
           ('5TB+', 'of time-series data analysed daily on a platform I helped build'),
           ('6', 'GenAI workstreams, published as one open-source system')],
 'clients': 'Citi · Intuit · Morgan Stanley',
 'skill_groups': [('GenAI & LLM Engineering',
                   ['Large Language Models (LLMs)',
                    'LLM Fine-Tuning',
                    'PEFT',
                    'LoRA',
                    'QLoRA',
                    'DPO',
                    'GRPO',
                    'RLHF',
                    'LLM Evaluation',
                    'LLM-as-a-Judge',
                    'Prompt Engineering',
                    'Context Engineering',
                    'Agentic AI',
                    'ReAct']),
                  ('RAG & Knowledge Engineering',
                   ['Retrieval-Augmented Generation (RAG)',
                    'GraphRAG',
                    'HyperGraphRAG',
                    'Semantic Search',
                    'Ontology Engineering',
                    'Knowledge Graphs',
                    'SHACL',
                    'OWL',
                    'RDFS',
                    'SPARQL',
                    'Protégé']),
                  ('AI Platform & MLOps',
                   ['LLM Release Pipelines',
                    'Model Evaluation & Release Gates',
                    'Reproducible ML',
                    'Model Promotion & Rollback',
                    'AI Observability',
                    'Model Auditability',
                    'AWS Bedrock',
                    'AWS SageMaker',
                    'MCP',
                    'Sandboxing']),
                  ('Cloud-Native & Distributed Systems',
                   ['Python',
                    'Java',
                    'Spring Boot',
                    'Microservices',
                    'Distributed Systems',
                    'REST APIs',
                    'Apache Kafka',
                    'Apache Druid',
                    'StarRocks',
                    'AWS',
                    'Kubernetes',
                    'Docker',
                    'Terraform',
                    'Argo CD'])],
 'experience': [{'company': 'Independent Research',
                 'role': 'Independent Research Engineer',
                 'dates': 'June 2026 – Present',
                 'points': ['Built 6 GenAI workstreams spanning ontology engineering and semantic search, '
                            'LLM fine-tuning and evaluation, harness engineering, enterprise integration, '
                            'conversational AI and MLOps.',
                            'Ontology engineering (SHACL, OWL, RDFS, SPARQL) and semantic search (RAG, '
                            'GraphRAG, HyperGraphRAG).',
                            'LLM fine-tuning with PEFT (LoRA, QLoRA), RLHF, DPO, GRPO and Concept Ablation '
                            'Fine-Tuning; LLM evaluation with LLM-as-a-Judge.',
                            'Harness engineering: prompt engineering, context engineering, agentic ReAct '
                            'loops, MCP and sandboxing.',
                            'Legacy enterprise integration sandbox aligned with ISO/IEC 42001 (AI Management '
                            'System); conversational AI with STT and TTS.',
                            'MLOps Release Gate: a model release pipeline demonstrating reproducibility, '
                            'gated promotion, rollback, observability and audit.'],
                 'tags': ['LLMs', 'RAG', 'GraphRAG', 'LoRA', 'RLHF', 'DPO', 'GRPO', 'MCP', 'MLOps'],
                 'place': 'Mumbai'},
                {'company': 'Virtusa',
                 'role': 'Senior Lead Software Engineer',
                 'dates': 'August 2025 – June 2026',
                 'client': 'Citi',
                 'points': ['Collaborated with the Product Owner to build 2 core onboarding capabilities, '
                            'account creation and new-client onboarding, as a new Spring Boot microservices '
                            'suite.',
                            'Developed Java back-end services with message queues and lower API response '
                            'times.',
                            'Resolved critical production incidents within a short time, minimising '
                            'onboarding downtime.',
                            'Delivered Product Owner-approved features end to end across service, data and '
                            'messaging layers.'],
                 'tags': ['Java', 'Spring Boot', 'Microservices', 'Message Queues']},
                {'company': 'Virtusa',
                 'role': 'Senior Lead Software Engineer',
                 'dates': 'July 2023 – July 2025',
                 'client': 'Intuit',
                 'points': ['Led adoption of a time-series project on Apache Druid and StarRocks, enabling '
                            'real-time streaming analytics on 5TB+ of data daily.',
                            'Executed a 2-platform PoC (Druid vs StarRocks) with JMeter performance tests '
                            'and a feature comparison to guide user migration.',
                            'Integrated Microsoft Excel data sync with invoice and report generation, '
                            'delivering QuickBooks Online (QBO) Advanced capabilities on Java and Spring '
                            'Boot.',
                            'Delivered back-end features for 3 Intuit products on AWS and Kubernetes via '
                            'Argo CD, including QuickBooks Desktop Payments.',
                            'Prioritized user-reported defects with the Product Owner, upgraded critical '
                            'libraries, raised test coverage and reduced security vulnerabilities.'],
                 'tags': ['Apache Druid',
                          'StarRocks',
                          'JMeter',
                          'Java',
                          'Spring Boot',
                          'AWS',
                          'Kubernetes',
                          'Argo CD']},
                {'company': 'Virtusa',
                 'role': 'Lead Consultant',
                 'dates': 'November 2021 – July 2023',
                 'client': 'Intuit',
                 'points': ['Spearheaded the Java 11 upgrade and 3 framework upgrades (a messaging solution, '
                            'a secure key management solution and an internal Java wrapper library) for the '
                            "project's microservices, improving performance and security.",
                            'Delivered full-stack features across 2 tiers — Spring Boot and Hibernate back '
                            'end, ReactJS front end — tested with Jest and Selenium.',
                            'Won the V-Energizer Award (April 2022) on the recommendation of the Intuit '
                            'client manager.',
                            'Served as Scrum Master: facilitated sprint ceremonies, tracked team metrics, '
                            'ran peer code reviews and reported KPIs to management weekly, monthly and '
                            'quarterly.',
                            'Provided round-the-clock support using PagerDuty and ran rapid RCA/CAPA '
                            'analysis for incidents as required.'],
                 'tags': ['Java 11', 'Spring Boot', 'Hibernate', 'ReactJS', 'Jest', 'Selenium', 'PagerDuty']},
                {'company': 'Virtusa',
                 'role': 'Senior Consultant',
                 'dates': 'July 2020 – November 2021',
                 'client': 'Intuit',
                 'points': ['Developed APIs for a metadata project, serving financial institution data to '
                            'Intuit products, over a 16-month engagement.',
                            'Raised unit test coverage for the project, built on Java/J2EE, Spring and '
                            'Hibernate.',
                            'Closed 2 quality gaps: failing integration tests and open security '
                            'vulnerabilities.'],
                 'tags': ['Java/J2EE', 'Spring', 'Hibernate', 'REST APIs']},
                {'company': 'Accolite',
                 'role': 'Senior Consultant',
                 'dates': 'December 2018 – October 2019',
                 'client': 'Morgan Stanley',
                 'points': ['Built features for a secure, workflow-based research Authoring System for '
                            'Morgan Stanley analysts, using Java 8, Spring Boot and REST/SOAP APIs.',
                            'Applied BDD with Cucumber and TDD with 3 test frameworks: JUnit, Mockito and '
                            'PowerMock.',
                            'Automated Jenkins deployments and documented functional requirements for 2 '
                            'workstreams: module migration and enhancement.'],
                 'tags': ['Java 8', 'Spring Boot', 'REST/SOAP', 'Cucumber', 'JUnit', 'Mockito', 'Jenkins']},
                {'company': 'Adani Enterprise Ltd',
                 'role': 'Trainee',
                 'dates': 'May 2016 – August 2016',
                 'points': ['Mapped IT laws for global operations to ISO 27001:2013 control objectives and '
                            'presented industry research to the CISO.',
                            'Surveyed security standards and controls for ERP applications against ISO 27001 '
                            'and defined SIEM (ArcSight) monitoring use cases.',
                            'Authored the RFP for ISO 27001 vendor evaluation and coordinated a data '
                            'classification tool PoC with the vendor.'],
                 'tags': ['ISO 27001', 'SIEM', 'ArcSight', 'Information Security']},
                {'company': 'University of Canterbury, NZ',
                 'role': 'Teaching Assistant',
                 'dates': 'November 2011 – November 2012',
                 'points': ['Ran the 300-level undergraduate lab exercises and guided and assessed '
                            'undergraduate students.',
                            'Built a security lab environment after evaluating OS platforms and technologies '
                            'for a 300-level network security course.'],
                 'tags': ['Network Security', 'Teaching']},
                {'company': 'Early Career',
                 'role': 'Senior Consultant · Trainee · Software Developer',
                 'dates': 'December 2006 – February 2011',
                 'points': ['Senior Consultant, QuickISO.com (Apr 2010 – Feb 2011): built 2 ERP modules, CRM '
                            'and HCM, for MSME clients in Java/J2EE and PHP, and supported pre-sales bids.',
                            'Trainee, Institute of Information Security (Dec 2009 – Feb 2010): completed a '
                            '3-month Information Security Consultant program, then ran web penetration tests '
                            'for 2 clients.',
                            'Software Developer, Quinnox Consultancy Services (Dec 2006 – Aug 2009): '
                            'delivered an HRMS migration from Oracle to Java/J2EE, Spring, Hibernate and '
                            'MySQL, and finance modules in C#/ASP.NET 2.0; led requirements and MySQL '
                            'database design for the HRMS migration.'],
                 'tags': ['Java/J2EE',
                          'PHP',
                          'Spring',
                          'Hibernate',
                          'MySQL',
                          'C#/ASP.NET',
                          'Penetration Testing'],
                 'place': 'Mumbai'}],
 'education': [{'degree': 'Post Graduate Program in AI and Machine Learning',
                'school': 'Caltech (California Institute of Technology)',
                'year': '2025'},
               {'degree': 'MSc (Computer Science)', 'school': 'University of Canterbury', 'year': '2017'},
               {'degree': 'BE (Electronics)', 'school': 'Shivaji University', 'year': '2006'}]}

# --------------------------------------------------------------------------
# Voice-to-eMDR, the published repository. Each module's page comes unchanged from
# imports/voice-to-emdr/ (the repository's own site export, see SOURCE.md); the words
# below frame it on the home page and are taken from the repository's README.
# --------------------------------------------------------------------------
V2E = {
    "name": "Voice-to-eMDR",
    "repo": "v2e-repo",                       # key in REFS
    "commit": "e0989e7",
    "imported": "2026-12-02",
    "summary": (
        "A regulatory intake and triage prototype for medical-device complaints, built from six "
        "self-contained modules and three core packages."
    ),
    "tagline": "The LLM proposes, deterministic code decides, a human signs.",
    "disclaimer": (
        "A demonstration on synthetic data: not a medical device and not a regulatory submission tool. "
        "Nothing is sent to the FDA or any other regulator; the eMDR gateway is a local mock."
    ),
    # Second figure beside the headline, from the product page's evals block (ledger rows VE-L002, VE-L020).
    "context": (
        "On the same sweep, triage matched the card in 0.625 [0.532, 0.7117] of calls (VE-L002), "
        "and every disagreement went to a person (VE-L020)."
    ),
    "authorship": (
        "Built with AI coding agents under my direction and review. I set the design, the evaluation "
        "method and the acceptance checks, and I answer for every published number."
    ),
    # The README's business view, step by step: (step, who does it).
    "flow": [
        ("A caller reports a device problem (synthetic in this build)", "caller"),
        ("AI intake asks the planner's follow-up questions", "AI"),
        ("Each fact is drafted with proof: the caller's words and times", "AI"),
        ("Rules decide urgency and deadline", "rules"),
        ("A person reviews and signs", "human"),
        ("eMDR draft to a local mock gateway only", "mock"),
    ],
    # Five capabilities inside the modules. They were five separate designs on this site until
    # 2 December 2026; the code turned out to exist in Voice-to-eMDR. Written for this portfolio
    # from each module's code and ledger at commit e0989e7; no number appears without its ledger row.
    "highlights": [
        {
            "slug": "legacy-integration-sandbox",
            "stage": "Deploy",
            "name": "Legacy integration sandbox",
            "module": "enterprise-sandbox",
            "code": "v2e-code-world",
            "text": (
                "A seeded synthetic enterprise to deploy agents into: SOAP with WSDL drift, REST with a broken "
                "cursor, rate limits and outages, file drops with change files, a quality database with cryptic "
                "names and an append-only audit table, and a sandbox OIDC provider. Agents work through scoped "
                "tools with idempotent, audited writes; a stricter hidden check diffs the final state and is "
                "never used as reward."
            ),
            "evidence": (
                "Baselines in ledger rows ES-L001 to ES-L030, including reward hack RH-001, found and patched "
                "(ES-L010, ES-L016). The Compose stack could not be verified on the build host's podman."
            ),
        },
        {
            "slug": "judge-health-check",
            "stage": "Measure",
            "name": "Judge health check",
            "module": "finetune-eval",
            "code": "v2e-code-judge",
            "text": (
                "Checks an LLM judge against MT-Bench human votes before its scores are used: Gwet's AC2 and "
                "Krippendorff's alpha with intervals, verdicts that flip when the answer order is swapped, "
                "agreement across three runs at temperature zero, preference for the longer answer, and the "
                "effective number of independent judges from their error correlation."
            ),
            "evidence": "Ledger rows FE-L001 to FE-L014, for two local judges beside GPT-4's published verdicts.",
        },
        {
            "slug": "agent-trace-triage",
            "stage": "Diagnose",
            "name": "Agent trace triage",
            "module": "agent-harness",
            "code": "v2e-code-triage",
            "text": (
                "Checks a failed agent trajectory against its constraints step by step, then labels the first "
                "violation with one AgentRx category through a stated mapping that can be audited."
            ),
            "evidence": (
                "Run on the archived failed trajectories (labels in ledger/raw/triage.jsonl) and shown in the "
                "module's demo; no ledger row yet."
            ),
        },
        {
            "slug": "context-pnl",
            "stage": "Optimize",
            "name": "Context P&L",
            "module": "agent-harness",
            "code": "v2e-code-context",
            "text": (
                "Prices each component of a prompt's context: the quality it buys per 1,000 tokens, from exact or "
                "sampled Shapley values beside leave-one-out, with prompt-cache reuse counted separately."
            ),
            "evidence": "Code and known-answer tests; no ledger row yet.",
        },
        {
            "slug": "preference-data-audit",
            "stage": "Train",
            "name": "Preference-data audit",
            "module": "finetune-eval",
            "code": "v2e-code-prefaudit",
            "text": (
                "The label a preference dataset should carry before any DPO run: length, position and format "
                "bias, near-duplicate pairs, duplicate prompts, refusal skew and language mix, each rate with a "
                "seeded bootstrap interval."
            ),
            "evidence": (
                "Run on the MT-Bench human preferences and the module's coding pairs: ledger rows FE-L300 to "
                "FE-L325."
            ),
        },
    ],
    # Module order and one-line summaries, from the README's module table (numbers left to the claims).
    "modules": [
        ("ontology-studio", "Build, edit and search the device-problem ontology: SKOS, OWL, SHACL, SPARQL; "
                            "RAG, GraphRAG, HyperGraphRAG."),
        ("finetune-eval", "Judge validation against MT-Bench human votes, a preference-data audit and a coding "
                          "eval; QLoRA, DPO, GRPO and CAFT scripts written, not run (no GPU)."),
        ("agent-harness", "Plain-code ReAct loop with pre-call checks, an MCP host, an OpenAI-compatible "
                          "gateway, a locked tool sandbox and AgentRx-category triage."),
        ("enterprise-sandbox", "A synthetic legacy enterprise, a Quality Workbench with fail-closed export, and "
                               "an RL environment with a training verifier and a stricter hidden check."),
        ("voice-intake", "A fixed-words call loop with planner-driven questions, extraction grounded against "
                         "the transcript and word timings, Piper speech and faster-whisper transcription."),
        ("release-gate", "An eval-manifest gate with paired tests, SLO and governance rules; replayable "
                         "decisions, a canary with automatic rollback and signed promotion."),
    ],
}
