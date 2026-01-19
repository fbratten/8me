# Orchestration Fundamentals

> From simple loops to sophisticated agent coordination

## The Core Loop

Every orchestration pattern builds on this foundation:

```
┌─────────────────────────────────────────────────────────┐
│                    The Basic Loop                       │
├─────────────────────────────────────────────────────────┤
│                                                         │
│    ┌─────────┐      ┌─────────┐      ┌─────────┐       │
│    │  READ   │─────▶│ EXECUTE │─────▶│ VERIFY  │       │
│    │  Task   │      │  Task   │      │ Result  │       │
│    └─────────┘      └─────────┘      └────┬────┘       │
│         ▲                                  │            │
│         │                    ┌─────────────┴─────────┐ │
│         │              FAIL ▼                  PASS ▼  │
│         │           ┌─────────┐            ┌─────────┐ │
│         └───────────│  RETRY  │            │  NEXT   │ │
│                     └─────────┘            └─────────┘ │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

## Pseudo-code Patterns

### Pattern 1: Basic Loop (Tier 0)

The simplest possible implementation:

```python
def basic_loop(tasks):
    """
    Loop through tasks until all complete.
    No verification, no retry logic.
    """
    while tasks:
        task = tasks.pop(0)
        result = execute(task)
        save_result(task, result)
    return "All tasks complete"
```

**Use when:** Learning, prototyping, tasks that can't fail

---

### Pattern 2: Verification Loop (Tier 1)

Adds verification and retry:

```python
def verified_loop(tasks, max_retries=3):
    """
    Loop with verification and retry logic.
    Tasks stay in queue until verified.
    """
    while tasks:
        task = tasks[0]  # Peek, don't pop

        result = execute(task)
        verified = verify(result, task.criteria)

        if verified:
            tasks.pop(0)
            save_result(task, result)
        else:
            task.attempts += 1
            if task.attempts >= max_retries:
                tasks.pop(0)
                mark_failed(task)

    return get_summary()
```

**Use when:** Results need validation, failures are acceptable with limits

---

### Pattern 3: Confidence-Based Loop (Tier 1 Enhanced)

Uses AI self-assessment:

```python
def confidence_loop(tasks, min_confidence=0.85):
    """
    Loop until AI reports high confidence.
    Leverages tool calling for structured verification.
    """
    while tasks:
        task = tasks[0]

        # AI provides structured response with confidence
        response = call_ai_with_tools(task, tools=[
            "complete_task(result, confidence, notes)",
            "fail_task(reason)",
            "request_clarification(question)"
        ])

        if response.tool == "complete_task":
            if response.confidence >= min_confidence:
                tasks.pop(0)
                save_result(task, response.result)
            else:
                # Confidence too low, retry
                task.attempts += 1

        elif response.tool == "fail_task":
            tasks.pop(0)
            mark_failed(task, response.reason)

        elif response.tool == "request_clarification":
            # Could auto-answer or queue for human
            handle_clarification(task, response.question)

    return get_summary()
```

**Use when:** AI judgment is valuable, structured output needed

---

### Pattern 4: State Machine Loop

For tasks with defined transitions:

```python
class TaskState(Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    REVIEW = "review"
    COMPLETED = "completed"
    FAILED = "failed"

def state_machine_loop(task_store):
    """
    Tasks transition through states.
    Different handlers for each state.
    """
    while has_work(task_store):
        # Get next actionable task
        task = get_next_task(task_store)

        if task.state == TaskState.PENDING:
            start_task(task)
            task.state = TaskState.IN_PROGRESS

        elif task.state == TaskState.IN_PROGRESS:
            result = execute(task)
            task.result = result
            task.state = TaskState.REVIEW

        elif task.state == TaskState.REVIEW:
            if verify(task.result):
                task.state = TaskState.COMPLETED
            else:
                task.state = TaskState.PENDING  # Back to queue
                task.attempts += 1

        save_task(task)

    return summarize(task_store)
```

**Use when:** Complex workflows, audit trails needed, multiple handlers

---

## External vs Internal Verification

### External Verification (Recommended)

The AI's output is verified by something outside the AI:
- Test runner
- Type checker
- Human review
- Another AI instance

```python
def external_verify(result, criteria):
    """Non-AI verification"""
    if criteria.type == "tests":
        return run_tests(result.code)
    elif criteria.type == "build":
        return build_project(result.code)
    elif criteria.type == "lint":
        return lint_check(result.code)
    return True  # Fallback
```

### Internal Verification (AI Self-Check)

The AI judges its own output:
- Confidence scoring
- Self-critique
- Structured tool responses

```python
def internal_verify(result, task):
    """AI self-verification via second call"""
    response = call_ai(
        f"Review this result for task '{task.description}':\n"
        f"{result}\n\n"
        f"Is this complete and correct? Reply with confidence 0-1."
    )
    return float(response) >= 0.85
```

### Hybrid Approach (Best of Both)

```python
def hybrid_verify(result, task):
    """Combine external checks with AI confidence"""
    # First: hard external checks
    if task.has_tests and not run_tests(result):
        return False, "Tests failed"

    if task.has_types and not type_check(result):
        return False, "Type errors"

    # Then: AI confidence check
    confidence = get_ai_confidence(result, task)
    if confidence < 0.7:
        return False, f"Low confidence: {confidence}"

    return True, "Verified"
```

---

## Circuit Breakers

Safety mechanisms to prevent infinite loops:

```python
class CircuitBreaker:
    def __init__(self, max_iterations=50, max_errors=5):
        self.iterations = 0
        self.errors = []
        self.outputs = []
        self.max_iterations = max_iterations
        self.max_errors = max_errors

    def record_iteration(self) -> bool:
        """Returns False if limit reached"""
        self.iterations += 1
        return self.iterations < self.max_iterations

    def record_error(self, error: str) -> bool:
        """Returns False if too many similar errors"""
        self.errors.append(error)
        # Detect repeating errors
        recent = self.errors[-3:]
        if len(recent) == 3 and len(set(recent)) == 1:
            return False  # Same error 3 times
        return len(self.errors) < self.max_errors

    def record_output(self, output: str) -> bool:
        """Returns False if output is repeating"""
        output_hash = hash(output)
        if output_hash in self.outputs[-5:]:
            return False  # Repeated output
        self.outputs.append(output_hash)
        return True

    def should_continue(self) -> bool:
        """Check all conditions"""
        return (
            self.iterations < self.max_iterations and
            self.check_error_pattern() and
            self.check_output_pattern()
        )
```

---

## Key Takeaways

1. **Start simple**: Basic loop is fine for many use cases
2. **Add verification**: External verification is more reliable than internal
3. **Limit iterations**: Always have circuit breakers
4. **State machines**: Scale better than ad-hoc status tracking
5. **Tool calling**: Structured AI output beats parsing free text

---

*Next: [Pattern Library](./02-patterns.md) - Advanced patterns for sophisticated orchestration*
