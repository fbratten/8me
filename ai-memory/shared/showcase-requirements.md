# Showcase Requirements - 8me

> Strategic requirements for 8me-showcase educational platform

## User Requirements (Documented 2026-01-19)

### 1. Bidirectional Linking Architecture

**8me-showcase** (GitHub Pages) ↔ **8me** (Dev Repo)

- Showcase has "text content" copies of code for reading
- "Get the code" links transport visitors to 8me repo
- 8me README links BACK to showcase for tutorials/demos/labs
- Code lives in ONE place (8me) - no sync issues

### 2. Labs Must Be Exhaustive

Labs are to cover **many areas** including:
- Basic loops
- Agentic loops
- Orchestration patterns
- Verification strategies
- Circuit breakers and safety
- State management patterns
- Multi-agent coordination

### 3. Tier 3.5 - Orchestration (NEW)

A new conceptual tier between MCP Server (Tier 3) and Documentation (Tier 5):

**Must Cover:**
- Different orchestration approaches
- Building your own orchestrator
- Existing providers (5-6 biggest in the market)

**SPINE Promotion:**
- Atomic handling
- DIALECTIC methodology
- Adaptive MCP Orchestrator concept (3 pillars)
- Integration patterns

**Minna Memory Promotion:**
- Capabilities overview
- High portability as a key feature
- Edge cases and limitations
- Integration with orchestration

**Pseudo-code Examples:**
- Self-play orchestration (as used by SPINE)
- Oscillation patterns
- Gating mechanisms
- Drift prevention techniques

### 4. Backlog: Hosting Strategy

To be strategized further:
- Hosting MCP Server (Tier 3) publicly?
- Hosting demos for Tier 0-3?
- Interactive playgrounds?
- Cloud deployment options?

---

## Tier Structure (Updated)

| Tier | Name | Type | Location |
|------|------|------|----------|
| 0 | ralph-hello-world | Code | 8me repo |
| 1 | ralph-loop-script | Code | 8me repo |
| 2 | ralph-skill | Code | 8me repo |
| 3 | ralph-mcp-server | Code | 8me repo |
| **3.5** | **Orchestration** | **Conceptual/Pseudo-code** | **8me-showcase** |
| 4 | Orchestrator Client | Code (optional) | 8me repo |
| 5 | Documentation & Labs | Educational | 8me-showcase |

---

## Labs Curriculum Strategy (To Be Expanded)

### Beginner Labs
- Lab 01: Your First Loop
- Lab 02: Reading External State
- Lab 03: Simple Verification

### Intermediate Labs
- Lab 04: JSON Task Management
- Lab 05: Tool Calling Patterns
- Lab 06: Circuit Breakers
- Lab 07: Confidence-Based Retry

### Advanced Labs
- Lab 08: Building an Orchestrator
- Lab 09: Multi-Agent Patterns
- Lab 10: Gating and Drift Prevention
- Lab 11: Self-Play Oscillation
- Lab 12: Memory Integration (Minna)

### Integration Labs
- Lab 13: MCP Server Deployment
- Lab 14: Claude Code Skill Development
- Lab 15: End-to-End Workflow

---

## Orchestration Providers to Cover

1. **LangChain / LangGraph** - Popular Python framework
2. **CrewAI** - Multi-agent orchestration
3. **AutoGen (Microsoft)** - Conversational agents
4. **Semantic Kernel (Microsoft)** - Enterprise AI orchestration
5. **Haystack** - LLM pipelines
6. **DSPy (Stanford)** - Programmatic LLM pipelines

Plus: SPINE as the featured/promoted approach

---

## SPINE Concepts to Explain

### Atomic Handling
- What it means
- Why it matters for reliability
- Implementation patterns

### DIALECTIC
- The methodology
- How it applies to agent loops
- Examples

### Adaptive MCP Orchestrator (3 Pillars)
- Pillar 1: [To be documented from SPINE]
- Pillar 2: [To be documented from SPINE]
- Pillar 3: [To be documented from SPINE]

### Minna Memory
- Entity/memory/relationship model
- Cross-session persistence
- Portability (single SQLite file)
- Edge cases:
  - Memory decay over time
  - Conflict detection
  - Multi-project isolation

---

## Pseudo-code Patterns to Include

### 1. Basic Loop
```
while not done:
    task = read_next_task()
    result = execute(task)
    if verify(result):
        mark_complete(task)
    else:
        retry_or_fail(task)
```

### 2. Self-Play Orchestration
```
while not converged:
    proposal = agent_propose()
    critique = agent_critique(proposal)
    if critique.approved:
        commit(proposal)
    else:
        refine(proposal, critique.feedback)
```

### 3. Oscillation Pattern
```
state = initial
for round in max_rounds:
    state = perspective_a(state)
    state = perspective_b(state)
    if stable(state):
        break
```

### 4. Gating Mechanism
```
def gated_execute(task):
    if not passes_pre_gate(task):
        return reject("Pre-conditions not met")

    result = execute(task)

    if not passes_post_gate(result):
        return rollback_and_retry()

    return commit(result)
```

### 5. Drift Prevention
```
def execute_with_drift_check(task, original_intent):
    result = execute(task)

    drift_score = measure_drift(result, original_intent)
    if drift_score > threshold:
        log_warning("Drift detected")
        return realign_and_retry(task, original_intent)

    return result
```

---

*Document created: 2026-01-19*
*To be expanded as showcase development progresses*
