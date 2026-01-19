# Pattern Library

> Advanced orchestration patterns for sophisticated AI systems

## Overview

These patterns build on the fundamentals to handle complex scenarios:
- Multiple perspectives on a problem
- Quality assurance through debate
- Preventing drift from original intent
- Safe execution with rollback

---

## Pattern 1: Self-Play Orchestration

Used by SPINE for internal quality assurance. Two "perspectives" debate until convergence.

```
┌─────────────────────────────────────────────────────────┐
│                    Self-Play Pattern                    │
├─────────────────────────────────────────────────────────┤
│                                                         │
│    ┌──────────────┐         ┌──────────────┐           │
│    │   PROPOSER   │◄───────►│   CRITIC     │           │
│    │   "Build X"  │         │   "Check X"  │           │
│    └──────┬───────┘         └───────┬──────┘           │
│           │                         │                   │
│           ▼                         ▼                   │
│    ┌──────────────┐         ┌──────────────┐           │
│    │   Proposal   │────────►│   Critique   │           │
│    └──────────────┘         └──────┬───────┘           │
│                                    │                    │
│              ┌─────────────────────┴──────────────┐    │
│              │                                    │    │
│        APPROVED ▼                          REJECTED ▼   │
│       ┌──────────────┐              ┌──────────────┐   │
│       │   COMMIT     │              │   REFINE     │   │
│       └──────────────┘              └──────────────┘   │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

### Pseudo-code

```python
def self_play_orchestration(task, max_rounds=5):
    """
    Internal debate between proposer and critic.
    Converges when critic approves or max rounds reached.
    """
    proposal = None
    history = []

    for round in range(max_rounds):
        # Phase 1: Proposer generates/refines
        if proposal is None:
            proposal = proposer_generate(task)
        else:
            proposal = proposer_refine(task, proposal, critique)

        # Phase 2: Critic evaluates
        critique = critic_evaluate(task, proposal)

        history.append({
            "round": round,
            "proposal": proposal,
            "critique": critique
        })

        # Check for convergence
        if critique.approved:
            return {
                "status": "converged",
                "result": proposal,
                "rounds": round + 1,
                "history": history
            }

        # Critique provides feedback for next round
        # (Loop continues)

    # Max rounds reached without approval
    return {
        "status": "max_rounds",
        "result": proposal,  # Best effort
        "rounds": max_rounds,
        "history": history
    }


def proposer_generate(task):
    """Initial proposal generation"""
    return call_ai(
        role="proposer",
        prompt=f"Generate a solution for: {task.description}"
    )


def proposer_refine(task, proposal, critique):
    """Refine proposal based on critique"""
    return call_ai(
        role="proposer",
        prompt=f"""
        Task: {task.description}

        Your previous proposal:
        {proposal}

        Critique received:
        {critique.feedback}

        Please refine your proposal to address the critique.
        """
    )


def critic_evaluate(task, proposal):
    """Evaluate proposal for completeness and correctness"""
    response = call_ai(
        role="critic",
        prompt=f"""
        Task: {task.description}

        Proposal to evaluate:
        {proposal}

        Evaluate this proposal:
        1. Does it fully address the task?
        2. Are there any issues or gaps?
        3. Would you approve this for commit?

        Respond with: approved (true/false), feedback, confidence (0-1)
        """
    )
    return parse_critique(response)
```

**Use when:** High-stakes outputs, complex reasoning, quality assurance

---

## Pattern 2: Oscillation Pattern

Alternating between perspectives to refine understanding. Like breathing - expand then contract.

```
┌─────────────────────────────────────────────────────────┐
│                   Oscillation Pattern                   │
├─────────────────────────────────────────────────────────┤
│                                                         │
│    Round 1    Round 2    Round 3    Round 4            │
│    ┌─────┐    ┌─────┐    ┌─────┐    ┌─────┐           │
│    │  A  │───►│  B  │───►│  A  │───►│  B  │──► ...    │
│    └─────┘    └─────┘    └─────┘    └─────┘           │
│                                                         │
│    Expand     Contract   Expand     Contract           │
│    Explore    Focus      Explore    Focus              │
│    Diverge    Converge   Diverge    Converge           │
│                                                         │
│    ─────────────────────────────────────────►          │
│              Stability Increases                        │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

### Pseudo-code

```python
def oscillation_pattern(task, max_rounds=6):
    """
    Alternate between two perspectives until stable.
    Perspectives can be: expand/contract, analyze/synthesize,
    explore/focus, diverge/converge.
    """
    state = {"content": None, "perspective": None}
    history = []

    for round in range(max_rounds):
        # Alternate perspectives
        if round % 2 == 0:
            # Perspective A: Expansion/Exploration
            state = perspective_a(task, state)
        else:
            # Perspective B: Contraction/Focus
            state = perspective_b(task, state)

        history.append({
            "round": round,
            "perspective": "A" if round % 2 == 0 else "B",
            "state": state
        })

        # Check for stability
        if is_stable(history):
            return {
                "status": "stable",
                "result": state["content"],
                "rounds": round + 1
            }

    return {
        "status": "max_rounds",
        "result": state["content"],
        "rounds": max_rounds
    }


def perspective_a(task, current_state):
    """
    Expansion perspective: explore possibilities,
    identify edge cases, consider alternatives.
    """
    return call_ai(
        prompt=f"""
        Task: {task.description}
        Current state: {current_state['content']}

        EXPAND your thinking:
        - What edge cases exist?
        - What alternatives should we consider?
        - What are we potentially missing?
        """
    )


def perspective_b(task, current_state):
    """
    Contraction perspective: focus, prioritize,
    select the best path forward.
    """
    return call_ai(
        prompt=f"""
        Task: {task.description}
        Expanded analysis: {current_state['content']}

        FOCUS your thinking:
        - What is the core requirement?
        - Which approach is best?
        - What should we commit to?
        """
    )


def is_stable(history, threshold=0.9):
    """
    Check if recent states are converging.
    Stability = low variance between rounds.
    """
    if len(history) < 3:
        return False

    recent = history[-3:]
    similarity = compute_similarity(
        recent[-1]["state"],
        recent[-2]["state"]
    )
    return similarity > threshold
```

**Use when:** Exploring solution spaces, requirements analysis, design decisions

---

## Pattern 3: Gating Mechanism

Pre and post-condition enforcement. Nothing proceeds without passing gates.

```
┌─────────────────────────────────────────────────────────┐
│                    Gating Pattern                       │
├─────────────────────────────────────────────────────────┤
│                                                         │
│    ┌──────────┐    ┌──────────┐    ┌──────────┐        │
│    │ PRE-GATE │───►│ EXECUTE  │───►│POST-GATE │        │
│    └────┬─────┘    └────┬─────┘    └────┬─────┘        │
│         │               │               │               │
│    FAIL │          FAIL │          FAIL │               │
│         ▼               ▼               ▼               │
│    ┌──────────┐    ┌──────────┐    ┌──────────┐        │
│    │  REJECT  │    │ ROLLBACK │    │  REVERT  │        │
│    └──────────┘    └──────────┘    └──────────┘        │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

### Pseudo-code

```python
def gated_execution(task, executor):
    """
    Execute task only if gates pass.
    Rollback on post-gate failure.
    """
    # === PRE-GATE ===
    pre_gate_result = check_pre_gates(task)
    if not pre_gate_result.passed:
        return {
            "status": "rejected",
            "reason": pre_gate_result.reason,
            "gate": "pre"
        }

    # === EXECUTION ===
    # Create checkpoint for potential rollback
    checkpoint = create_checkpoint()

    try:
        result = executor.execute(task)
    except Exception as e:
        restore_checkpoint(checkpoint)
        return {
            "status": "execution_failed",
            "reason": str(e)
        }

    # === POST-GATE ===
    post_gate_result = check_post_gates(task, result)
    if not post_gate_result.passed:
        restore_checkpoint(checkpoint)
        return {
            "status": "reverted",
            "reason": post_gate_result.reason,
            "gate": "post"
        }

    # All gates passed
    commit_changes(checkpoint)
    return {
        "status": "committed",
        "result": result
    }


def check_pre_gates(task):
    """
    Pre-execution checks:
    - Task is well-formed
    - Dependencies are satisfied
    - Resources are available
    - Permissions are granted
    """
    gates = [
        ("well_formed", lambda t: t.description and len(t.description) > 10),
        ("dependencies", lambda t: all_deps_ready(t)),
        ("resources", lambda t: resources_available(t)),
        ("permissions", lambda t: has_permissions(t)),
    ]

    for gate_name, gate_fn in gates:
        if not gate_fn(task):
            return GateResult(passed=False, reason=f"Failed: {gate_name}")

    return GateResult(passed=True)


def check_post_gates(task, result):
    """
    Post-execution checks:
    - Tests pass
    - Types check
    - No security issues
    - Output is valid
    """
    gates = [
        ("tests", lambda r: run_tests(r)),
        ("types", lambda r: type_check(r)),
        ("security", lambda r: security_scan(r)),
        ("valid", lambda r: validate_output(r)),
    ]

    for gate_name, gate_fn in gates:
        if not gate_fn(result):
            return GateResult(passed=False, reason=f"Failed: {gate_name}")

    return GateResult(passed=True)
```

**Use when:** Production systems, reversible operations, high-reliability requirements

---

## Pattern 4: Drift Prevention

Keep agents aligned with original intent over multiple iterations.

```
┌─────────────────────────────────────────────────────────┐
│                 Drift Prevention Pattern                │
├─────────────────────────────────────────────────────────┤
│                                                         │
│    Original Intent ──────────────────────────────►     │
│          │                                              │
│          │    Iteration 1    Iteration 2    Iteration 3│
│          │        │              │              │       │
│          │        ▼              ▼              ▼       │
│          │    ┌───────┐     ┌───────┐     ┌───────┐    │
│          └───►│ CHECK │────►│ CHECK │────►│ CHECK │    │
│               │ DRIFT │     │ DRIFT │     │ DRIFT │    │
│               └───┬───┘     └───┬───┘     └───┬───┘    │
│                   │             │             │         │
│              OK ──┘        DRIFT ─► REALIGN   │         │
│                                               │         │
│                                          COMPLETE       │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

### Pseudo-code

```python
def execute_with_drift_prevention(task, max_drift=0.3):
    """
    Execute task while monitoring for drift from original intent.
    Realign if drift detected.
    """
    # Capture original intent
    original_intent = extract_intent(task)
    intent_embedding = embed(original_intent)

    result = None
    iterations = 0

    while not is_complete(result):
        iterations += 1

        # Execute iteration
        result = execute_iteration(task, result)

        # Measure drift
        current_embedding = embed(summarize(result))
        drift_score = 1 - cosine_similarity(
            intent_embedding,
            current_embedding
        )

        if drift_score > max_drift:
            # Drift detected! Realign
            log_warning(f"Drift detected: {drift_score:.2f}")
            result = realign(task, result, original_intent)

        # Safety check
        if iterations > 10:
            break

    return result


def extract_intent(task):
    """
    Distill the core intent from a task.
    This becomes the anchor for drift detection.
    """
    return call_ai(
        prompt=f"""
        Extract the core intent from this task.
        Focus on WHAT needs to be achieved, not HOW.

        Task: {task.description}

        Core intent (1-2 sentences):
        """
    )


def realign(task, current_result, original_intent):
    """
    Bring execution back in line with original intent.
    """
    return call_ai(
        prompt=f"""
        The execution has drifted from the original intent.

        ORIGINAL INTENT:
        {original_intent}

        CURRENT STATE:
        {current_result}

        TASK:
        {task.description}

        Please realign the work with the original intent.
        Keep what's valuable, discard what's drifted.
        """
    )


def cosine_similarity(a, b):
    """Compute similarity between embeddings"""
    return dot(a, b) / (norm(a) * norm(b))
```

**Use when:** Long-running tasks, complex multi-step workflows, agent chains

---

## Pattern 5: Multi-Agent Coordination

Multiple specialized agents working together.

```python
def multi_agent_pipeline(task):
    """
    Pipeline of specialized agents.
    Each agent has a specific role.
    """
    # Agent 1: Planner
    plan = planner_agent(task)

    # Agent 2: Implementer
    implementation = implementer_agent(task, plan)

    # Agent 3: Reviewer
    review = reviewer_agent(task, implementation)

    if review.approved:
        return implementation
    else:
        # Feedback loop
        return multi_agent_pipeline_with_feedback(
            task, implementation, review.feedback
        )


def multi_agent_swarm(task, agent_pool):
    """
    Swarm approach: multiple agents work in parallel,
    results are merged/voted on.
    """
    # Dispatch to all agents
    futures = [
        agent.execute_async(task)
        for agent in agent_pool
    ]

    # Gather results
    results = wait_all(futures)

    # Merge strategy: vote, merge, or select best
    final_result = merge_results(results, strategy="vote")

    return final_result
```

**Use when:** Complex tasks requiring multiple specializations, parallelizable work

---

## Combining Patterns

Real systems often combine multiple patterns:

```python
def sophisticated_orchestration(task):
    """
    Combines multiple patterns for robust execution.
    """
    # 1. Gating: Check pre-conditions
    if not check_pre_gates(task):
        return reject(task)

    # 2. Self-Play: Generate quality solution
    result = self_play_orchestration(task)

    # 3. Drift Check: Verify alignment
    if measure_drift(result, task) > 0.3:
        result = realign(result, task)

    # 4. Gating: Check post-conditions
    if not check_post_gates(result):
        return rollback_and_retry(task)

    return commit(result)
```

---

*Next: [Provider Comparison](./03-providers.md) - How popular frameworks implement these patterns*
