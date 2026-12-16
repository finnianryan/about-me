
A multi-agent AI grading framework for Chinese essays

---

**Disclaimers**
 1. **Confidentiality Notice**: This scoring architecture originates from a real-world project I worked on during my internship. Because specific business details are proprietary and confidential, only the core grading framework that I personally designed has been abstracted and presented here, with all sensitive business data and private implementations omitted.
2. **Historical Context**: This project was built between late 2025 and early 2026, when the reasoning and multimodal capabilities of LLMs were still relatively limited. As a result, the architecture relies heavily on workflow constraints and multi-judge safeguards. With the rapid advancement of foundation models, there is clear room to simplify and optimize this design—feedback and discussion are welcome.

This framework targets pure-AI grading of elementary-school Chinese essays. It adopts a five-layer multi-agent pipeline—**Dimension Isolation → Concurrent Multi-Judge Blind Scoring → Evidence-First Banding → Disagreement Arbitration → Deterministic Rollup**—to mitigate common failure modes of single-pass LLM grading, including cross-dimension contamination (halo effect), score drift, rubric non-compliance, and arithmetic errors.

---

### Overall Grading Pipeline

The end-to-end grading process proceeds through five sequential stages:

1. **Input & Preprocessing**: Receives the student's essay (plain text and/or handwritten images), prompt requirements, and the master grading rubric. The rubric is split into 5 isolated sub-rubrics, hard constraints such as the minimum word count are extracted, and images are pre-encoded for multimodal inference.
2. **Concurrent 5-Dimension Isolation**: Dispatches 5 independent grading branches in parallel—**Content (20)**, **Structure (20)**, **Expression (20)**, **Originality (20)**, and **Handwriting & Length (20)**. Each branch only sees its own sub-rubric.
3. **Per-Dimension Multi-Judge Blind Scoring & Validation**: Within each dimension, 1–5 judges with distinct personas and temperatures score the essay concurrently without seeing each other's outputs, returning strict JSON (`evidence → band → score → reason`). A deterministic validator rounds and clamps each score to `0–20` and aligns the band label with the score.
4. **Disagreement Check & Resolution**: Computes the score spread (`max - min`) across valid judge votes:
   - **High Disagreement (`spread ≥ threshold`, default `4`, with ≥ 2 valid votes)**: Invokes an independent **Arbiter Judge (`T = 0.1`)** to review the essay, rubric, and all initial ballots for a final ruling.
   - **Low Disagreement (`spread < threshold`)**: Aggregates scores via robust statistics (`1` vote: direct output; `2` votes: mean; `3` votes: median; `4–5` votes: trimmed mean).
5. **Deterministic Rollup & Output**: Sums the 5 final integer dimension scores strictly in code (`Total = Sum of 5 Dimensions`), returning the 5 dimension scores, total score, per-dimension summaries, and the full decision trace.

---

### Five-Layer Core Grading Mechanism

#### 1. Preprocessing & Rubric Splitting (Context Isolation)

- **Dimension Decomposition**: Splits the full grading rubric into 5 independent sub-rubrics (20 points each, 100 points total):
  - `Content` (20 pts)
  - `Structure` (20 pts)
  - `Expression` (20 pts)
  - `Originality` (20 pts)
  - `Handwriting & Length` (20 pts, combining *Handwriting* 10 pts + *Word Count* 10 pts)
- **Constraint Extraction**: Extracts prompt requirements and minimum word-count thresholds (`min_words`) from the assignment specification.
- **Input-Aware Routing for `Handwriting & Length`**:
  - **Handwritten Image Input**: Visually evaluates neatness, corrections/cross-outs, and overall length directly from the images to produce a combined `0–20` integer score.
  - **Plain-Text Input**: Programmatically counts characters and injects the exact count into the prompt; assigns a default baseline of `8/10` for handwriting and instructs the model to score `0–10` on word-count compliance before combining.

#### 2. Concurrent 5-Dimension Isolation (Dimension Parallelism)

- All 5 dimensions are evaluated concurrently and independently.
- Each dimension receives **only its own sub-rubric**, completely shielded from the criteria and scores of the other 4 dimensions. This prevents attention dilution from overly long prompts and eliminates the halo effect (e.g., inflating structure or handwriting scores simply because content is strong).

#### 3. Per-Dimension Multi-Judge Blind Scoring & Evidence-First Banding

##### 3.1 Diverse Judge Pool

Within each dimension, `1–5` independent judges (default `3`) with distinct personas and sampling temperatures score concurrently without seeing one another's outputs:

| # | Judge Persona | Temperature | Evaluation Focus |
| :--- | :--- | :---: | :--- |
| 1 | Strict Reviewer | `0.10` | Enforces deduction criteria rigorously; verifies every requirement before awarding top bands |
| 2 | Balanced Standard | `0.20` | Weighs strengths and weaknesses objectively against elementary-level expectations |
| 3 | Encouraging Finder | `0.30` | Recognizes genuine emotion and concrete details within rubric boundaries |
| 4 | Detail Auditor | `0.15` | Focuses on specific phrasing, examples, or presentation details backed by verifiable evidence |
| 5 | Holistic Assessor | `0.25` | Evaluates overall completion and alignment with teaching objectives |

##### 3.2 Enforced Three-Step Reasoning & JSON Contract

Every judge is constrained to follow the reasoning order **Evidence → Band → Score** and emit a single strict JSON object:

```json
{
  "evidence": ["1–3 verifiable observations quoted or grounded in the essay"],
  "band": "17-18",
  "score": 17,
  "reason": "Concise justification for the selected band and score"
}
```

##### 3.3 Deterministic Output Validation

- **Boundary Clamping**: Rounds `score` to the nearest integer and clamps it to `[0, 20]`, preventing decimals, negative values, or out-of-range scores.
- **Band–Score Alignment**: If the reported `score` falls outside the declared `band` interval, the validator automatically remaps `band` to the canonical interval matching `score`.

#### 4. Disagreement Detection & Arbitration (Consensus & Arbitration)

Once valid votes for a dimension are collected, the framework computes the score spread:

$$\text{spread} = \max(\text{scores}) - \min(\text{scores})$$

- **High-Disagreement Path (valid votes ≥ 2 and `spread ≥ disagreement_threshold`, default `4`)**
  - Automatically invokes an independent **Arbiter Judge (`temperature = 0.1`)**.
  - The arbiter reviews the student essay, prompt requirements, dimension rubric, and **all initial judges' bands, scores, evidence, and rationales** to issue a final overriding score.
  - If the arbiter call fails, the pipeline gracefully falls back to statistical aggregation so grading completes uninterrupted.
- **Low-Disagreement Path (`spread < disagreement_threshold` or single-judge mode)**
  - `1` judge: direct output (`single_judge`)
  - `2` judges: rounded arithmetic mean (`mean_2`)
  - `3` judges: **median** (`median_3`), naturally resistant to single-judge outliers
  - `4–5` judges: **trimmed mean** (`trimmed_mean`, dropping the highest and lowest scores before averaging)
  - The dimension summary rationale is selected from the judge whose score is closest to the final aggregated score.

#### 5. Deterministic Total Score Rollup & Full Traceability

- **Deterministic Summation**: The total score is computed strictly in code by summing the 5 final integer dimension scores—never delegated to an LLM:

  $$\text{Total} = \text{Content} + \text{Structure} + \text{Expression} + \text{Originality} + \text{Handwriting \& Length}$$

- **Explainable Output**: Produces the 5 dimension scores, total score, per-dimension summaries, and a complete decision trace (individual judge votes, cited evidence, score spread, aggregation method, and arbitration records).

---

### Abstract Framework Components

| Component               | Core Responsibility                                                                                                         |
| :---------------------- | :-------------------------------------------------------------------------------------------------------------------------- |
| **Rubric Splitter**     | Decomposes the master rubric into 5 isolated dimension sub-rubrics and extracts hard constraints such as minimum word count |
| **Judge Pool**          | Maintains distinct judge personas and temperatures for concurrent blind scoring and evidence extraction                     |
| **Output Validator**    | Parses structured JSON, clamps scores to `[0, 20]`, and enforces `band`/`score` consistency                                 |
| **Consensus & Arbiter** | Computes score spread; triggers the arbiter on high disagreement or applies robust statistical aggregation                  |
| **Scoring Pipeline**    | Orchestrates concurrent 5-dimension execution, deterministic total rollup, and full decision-trace assembly                 |