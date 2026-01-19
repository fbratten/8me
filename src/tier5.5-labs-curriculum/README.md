# Tier 5.5 - Exhaustive Labs Curriculum

> Hands-on labs for learning AI agent orchestration from scratch

## Overview

This curriculum takes learners from "What is a loop?" to "Building production orchestration systems". Each lab builds on previous concepts.

## Lab Structure

Each lab includes:
- **Objectives**: What you'll learn
- **Prerequisites**: Required knowledge
- **Time**: Estimated completion time
- **Code**: Working examples with explanations
- **Exercises**: Hands-on practice
- **Checkpoints**: Verify understanding

---

## Learning Path

```
┌─────────────────────────────────────────────────────────────┐
│                    Learning Progression                     │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  BEGINNER (Labs 01-03)                                     │
│  └── Your first loop → External state → Basic verification │
│                                                             │
│  INTERMEDIATE (Labs 04-07)                                 │
│  └── JSON tasks → Tool calling → Circuit breakers → Retry  │
│                                                             │
│  ADVANCED (Labs 08-12)                                     │
│  └── Orchestrators → Multi-agent → Gating → Self-play     │
│                                                             │
│  INTEGRATION (Labs 13-15)                                  │
│  └── MCP server → Claude Code skill → End-to-end          │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## Beginner Labs

### Lab 01: Your First Loop

**Objectives:**
- Understand the basic loop concept
- Run a simple AI-powered loop
- See how loops enable persistence

**Prerequisites:**
- Python basics
- Anthropic API key

**Core Concept:**
```python
while tasks_remain:
    task = get_next_task()
    result = ai.complete(task)
    save_result(result)
```

**What You'll Build:**
- A script that reads tasks from a file
- Calls Claude to complete each task
- Writes results to output file
- Loops until all tasks done

**Key Takeaway:** Loops let imperfect AI succeed through persistence.

---

### Lab 02: Reading External State

**Objectives:**
- Understand external state management
- Read task status from files
- Track progress between runs

**Prerequisites:**
- Lab 01 completed

**Core Concept:**
```python
# External state = survives script restart
state = load_state("state.json")

while state.has_pending():
    task = state.get_next()
    result = process(task)
    state.mark_complete(task)
    state.save()  # Persist!
```

**What You'll Build:**
- State file that tracks task status
- Resume capability after restart
- Progress reporting

**Key Takeaway:** External state enables reliability and debugging.

---

### Lab 03: Simple Verification

**Objectives:**
- Understand verification importance
- Implement basic verification
- Handle verification failures

**Prerequisites:**
- Lab 02 completed

**Core Concept:**
```python
result = ai.complete(task)

if verify(result, task.criteria):
    mark_complete(task)
else:
    mark_for_retry(task)
```

**What You'll Build:**
- Verification function for task results
- Pass/fail determination
- Basic retry on failure

**Key Takeaway:** Verification turns "probably correct" into "verified correct".

---

## Intermediate Labs

### Lab 04: JSON Task Management

**Objectives:**
- Structure tasks as JSON
- Implement CRUD operations
- Add metadata (attempts, timestamps)

**Prerequisites:**
- Labs 01-03 completed

**Core Concept:**
```python
{
    "tasks": [
        {
            "id": "task-001",
            "description": "Write a haiku",
            "status": "pending",
            "attempts": 0,
            "max_attempts": 3,
            "created_at": "2026-01-19T10:00:00Z"
        }
    ]
}
```

**What You'll Build:**
- TaskManager class with JSON persistence
- Task lifecycle (pending → in_progress → completed/failed)
- Query methods (get_pending, get_failed, etc.)

**Key Takeaway:** Structured task management scales better than ad-hoc.

---

### Lab 05: Tool Calling Patterns

**Objectives:**
- Understand Claude's tool calling
- Define tools for structured output
- Parse tool responses

**Prerequisites:**
- Lab 04 completed

**Core Concept:**
```python
tools = [{
    "name": "complete_task",
    "input_schema": {
        "properties": {
            "result": {"type": "string"},
            "confidence": {"type": "number"}
        }
    }
}]

response = claude.messages.create(
    tools=tools,
    tool_choice={"type": "any"}
)

tool_use = response.content[0]  # Tool response
```

**What You'll Build:**
- Tool definitions (complete_task, fail_task, clarify)
- Tool response parsing
- Structured result handling

**Key Takeaway:** Tool calling beats regex parsing for structured AI output.

---

### Lab 06: Circuit Breakers

**Objectives:**
- Prevent infinite loops
- Detect repeated failures
- Implement safety limits

**Prerequisites:**
- Lab 05 completed

**Core Concept:**
```python
class CircuitBreaker:
    def check(self):
        if self.iterations > self.max_iterations:
            return False, "Max iterations reached"
        if self.repeated_errors > 3:
            return False, "Repeated errors detected"
        return True, "OK"
```

**What You'll Build:**
- CircuitBreaker class
- Iteration limits
- Error pattern detection
- Output repetition detection

**Key Takeaway:** Safety limits prevent runaway costs and infinite loops.

---

### Lab 07: Confidence-Based Retry

**Objectives:**
- Use AI confidence scores
- Implement adaptive retry
- Balance quality vs cost

**Prerequisites:**
- Lab 06 completed

**Core Concept:**
```python
result = ai.complete_with_confidence(task)

if result.confidence >= 0.9:
    mark_complete(task)
elif result.confidence >= 0.7 and task.attempts > 2:
    mark_complete(task)  # Good enough after retries
else:
    mark_for_retry(task)
```

**What You'll Build:**
- Confidence threshold system
- Adaptive thresholds based on attempts
- Cost tracking and limits

**Key Takeaway:** Confidence scores enable smart retry decisions.

---

## Advanced Labs

### Lab 08: Building an Orchestrator

**Objectives:**
- Understand orchestration architecture
- Build a simple orchestrator
- Handle orchestrator lifecycle

**Prerequisites:**
- Labs 01-07 completed

**Core Concept:**
```python
class Orchestrator:
    def __init__(self, task_store, executor, verifier):
        self.task_store = task_store
        self.executor = executor
        self.verifier = verifier

    def run(self):
        while self.has_work():
            task = self.get_next()
            result = self.executor.execute(task)
            if self.verifier.verify(result):
                self.complete(task, result)
            else:
                self.retry_or_fail(task)
```

**What You'll Build:**
- Orchestrator class with pluggable components
- Execution strategies
- State management

**Key Takeaway:** Orchestrators compose smaller pieces into reliable workflows.

---

### Lab 09: Multi-Agent Patterns

**Objectives:**
- Understand agent roles
- Implement agent communication
- Coordinate multiple agents

**Prerequisites:**
- Lab 08 completed

**Core Concept:**
```python
# Specialist agents
planner = Agent(role="planner")
implementer = Agent(role="implementer")
reviewer = Agent(role="reviewer")

# Pipeline
plan = planner.execute(task)
implementation = implementer.execute(task, plan)
review = reviewer.execute(implementation)
```

**What You'll Build:**
- Agent base class
- Role-based agents
- Simple pipeline coordination

**Key Takeaway:** Specialized agents can outperform generalist approaches.

---

### Lab 10: Gating and Drift Prevention

**Objectives:**
- Implement pre/post gates
- Detect and prevent drift
- Handle gate failures

**Prerequisites:**
- Lab 09 completed

**Core Concept:**
```python
def gated_execute(task):
    # Pre-gate
    if not passes_pre_gate(task):
        return reject("Pre-conditions not met")

    result = execute(task)

    # Post-gate
    if not passes_post_gate(result):
        return rollback("Post-conditions failed")

    return commit(result)
```

**What You'll Build:**
- Gate framework
- Pre and post condition checks
- Drift detection with embeddings

**Key Takeaway:** Gates catch problems before they compound.

---

### Lab 11: Self-Play Oscillation

**Objectives:**
- Understand self-play patterns
- Implement proposer/critic loop
- Handle convergence

**Prerequisites:**
- Lab 10 completed

**Core Concept:**
```python
while not converged:
    proposal = proposer.generate(task, feedback)
    critique = critic.evaluate(proposal)

    if critique.approved:
        return proposal
    else:
        feedback = critique.feedback
```

**What You'll Build:**
- Self-play loop
- Convergence detection
- Oscillation prevention

**Key Takeaway:** Self-play catches issues that single-pass misses.

---

### Lab 12: Memory Integration (Minna)

**Objectives:**
- Understand persistent memory
- Integrate Minna Memory
- Enable cross-session continuity

**Prerequisites:**
- Lab 11 completed

**Core Concept:**
```python
# At session start
prior_context = memory.recall(entity="project")

# During work
memory.store(entity="project", attribute="progress", value=state)

# At session end
memory.summarize_session(session_id, summary)
```

**What You'll Build:**
- Memory-aware orchestrator
- Progress persistence
- Error pattern learning

**Key Takeaway:** Memory enables learning across sessions.

---

## Integration Labs

### Lab 13: MCP Server Deployment

**Objectives:**
- Understand MCP architecture
- Deploy your orchestrator as MCP
- Test with Claude Desktop

**Prerequisites:**
- Labs 01-12 completed

**Core Concept:**
```python
from fastmcp import FastMCP

mcp = FastMCP("my-orchestrator")

@mcp.resource("task://queue")
def get_queue():
    return task_store.get_all()

@mcp.tool()
def add_task(description: str):
    return task_store.add(description)
```

**What You'll Build:**
- MCP server wrapping your orchestrator
- Resources for state inspection
- Tools for task management

**Key Takeaway:** MCP makes your orchestrator accessible to AI tools.

---

### Lab 14: Claude Code Skill Development

**Objectives:**
- Understand Claude Code skills
- Create a custom skill
- Test in Claude Code

**Prerequisites:**
- Lab 13 completed

**Core Concept:**
```yaml
---
name: my-loop
description: Custom orchestration loop
---

# My Loop Skill

When the user says `/myloop`, do:
1. Check for pending tasks
2. Execute the loop
3. Report results
```

**What You'll Build:**
- SKILL.md file
- Command implementations
- Integration with your MCP server

**Key Takeaway:** Skills make orchestration accessible via natural language.

---

### Lab 15: End-to-End Workflow

**Objectives:**
- Connect all components
- Build complete pipeline
- Handle real-world scenarios

**Prerequisites:**
- All previous labs completed

**Architecture:**
```
User Request
     │
     ▼
Claude Code + Skill
     │
     ▼
MCP Server (Tier 3)
     │
     ▼
Orchestrator
     │
     ├── Task Manager
     ├── Tool Calling
     ├── Circuit Breaker
     ├── Gating
     └── Memory
     │
     ▼
Results + Persistence
```

**What You'll Build:**
- Complete end-to-end system
- Error handling and recovery
- Monitoring and logging

**Key Takeaway:** Real systems require all pieces working together.

---

## Supplementary Materials

### Quick Reference Cards
- Loop patterns cheat sheet
- Tool calling syntax reference
- MCP resource/tool templates

### Code Templates
- Basic loop starter
- Task manager template
- Circuit breaker template
- MCP server template

### Troubleshooting Guide
- Common errors and fixes
- Debugging strategies
- Performance optimization

---

## Next Steps After Curriculum

1. **Explore frameworks**: LangChain, CrewAI, AutoGen
2. **Advanced patterns**: Multi-agent swarms, hierarchical orchestration
3. **Production deployment**: Monitoring, scaling, cost management
4. **Contribute**: Share your improvements back to 8me

---

*This curriculum is part of the 8me-showcase educational platform.*
