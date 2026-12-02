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
# External sources. Each was opened on the date shown before being listed.
# --------------------------------------------------------------------------
OPENED = "2026-11-11"

REFS = {
    # --- context, cost, attribution
    "data-shapley": ("Data Shapley: Equitable Valuation of Data for Machine Learning", "https://arxiv.org/abs/1904.02868"),
    "procut": ("ProCut: LLM Prompt Compression via Attribution Estimation", "https://arxiv.org/abs/2508.02053"),
    "harness-cost": ("Control the Harness, Control the Cost", "https://arxiv.org/abs/2609.28919"),
    "sclar": ("Quantifying Language Models' Sensitivity to Spurious Features in Prompt Design", "https://arxiv.org/abs/2310.11324"),
    "context-rot": ("Context Rot: How Increasing Input Tokens Impacts LLM Performance", "https://www.trychroma.com/research/context-rot"),
    "anthropic-context": ("Effective context engineering for AI agents", "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"),
    "manus": ("Context Engineering for AI Agents: Lessons from Building Manus", "https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus"),
    "tokenscope": ("tokenscope", "https://pypi.org/project/tokenscope/"),
    # --- judges
    "reliability-validity": ("Reliability without Validity", "https://arxiv.org/abs/2606.19544"),
    "who-drifted": ("Who Drifted: the System or the Judge?", "https://arxiv.org/abs/2606.15474"),
    "nine-judges": ("Nine Judges, Two Effective Votes", "https://arxiv.org/abs/2605.29800"),
    "judge-changes": ("When the Judge Changes, So Does the Measurement", "https://arxiv.org/abs/2607.08535"),
    "moving-target": ("The Moving Target", "https://arxiv.org/abs/2607.02587"),
    "judge-drift-post": ("LLM-as-Judge Drift: When Your Evaluator Upgrades and All Your Numbers Move", "https://tianpan.co/blog/2026-04-23-llm-judge-drift-evaluator-upgrade-phantom-regression"),
    "anthropic-evals": ("Demystifying evals for AI agents", "https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents"),
    "mt-bench-human": ("MT-Bench human judgments", "https://huggingface.co/datasets/lmsys/mt_bench_human_judgments"),
    "judgekit": ("judgekit", "https://pypi.org/project/judgekit/"),
    "judgekeeper": ("judgekeeper", "https://pypi.org/project/judgekeeper/"),
    "judgecheck": ("judgecheck", "https://pypi.org/project/judgecheck/"),
    # --- preference data
    "lists-emojis": ("From Lists to Emojis: How Format Bias Affects Model Alignment", "https://arxiv.org/abs/2409.11704"),
    "long-way": ("A Long Way to Go: Investigating Length Correlations in RLHF", "https://arxiv.org/abs/2310.03716"),
    "dir": ("Eliminating Inductive Bias in Reward Models with Information-Theoretic Guidance", "https://arxiv.org/abs/2512.23461"),
    "data-algorithm": ("When Data is the Algorithm", "https://arxiv.org/abs/2511.10985"),
    "nutrition-label": ("The Dataset Nutrition Label", "https://arxiv.org/abs/1805.03677"),
    "helpsteer2": ("HelpSteer2", "https://arxiv.org/abs/2406.08673"),
    "prefcleanbench": ("Clean First, Align Later (PrefCleanBench)", "https://arxiv.org/abs/2509.23564"),
    "reward-hacking": ("Reward Hacking in Reinforcement Learning", "https://lilianweng.github.io/posts/2024-11-28-reward-hacking/"),
    "rlhf-book": ("Reinforcement Learning from Human Feedback", "https://rlhfbook.com/"),
    # --- enterprise sandboxes, MCP
    "agent-diff": ("Agent-Diff", "https://arxiv.org/abs/2602.11224"),
    "terminal-bench": ("Terminal-Bench 2.0", "https://arxiv.org/abs/2601.11868"),
    "mcp-agentbench": ("MCP-AgentBench", "https://arxiv.org/pdf/2509.09734"),
    "terminal-agents": ("Terminal Agents Suffice for Enterprise Automation", "https://arxiv.org/abs/2604.00073"),
    "automcp": ("From REST to MCP (AutoMCP)", "https://arxiv.org/abs/2507.16044"),
    "mcpevol": ("MCPEvol-Bench", "https://arxiv.org/abs/2607.14642"),
    "fde-bench": ("FDE-Bench", "https://arxiv.org/abs/2609.27571"),
    "anthropic-tools": ("Writing effective tools for AI agents", "https://www.anthropic.com/engineering/writing-tools-for-agents"),
    "mcp-test-harness": ("mcp-test-harness", "https://pypi.org/project/mcp-test-harness/"),
    "snyk-agent-scan": ("snyk-agent-scan", "https://pypi.org/project/snyk-agent-scan/"),
    # --- failure analysis
    "agentrx": ("AgentRx: Diagnosing AI Agent Failures from Execution Trajectories", "https://arxiv.org/abs/2602.02475"),
    "agentrx-blog": ("Microsoft Research's introduction to AgentRx", "https://www.microsoft.com/en-us/research/blog/systematic-debugging-for-ai-agents-introducing-the-agentrx-framework"),
    "mast": ("Why Do Multi-Agent LLM Systems Fail? (MAST)", "https://arxiv.org/abs/2503.13657"),
    "harnessfix": ("From Failed Trajectories to Reliable LLM Agents (HarnessFix)", "https://arxiv.org/abs/2606.06324"),
    "scaffold-effect": ("The Scaffold Effect in Coding Agents", "https://arxiv.org/abs/2607.22585"),
    "model-harness": ("Finding the Right Fit: Model-Harness Interactions across Agent Tasks", "https://arxiv.org/abs/2610.00917"),
    "otel-genai": ("OpenTelemetry semantic conventions for Generative AI", "https://github.com/open-telemetry/semantic-conventions-genai"),
    "langsmith-engine": ("LangSmith Engine", "https://langchain.com/blog/introducing-langsmith-engine"),
    "braintrust-patterns": ("Braintrust Patterns", "https://docs.braintrust.dev/observe/patterns"),
    "agentdebugx": ("agentdebugx", "https://pypi.org/project/agentdebugx/"),
    # --- site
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
}


def ref(key, label=None):
    """An inline link to a verified source."""
    title, url = REFS[key]
    return f'<a href="{url}">{label or title}</a>'


# --------------------------------------------------------------------------
# The loop the five projects form, in loop order.
# --------------------------------------------------------------------------
LOOP = [
    ("Deploy", "legacy-integration-sandbox"),
    ("Measure", "judge-health-check"),
    ("Diagnose", "agent-trace-triage"),
    ("Optimize", "context-pnl"),
    ("Train", "preference-dataset-linter"),
]

# --------------------------------------------------------------------------
# Projects, in build order.
# Fields that do not exist yet (demo, ledger, repo links) are simply absent.
# --------------------------------------------------------------------------
PROJECTS = [
    {
        "slug": "context-pnl",
        "name": "Context P&L",
        "status": "design",
        "summary": (
            "A command-line tool and GitHub Action that price each component of an agent's context: "
            "quality gained per 1,000 tokens, with confidence intervals and a CI gate."
        ),
        "card": (
            "The design prices each component of an agent's context: quality gained per 1,000 tokens, "
            "with intervals and a CI gate."
        ),
        "measure": (
            "On two open-source agents: the share of always-loaded context tokens whose marginal value "
            "cannot be told apart from zero, and what those tokens cost per 1,000 sessions. Each figure "
            "will carry a paired-bootstrap 95% interval, a run date and a pinned model snapshot. If the "
            "effects sit inside the intervals, this page will lead with the interval instead."
        ),
        "flow": [
            ("Declare", "List the context as components in a config file: system-prompt sections, "
                        "<code>SKILL.md</code> bundles, tool schemas, retrieved chunks, memory, few-shot examples."),
            ("Ablate", "Run an eval suite with each component left out in turn, plus sampled Shapley."),
            ("Attribute", "Give each component its change in quality, cost and latency."),
            ("Price", "Price tokens by prefix position, cache hit rate and cache lifetime, using the "
                      "providers' price pages on a stamped date."),
            ("Bound", "Put a paired-bootstrap 95% interval on every figure."),
            ("Report", "Write a profit-and-loss table, a JSON file, a README badge and a pull-request "
                       "comment. The gate flags a pull request that adds a component with no positive value."),
        ],
        "how": (
            "<p>Quality comes from programmatic checks, or from a pinned judge whose model family differs "
            "from the system under test. Leave-one-out is reported as the baseline beside Shapley. Each "
            "ledger row records the model snapshot ID, the temperature and the run date, and no reported "
            "number comes from a model alias.</p>"
        ),
        "prior": [
            ("procut", "LinkedIn, 2025. Estimates how much each prompt segment contributes to task "
                       "performance and prunes the low-impact ones. The closest published method."),
            ("data-shapley", "2019. Scores each training example's contribution to a model. The same "
                             "attribution idea, applied here to context components."),
            ("context-rot", "Chroma, July 2025. Reliability declines as input length grows, even on simple tasks."),
            ("anthropic-context", "Anthropic, September 2025. Agents work best on a tight, chosen set of information."),
            ("manus", "July 2025. Treats cache hit rate as a production metric, which is why the cost model is cache-aware."),
            ("harness-cost", "September 2026. A router that moves work between models only where prompt caches are not disrupted."),
            ("sclar", "2023. Prompt formatting alone moved accuracy by up to 76 points on one model, "
                      "which is why intervals are mandatory here."),
        ],
        "tools": [
            ("tokenscope", "A token-aware directory explorer for LLMs, by its own package summary."),
        ],
        "overlap": (
            "<p>Attributing value to parts of a prompt is not new: ProCut already does it, and token-aware "
            "tooling exists. What this design adds is an interval on every figure, cache-aware pricing, and a "
            "pull-request gate.</p>"
        ),
        "risk": (
            "<p>At an affordable eval budget, most components may be indistinguishable from noise. "
            "If that happens, the result is the interval you need before pruning anything, and Shapley "
            "drops out of the claim.</p>"
        ),
        "skills": ["Context engineering", "Evaluation frameworks", "Agent skills", "Cost optimization"],
    },
    {
        "slug": "judge-health-check",
        "name": "Judge Health Check",
        "status": "design",
        "summary": (
            "A command-line tool and GitHub Action that test whether an LLM judge still agrees with "
            "human gold labels, and fail CI when it does not."
        ),
        "card": (
            "The design tests whether an LLM judge still agrees with human gold labels, and fails CI "
            "when it does not."
        ),
        "measure": (
            "Agreement between each pinned judge and a human-labelled gold set, as Gwet's AC2 and "
            "Krippendorff's alpha. Bias under position, length and format probes. The effective number "
            "of independent judges. The gap between a moving model alias and its pinned snapshot. "
            "With a gold set of a few hundred items, only large drifts will be claimed."
        ),
        "flow": [
            ("Load", "A gold set of human judgments and a rubric. The rubric is versioned and hash-stamped."),
            ("Judge", "Four to six judges from different model families, each pinned to a snapshot. "
                      "At least three runs at temperature 0, with the answer order swapped."),
            ("Agree", "Agreement with the gold labels, as Gwet's AC2 and Krippendorff's alpha."),
            ("Probe", "Bias probes for position, length and format."),
            ("Count", "Error dependence between judges, reported as the effective number of independent judges."),
            ("Compare", "A moving model alias against its pinned snapshot. A gap is flagged as a phantom regression."),
            ("Gate", "CI fails when agreement drops, or when judge metadata is missing: snapshot, "
                     "temperature, rubric hash."),
        ],
        "how": (
            "<p>The drop is tested with a paired test or a sequential e-process, not a fixed floor. "
            "Judge outputs are cached, so a reviewer can reproduce every figure without API keys.</p>"
            "<p>The gold set is still an open decision. "
            + ref("mt-bench-human") +
            " are openly licensed (CC-BY-4.0) but general-domain. A legal-domain set would need expert time.</p>"
        ),
        "prior": [
            ("who-drifted", "June 2026. Separates a real product change from a changed judge, using "
                            "human-labelled anchors and an anytime-valid test. The basis for the gate."),
            ("nine-judges", "May 2026. Nine judges with correlated errors behave like about two "
                            "independent votes. The basis for the effective-judges figure."),
            ("reliability-validity", "June 2026. Across 21 judges, exact-match agreement overstates "
                                     "reliability, and some consistent judges carry strong position bias."),
            ("judge-changes", "July 2026. Swapping the evaluator model shifts scores while the responses stay the same."),
            ("moving-target", "July 2026. Trust-benchmark scores shift across open-source model release lines more than chance predicts."),
            ("judge-drift-post", "Tian Pan, April 2026. A practitioner account of phantom regressions; "
                                 "recommends pinning judge versions and logging judge metadata."),
            ("anthropic-evals", "Anthropic, January 2026. Model-based graders should be calibrated against human experts."),
        ],
        "tools": [
            ("judgekit", "Bias probes for LLM judges with bootstrap intervals: position, verbosity, "
                         "self-preference, calibration and stability."),
            ("judgekeeper", "A five-step check of an LLM judge: find, mark, measure, fix, re-check."),
            ("judgecheck", "Validates LLM-as-judge reliability with inter-rater agreement."),
        ],
        "overlap": (
            "<p>The overlap is large. Bias probes, agreement statistics and bootstrap intervals already "
            "exist in these tools. What this design adds is narrower: Gwet's AC2, error dependence "
            "between judges, alias-against-snapshot drift, and a packaged CI gate.</p>"
        ),
        "risk": (
            "<p>The gold set. Openly licensed human judgments are general-domain, and a regulated-industry "
            "gold set needs expert labelling time this project does not have. A check that is only "
            "validated on general chat data says little about legal or financial tasks.</p>"
        ),
        "skills": ["Evaluation frameworks", "LLM-as-judge", "Autoraters", "Rubrics", "Gold human-rated sets"],
    },
    {
        "slug": "preference-dataset-linter",
        "name": "Preference Dataset Linter",
        "status": "design",
        "summary": (
            "A command-line tool that reads a pairwise or ranked preference dataset from Hugging Face "
            "and prints a one-page label of its biases."
        ),
        "card": (
            "The design audits a preference dataset for length, format and position bias and prints "
            "a one-page label."
        ),
        "measure": (
            "For three public preference datasets: length, position and format bias, annotator agreement "
            "where the dataset carries it, near-duplicate rate, ambiguity rate, refusal skew and language "
            "mix. Every cell will be reproducible from a committed command. Small effects will be reported "
            "as small."
        ),
        "flow": [
            ("Read", "<code>prefaudit hf://&lt;dataset&gt;</code> loads a pairwise or ranked preference "
                     "dataset from Hugging Face."),
            ("Measure", "Length bias, position bias and format bias (bold, lists, emoji, links, affirmative "
                        "tone). Annotator agreement where it exists. Near-duplicate rate, ambiguity rate, "
                        "refusal skew, language mix."),
            ("Print", "A one-page card, a JSON file and a snippet for the dataset card."),
        ],
        "how": (
            "<p>Ambiguity rate counts pairs where the chosen and rejected responses are nearly the same. "
            "The first release covers three public datasets and a comparison table across them.</p>"
            "<p>A second half is deferred: training reward models on raw and cleaned splits to measure "
            "whether a policy exploits the bias. That needs rented GPU time and is not planned without it.</p>"
        ),
        "prior": [
            ("lists-emojis", "2024. Preference models, human evaluators included, favour lists, links, "
                             "bold text and emojis, and a small share of biased data is enough to inject the bias."),
            ("long-way", "2023. Response length drives much of the gain from RLHF, and reward models "
                         "absorb the length preference from their training data."),
            ("dir", "December 2025. Addresses length, sycophancy and format bias in reward-model training data."),
            ("data-algorithm", "November 2025. A systematic study of open preference-optimization datasets."),
            ("prefcleanbench", "2025. Benchmarks 13 methods for cleaning noisy preference data."),
            ("nutrition-label", "2018. The idea of a standard one-page label for a dataset."),
            ("helpsteer2", "2024. An openly licensed preference dataset, and a candidate for one of the three cards."),
            ("reward-hacking", "Lilian Weng, November 2024. Background on how reward flaws get exploited."),
            ("rlhf-book", "Nathan Lambert. A book on RLHF, including reward modeling."),
        ],
        "tools": [],
        "overlap": (
            "<p>The biases themselves are well documented in the papers above, and PrefCleanBench "
            "already compares methods that clean them. This design stops earlier: it measures and "
            "labels, and does not clean or retrain.</p>"
            "<p>No existing open-source tool that prints this label from a Hugging Face dataset was "
            "confirmed on 11 November 2026. That describes what was checked, not proof that none exists.</p>"
        ),
        "risk": (
            "<p>The effects may be modest, and the comparison table names other people's datasets. "
            "Every cell has to be reproducible and the wording has to stay descriptive. Without the "
            "deferred half, a label shows a bias in the data, not that a trained model exploits it.</p>"
        ),
        "skills": ["Preference data", "Reward modeling", "Data curation"],
    },
    {
        "slug": "legacy-integration-sandbox",
        "name": "Legacy Integration Sandbox",
        "status": "design",
        "summary": (
            "A hostile enterprise in Docker Compose where an agent must build a working connector, "
            "checked by programmatic verifiers."
        ),
        "card": (
            "The design is a hostile enterprise in Docker Compose where an agent must build a working "
            "connector, checked by verifiers."
        ),
        "measure": (
            "Per task, whether the connector passes contract tests, a closed-world before-and-after "
            "state diff, and security probes. A human-baseline row or a leaderboard will appear only "
            "if real, timed runs exist."
        ),
        "flow": [
            ("Stand up the sandbox", "One Docker Compose file starts six systems.", [
                "SOAP endpoint with WSDL drift",
                "Rate-limited REST API with broken cursor pagination",
                "SFTP flat-file drop",
                "Undocumented SQL schema",
                "OIDC single sign-on with a mandatory audit log",
                "ERPNext as the system of record",
            ]),
            ("Build a connector", "An agent or a person builds an MCP server, a connector or an agent "
                                  "skill. A task requires idempotent writes, an audit trail and scope-limited tools."),
            ("Verify", "<code>verify</code> runs contract tests, a closed-world before-and-after state "
                       "diff, and security probes: prompt injection through tool output, scope creep, secret leakage."),
        ],
        "how": (
            "<p>Every check is programmatic. There is no LLM judge. Existing MCP test tooling and an "
            "agent security scanner are reused as graders rather than rebuilt, and an automated "
            "MCP-server generator is planned as a baseline row.</p>"
        ),
        "prior": [
            ("agent-diff", "February 2026. Enterprise API tasks graded by a state diff rather than by "
                           "matching traces. The verifier idea used here."),
            ("fde-bench", "September 2026. 136 Docker, Compose and Kubernetes deployment tasks graded "
                          "by programmatic checks. The name is taken, so this project does not call itself an FDE benchmark."),
            ("mcpevol", "July 2026. Agents get less accurate when the MCP tools they use change. "
                        "Related to the drifting SOAP contract here."),
            ("mcp-agentbench", "2025. Agents on MCP tools, graded by an LLM judge. This design uses programmatic checks instead."),
            ("automcp", "2025. Generates MCP servers from OpenAPI contracts. The planned baseline."),
            ("terminal-bench", "January 2026. 89 hard command-line tasks based on real workflows."),
            ("terminal-agents", "March 2026. Argues a terminal-only coding agent can match tool-heavy agents on enterprise tasks."),
            ("anthropic-tools", "Anthropic, September 2025. Principles for designing the tools an agent calls."),
        ],
        "tools": [
            ("mcp-test-harness", "A pytest-style testing framework for MCP servers."),
            ("snyk-agent-scan", "An agent supply-chain security scanner."),
        ],
        "overlap": (
            "<p>State-diff grading, MCP benchmarks and MCP test tooling all exist. What is different "
            "here is the environment: legacy protocols, a contract that drifts and a mandatory audit "
            "trail in one sandbox, with building the connector as the task.</p>"
        ),
        "risk": (
            "<p>Scope. A full benchmark needs many tasks, timed human baselines and a leaderboard, "
            "which is weeks of work and is not planned without outside compute or funding. So this "
            "stays a design. A smaller build would be the Compose stack, the verifier, two or three "
            "tasks and one recorded agent run.</p>"
        ),
        "skills": ["MCP servers", "Agent skills", "Sandboxed environments", "Verifiers"],
    },
    {
        "slug": "agent-trace-triage",
        "name": "Agent Trace Triage",
        "status": "design",
        "summary": (
            "Labels agent failures from traces and compares failure patterns across model releases."
        ),
        "card": (
            "The design labels agent failures from traces and compares failure patterns across model releases."
        ),
        "measure": (
            "The distribution of failure classes for each model snapshot, harness and task suite, "
            "and the measured effect of each harness fix. This project is recommended to stay a "
            "design, so it may never be measured here."
        ),
        "flow": [
            ("Ingest", "Traces in OpenTelemetry GenAI format, from Langfuse, LangSmith or OTLP exports."),
            ("Classify", "Each failure gets a class from the AgentRx taxonomy. No new taxonomy is invented."),
            ("Fingerprint", "The distribution of failure classes for each model snapshot, harness and task suite."),
            ("Compare", "Fingerprints side by side across model releases."),
            ("Patch", "A catalog that maps each class to a harness fix and its measured effect: "
                      "tool-result schema validation, step budgets, reflection checkpoints, re-grounding."),
        ],
        "how": (
            "<p>Constraint checks run before any LLM judge. If this is built, each comparison needs "
            "hundreds of trials per cell with a paired bootstrap, and raw traces have to be archived, "
            "because a retired model snapshot cannot be replayed.</p>"
        ),
        "prior": [
            ("agentrx", "Microsoft Research, 2026. A failure taxonomy and a benchmark of annotated "
                        "failed trajectories, with open code and data ("
                        + ref("agentrx-blog", "introduction") + "). The taxonomy this design reuses."),
            ("mast", "2025. 14 failure modes of multi-agent systems in three categories, from more than 1,600 labelled logs."),
            ("harnessfix", "June 2026. Traces failed runs to the harness components that caused them and makes scoped fixes."),
            ("scaffold-effect", "2026. Harness choice is a hidden variable in coding-agent evaluation. "
                                "Already uses the term failure fingerprints."),
            ("model-harness", "October 2026. Model rankings change with the harness, so the two should be evaluated together."),
            ("otel-genai", "The trace format this design reads."),
        ],
        "tools": [
            ("langsmith-engine", "LangChain, public beta since May 2026. Groups failures from production "
                                 "traces into named issues, traces root causes and drafts fixes and evaluators."),
            ("braintrust-patterns", "Public preview. A scheduled automation that finds recurring problems "
                                    "in traces and saves them with evidence and suggested fixes."),
            ("agentdebugx", "An open-source error analysis, tracing and recovery framework for agentic systems."),
        ],
        "overlap": (
            "<p>The overlap is high. Clustering failures from traces, proposing fixes and tracking "
            "whether they recur already ship inside commercial platforms, and the fingerprint idea is "
            "already in print. The honest options are to keep this as a design, or to turn it into a "
            "contribution to an existing project, such as failure-class tags for an open tracing tool.</p>"
        ),
        "risk": (
            "<p>It would duplicate shipped products. The second risk is reproducibility: comparing "
            "releases only works if raw traces are archived before a model snapshot is retired.</p>"
        ),
        "skills": ["Trajectory review", "Harness engineering", "Tracing and observability"],
    },
]

# --------------------------------------------------------------------------
# Résumé content, taken from the owner's CV (November 2026).
# --------------------------------------------------------------------------
CV = {'summary': ['Senior IT professional with 12+ years of experience and expertise in GenAI, RAG, cloud-native '
             'microservices and real-time data platforms. I have built Java and Spring Boot services for '
             'Fortune 100 and Fortune 500 companies, including a platform analysing 5TB+ of time-series data '
             'daily.',
             'I pivoted to GenAI in 2025 and now build LLM, RAG, LLM evaluation and RLHF systems, after '
             'completing the Caltech Post Graduate Program in AI and Machine Learning.'],
 'stats': [('12+', 'years building production software'),
           ('5TB+', 'of time-series data analysed daily on a platform I helped build'),
           ('6', 'GenAI workstreams built since June 2025')],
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
                 'dates': 'June 2025 – Present',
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
                            'Developed Java back-end services processing 5,000+ daily transactions with '
                            'message queues and lower API response times.',
                            'Resolved critical production incidents within a 24-hour SLA, minimising '
                            'onboarding downtime.',
                            'Delivered Product Owner-approved features end to end across service, data and '
                            'messaging layers.'],
                 'tags': ['Java', 'Spring Boot', 'Microservices', 'Message Queues']},
                {'company': 'Virtusa',
                 'role': 'Senior Lead Software Engineer',
                 'dates': 'July 2023 – July 2025',
                 'client': 'Intuit',
                 'points': ['Led adoption of IPS Timeseries on Apache Druid and StarRocks, enabling '
                            'real-time streaming analytics on 5TB+ of data daily.',
                            'Executed a 2-platform PoC (Druid vs StarRocks) with JMeter performance tests '
                            'and a feature comparison to guide user migration.',
                            'Integrated Microsoft Excel data sync with invoice and report generation, '
                            'delivering 3 QBO Advanced capabilities on Java and Spring Boot.',
                            'Delivered back-end features for 3 Intuit products on AWS and Kubernetes via '
                            'Argo CD, including QuickBooks Desktop Payments.',
                            'Prioritized user-reported defects with the Product Owner, upgraded critical '
                            'libraries and raised test coverage, reducing security vulnerabilities.'],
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
                 'points': ['Spearheaded the Java 11 upgrade and 3 framework upgrades (OMS 3.0, IDPS, JSK) '
                            'for FDP Tools microservices, improving performance and security.',
                            'Delivered full-stack features across 2 tiers — Spring Boot and Hibernate back '
                            'end, ReactJS front end — tested with Jest and Selenium.',
                            'Won the V-Energizer Award (April 2022) on the recommendation of the Intuit '
                            'client manager.',
                            'Served as Scrum Master: facilitated sprint ceremonies, tracked team metrics, '
                            'ran peer code reviews and reported KPIs to management.',
                            'Provided round-the-clock support using PagerDuty and ran RCA/CAPA analysis for '
                            'incidents as required.'],
                 'tags': ['Java 11', 'Spring Boot', 'Hibernate', 'ReactJS', 'Jest', 'Selenium', 'PagerDuty']},
                {'company': 'Virtusa',
                 'role': 'Senior Consultant',
                 'dates': 'July 2020 – November 2021',
                 'client': 'Intuit',
                 'points': ['Developed APIs for FDP Metadata, serving financial institution data to Intuit '
                            'products, over a 16-month engagement.',
                            'Raised unit test coverage for FDP Metadata services built on Java/J2EE, Spring '
                            'and Hibernate.',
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
