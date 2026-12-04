# Discovery and product exploration

Discovery turns an initial request into an evidence-informed product problem and a set of consequential decisions. It reduces costly misunderstanding; it is not a separate research report. Include findings in the PRD only when they support a decision.

## Establish what is known

Inspect the user's brief, existing PRD, project instructions, relevant product materials, and observable implementation when appropriate. Distinguish:

- **Observed facts**: directly supported by an artifact, source, or environment.
- **User-approved decisions**: explicitly accepted intent or delegated decision.
- **Current implementation**: what exists now, which may differ from desired behavior.
- **Inference**: conclusion drawn from facts; expose consequential reasoning.
- **Assumption**: provisional choice made with missing evidence; identify effect and validation path.

Never treat existing implementation as user-approved requirement. Do not state an inference as verified fact. When revising an existing PRD, preserve unrelated user content and distinguish current state from target state.

## Frame the problem and value

Use a causal frame: context and affected user; task or need; obstacle; consequence; desired outcome; and evidence/confidence. Separate symptom from solution. “Users need a dashboard” is a proposed solution. “Operators cannot tell which imports failed or safely retry only those records” is a problem statement. Ask whether the issue is frequent or consequential enough to merit a product, whether a smaller change could solve it, and what evidence could change the decision. Do not demand market sizing for a personal tool when it cannot affect scope.

A useful framing names a real task, user or beneficiary, obstacle, and outcome without disguising a feature as a problem or making unsupported business claims.

Weak: “Build an AI platform with a modern dashboard.”

Stronger: “A solo researcher needs to capture and retrieve source-backed notes across projects; today notes are scattered and provenance is lost. The first version should make capture, search, and source retrieval dependable. Whether automated summarization adds enough value remains open.”

The stronger framing still needs user endorsement or evidence if not already provided.

## Explore and compare options

Generate alternatives only when they reveal a material tradeoff; include no-change or smaller-scope options when relevant. Compare against the agreed outcome, constraints, effort for users, reversibility, dependencies, risks, and evidence. Avoid unsupported numeric scores. For material choices state the outcome served, inclusions/exclusions, benefit and cost, evidence for and against, and what would change the recommendation.

Recommend a coherent default with reasons. A competitor feature proves an approach exists, not that this product needs it. Avoid feature accretion and false minimalism: the core task is incomplete if trust, recovery, or control needed for its value is absent.

Include a candidate need when it is needed for the agreed outcome, supported by evidence or user intent, and expressible at product level. Defer a valuable but nonessential need, an evidence-dependent choice, or disproportionate cost/risk. Exclude unrelated, contradicted, or valueless ideas. State consequential exclusions to avoid implied promises.

Keep discovery focused on product decisions. See [requirements.md](requirements.md) for the PRD's implementation boundary.

## Domain research and source quality

Research when facts or external constraints could change user outcomes, requirements, safety, feasibility, or acceptance. Prefer primary sources for rules and standards: official documentation, regulators, standards bodies, original research, or product documentation. Use secondary sources to discover context, then verify consequential claims against primary sources when practical.

For each consequential claim check that the source supports it in context, applies to the relevant version/jurisdiction, is authoritative and current enough, and is not simply promotional. Separate direct fact from inference and look for material counterevidence. User evidence is stronger for local needs than competitor comparisons. One anecdote does not establish a general behavior.

Cite only sources that affect decisions or constraints. Give title, direct URL, and date/version when material; summarize the relevant finding. Never fabricate citations, quotes, legal obligations, statistics, or benchmarks. If an important fact cannot be verified, state uncertainty and ask only if the user must decide now.

## Research stopping rules

Stop researching a question when more evidence is unlikely to change recommendation or requirements; remaining uncertainty can be isolated as a reversible assumption; or resolution requires access, study, or authority beyond this task. Stop discovery when the problem, outcome, users, and boundary are sufficiently framed; material options and evidence are compared; each important unknown is resolved, explicitly deferred, or presented for decision; and further research would not improve the PRD or next decision.

Do not stop merely because many results exist; do not continue to exhaustive coverage that cannot change a decision. State the unresolved fact and its consequence. Convert decision-relevant uncertainty into interview questions; facts the agent can verify are research tasks, not questions for the user. See [interview.md](interview.md).
