# SPINE Integration

> How SPINE implements orchestration patterns for Claude Code

## Overview

SPINE (Software Project Intelligence & Navigation Engine) takes a different approach to orchestration. Instead of building complex agent graphs, it focuses on **context engineering**, **self-play validation**, and **intelligent multi-provider routing**.

## Key Differentiators

| Feature | What It Does |
|---------|--------------|
| **Multi-Provider Routing** | Routes tasks to optimal LLM (Claude/GPT/Gemini/Grok) |
| **6-Layer Context Stacks** | Constitution-based prompt engineering |
| **DIALECTIC Self-Play** | Thesis/antithesis/synthesis debate |
| **Atomic Instrumentation** | ToolEnvelope wraps every call |
| **Oscillation Detection** | 3-pattern stuck state detection |
| **Conflict Resolution** | 6-type contradiction handling |
| **Token Optimization** | 57-87% savings via code-to-call-tools |
| **Graceful Degradation** | Optional integrations, built-in fallbacks |

## Core Concepts

### 1. Context Stacks

SPINE manages context as layered stacks, not flat prompts:

```
┌─────────────────────────────────────────────────────────┐
│                    Context Stack                        │
├─────────────────────────────────────────────────────────┤
│                                                         │
│    ┌───────────────────────────────────────────┐       │
│    │ System Context (base personality/rules)   │ L1    │
│    └───────────────────────────────────────────┘       │
│                        ▲                                │
│    ┌───────────────────────────────────────────┐       │
│    │ Project Context (CLAUDE.md, structure)    │ L2    │
│    └───────────────────────────────────────────┘       │
│                        ▲                                │
│    ┌───────────────────────────────────────────┐       │
│    │ Task Context (current goal, constraints)  │ L3    │
│    └───────────────────────────────────────────┘       │
│                        ▲                                │
│    ┌───────────────────────────────────────────┐       │
│    │ History Context (recent actions, state)   │ L4    │
│    └───────────────────────────────────────────┘       │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

### Pseudo-code

```python
class ContextStack:
    """
    Layered context management.
    Higher layers can reference lower layers.
    """
    def __init__(self):
        self.layers = []

    def push(self, context_layer):
        """Add context layer to stack"""
        self.layers.append(context_layer)

    def compile(self):
        """Compile stack into final context"""
        compiled = []
        for layer in self.layers:
            compiled.append(layer.render())
        return "\n\n".join(compiled)

    def with_task(self, task):
        """Create new stack with task context added"""
        new_stack = ContextStack()
        new_stack.layers = self.layers.copy()
        new_stack.push(TaskContext(task))
        return new_stack


# Usage
base_stack = ContextStack()
base_stack.push(SystemContext.from_file("system.md"))
base_stack.push(ProjectContext.from_claude_md("CLAUDE.md"))

# For specific task
task_stack = base_stack.with_task(current_task)
task_stack.push(HistoryContext(recent_actions))

prompt = task_stack.compile()
```

---

### 2. DIALECTIC Methodology

SPINE's self-play pattern for quality assurance:

```
┌─────────────────────────────────────────────────────────┐
│                       DIALECTIC                         │
├─────────────────────────────────────────────────────────┤
│                                                         │
│    THESIS ──────────► ANTITHESIS ──────────► SYNTHESIS  │
│    (Propose)           (Critique)             (Merge)   │
│                                                         │
│    ┌─────────┐       ┌─────────┐       ┌─────────┐     │
│    │ Generate│──────►│ Challenge│──────►│ Resolve │     │
│    │ Solution│       │ Solution │       │ Conflict│     │
│    └─────────┘       └─────────┘       └─────────┘     │
│         │                 │                 │           │
│         ▼                 ▼                 ▼           │
│    "Here's my         "But what         "Final          │
│     approach"          about X?"        version"        │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

### Pseudo-code

```python
def dialectic_loop(task, context_stack, max_rounds=5):
    """
    SPINE's self-play implementation.

    Three phases per round:
    1. THESIS: Generate proposal
    2. ANTITHESIS: Challenge proposal
    3. SYNTHESIS: Resolve conflicts
    """
    state = {
        "thesis": None,
        "antithesis": None,
        "synthesis": None,
        "round": 0
    }

    for round in range(max_rounds):
        state["round"] = round

        # Phase 1: THESIS (Propose)
        state["thesis"] = generate_thesis(
            task,
            context_stack,
            previous_synthesis=state.get("synthesis")
        )

        # Phase 2: ANTITHESIS (Challenge)
        state["antithesis"] = generate_antithesis(
            task,
            context_stack,
            thesis=state["thesis"]
        )

        # Check if no challenges remain
        if state["antithesis"].is_empty():
            return {
                "status": "converged",
                "result": state["thesis"],
                "rounds": round + 1
            }

        # Phase 3: SYNTHESIS (Resolve)
        state["synthesis"] = generate_synthesis(
            task,
            context_stack,
            thesis=state["thesis"],
            antithesis=state["antithesis"]
        )

        # Check for convergence
        if is_stable(state):
            return {
                "status": "stable",
                "result": state["synthesis"],
                "rounds": round + 1
            }

    return {
        "status": "max_rounds",
        "result": state["synthesis"],
        "rounds": max_rounds
    }


def generate_thesis(task, context, previous=None):
    """Generate or refine proposal"""
    if previous:
        prompt = f"""
        Previous synthesis: {previous}

        Task: {task.description}

        Generate an improved proposal that addresses previous feedback.
        """
    else:
        prompt = f"""
        Task: {task.description}

        Generate your best proposal for solving this task.
        """

    return call_ai(context.with_prompt(prompt))


def generate_antithesis(task, context, thesis):
    """Challenge the proposal"""
    prompt = f"""
    Task: {task.description}

    Proposal to challenge:
    {thesis}

    As a critical reviewer:
    1. What could go wrong?
    2. What's missing?
    3. What assumptions are questionable?

    If the proposal is solid, respond with "No challenges."
    """

    return call_ai(context.with_prompt(prompt))


def generate_synthesis(task, context, thesis, antithesis):
    """Resolve thesis and antithesis into improved solution"""
    prompt = f"""
    Task: {task.description}

    Original proposal:
    {thesis}

    Challenges raised:
    {antithesis}

    Create a synthesis that:
    1. Keeps the strengths of the proposal
    2. Addresses the valid challenges
    3. Explains trade-offs for challenges not addressed
    """

    return call_ai(context.with_prompt(prompt))
```

---

### 3. Tiered Enforcement

SPINE uses task tiers to determine orchestration complexity:

| Tier | Description | Requirements |
|------|-------------|--------------|
| **1** | Simple, single-file | Direct execution OK |
| **2** | Multi-file, features | SHOULD use subagents |
| **3** | Architecture, research | MUST use subagents + MCP |

### Pseudo-code

```python
class TieredEnforcer:
    """
    Enforce orchestration requirements based on task tier.
    """

    def classify_task(self, task) -> int:
        """Classify task into tier 1, 2, or 3"""
        # Heuristics
        if self._is_simple_edit(task):
            return 1
        elif self._is_multi_file(task):
            return 2
        elif self._is_architectural(task):
            return 3
        return 1  # Default to simple

    def enforce(self, task, execution_plan):
        """Enforce tier requirements"""
        tier = self.classify_task(task)

        if tier == 1:
            # No special requirements
            return True, "Tier 1: Direct execution allowed"

        elif tier == 2:
            # Should use subagents
            if not execution_plan.uses_subagents:
                return True, "Tier 2: Subagents recommended but not required"
            return True, "Tier 2: Compliant"

        elif tier == 3:
            # Must use subagents and MCP
            if not execution_plan.uses_subagents:
                return False, "Tier 3: Subagents required"
            if not execution_plan.uses_mcp:
                return False, "Tier 3: MCP integration required"
            return True, "Tier 3: Compliant"

    def _is_simple_edit(self, task):
        keywords = ["fix typo", "add comment", "rename", "simple"]
        return any(kw in task.description.lower() for kw in keywords)

    def _is_multi_file(self, task):
        keywords = ["refactor", "feature", "implement", "add"]
        return any(kw in task.description.lower() for kw in keywords)

    def _is_architectural(self, task):
        keywords = ["architecture", "design", "research", "ui", "database"]
        return any(kw in task.description.lower() for kw in keywords)
```

---

### 4. Adaptive MCP Orchestrator

SPINE's three pillars for MCP integration:

```
┌─────────────────────────────────────────────────────────┐
│              Adaptive MCP Orchestrator                  │
├─────────────────────────────────────────────────────────┤
│                                                         │
│   ┌─────────────┐  ┌─────────────┐  ┌─────────────┐    │
│   │   Pillar 1  │  │   Pillar 2  │  │   Pillar 3  │    │
│   │   CONTEXT   │  │   MEMORY    │  │   TOOLS     │    │
│   │  AWARENESS  │  │ PERSISTENCE │  │ ORCHESTRATION│   │
│   └──────┬──────┘  └──────┬──────┘  └──────┬──────┘    │
│          │                │                │            │
│          ▼                ▼                ▼            │
│   Reads CLAUDE.md   Uses Minna      Routes to MCP      │
│   Adapts to project Memory for      servers based on   │
│   structure/rules   cross-session   task requirements  │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

### Pseudo-code

```python
class AdaptiveMCPOrchestrator:
    """
    SPINE's MCP integration layer.
    Three pillars: Context, Memory, Tools
    """

    def __init__(self, mcp_registry):
        self.mcp_registry = mcp_registry
        self.context_loader = ContextLoader()
        self.memory = MinnaMemory()

    # === PILLAR 1: Context Awareness ===

    def load_project_context(self, project_path):
        """
        Load project-specific context from CLAUDE.md
        and other project files.
        """
        claude_md = self.context_loader.load(
            f"{project_path}/CLAUDE.md"
        )

        return ProjectContext(
            rules=claude_md.get_rules(),
            structure=claude_md.get_structure(),
            capabilities=claude_md.get_mcp_servers()
        )

    # === PILLAR 2: Memory Persistence ===

    def remember(self, entity, attribute, value):
        """Store information for cross-session persistence"""
        return self.memory.store(
            entity=entity,
            attribute=attribute,
            value=value
        )

    def recall(self, entity=None, attribute=None):
        """Recall stored information"""
        return self.memory.recall(
            entity=entity,
            attribute=attribute
        )

    def get_project_memories(self, project_name):
        """Get all memories for a project"""
        return self.memory.recall(entity=project_name)

    # === PILLAR 3: Tool Orchestration ===

    def route_to_mcp(self, task):
        """
        Determine which MCP server(s) should handle task.
        """
        required_capabilities = self.analyze_task(task)

        selected_servers = []
        for capability in required_capabilities:
            server = self.mcp_registry.get_server_for(capability)
            if server:
                selected_servers.append(server)

        return selected_servers

    def analyze_task(self, task):
        """Determine what capabilities a task needs"""
        capabilities = []

        if "browser" in task.description or "screenshot" in task.description:
            capabilities.append("browser-mcp")

        if "research" in task.description:
            capabilities.append("research-agent-mcp")

        if "remember" in task.description or "recall" in task.description:
            capabilities.append("minna-memory")

        if "audit" in task.description or "debt" in task.description:
            capabilities.append("paaf")

        return capabilities

    def execute_with_fallback(self, task, primary_server):
        """
        Execute with fallback if primary fails.
        """
        try:
            return primary_server.execute(task)
        except MCPConnectionError:
            # Fallback to alternative or direct execution
            fallback = self.mcp_registry.get_fallback(primary_server)
            if fallback:
                return fallback.execute(task)
            else:
                return self.execute_directly(task)
```

---

### 5. Oscillation Detection

SPINE detects and handles oscillation (going in circles):

```python
class OscillationDetector:
    """
    Detect when execution is oscillating without progress.
    """

    def __init__(self, window_size=5, similarity_threshold=0.85):
        self.history = []
        self.window_size = window_size
        self.threshold = similarity_threshold

    def record(self, state):
        """Record a state for oscillation detection"""
        state_hash = self.hash_state(state)
        self.history.append({
            "hash": state_hash,
            "state": state,
            "timestamp": now()
        })

    def is_oscillating(self) -> bool:
        """
        Check if recent states show oscillation pattern.
        Oscillation = returning to previous states.
        """
        if len(self.history) < self.window_size:
            return False

        recent = self.history[-self.window_size:]
        hashes = [s["hash"] for s in recent]

        # Check for repeated patterns
        # Pattern: A → B → A → B (oscillation)
        unique_hashes = set(hashes)
        if len(unique_hashes) <= 2:
            # Only 2 unique states in window = oscillation
            return True

        return False

    def get_escape_strategy(self):
        """
        Suggest strategy to break out of oscillation.
        """
        return {
            "strategy": "inject_novelty",
            "actions": [
                "Add new constraint to task",
                "Request human input",
                "Try different approach",
                "Accept current best and move on"
            ]
        }
```

---

### 6. Multi-Provider Routing

SPINE routes tasks to the optimal LLM provider based on task type:

```
┌─────────────────────────────────────────────────────────┐
│                Multi-Provider Routing                   │
├─────────────────────────────────────────────────────────┤
│                                                         │
│   Task Analysis ──► Provider Selection ──► Execution   │
│                                                         │
│   ┌─────────────────────────────────────────────────┐  │
│   │ PLANNING tasks → Anthropic Claude Opus 4.5      │  │
│   │   (decompose_task, coordination, architecture)   │  │
│   └─────────────────────────────────────────────────┘  │
│                                                         │
│   ┌─────────────────────────────────────────────────┐  │
│   │ EXECUTION tasks → OpenAI GPT-5.1                │  │
│   │   (run_shell, apply_patch, code generation)     │  │
│   └─────────────────────────────────────────────────┘  │
│                                                         │
│   ┌─────────────────────────────────────────────────┐  │
│   │ MULTIMODAL tasks → Google Gemini-3-Pro          │  │
│   │   (images, PDFs, screenshots, diagrams)         │  │
│   └─────────────────────────────────────────────────┘  │
│                                                         │
│   ┌─────────────────────────────────────────────────┐  │
│   │ DISCOVERY tasks → xAI Grok 4.1                  │  │
│   │   (real-time, social, live events, trending)    │  │
│   └─────────────────────────────────────────────────┘  │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

### Pseudo-code

```python
class MultiProviderRouter:
    """
    Route tasks to optimal LLM provider based on task type.
    """

    PROVIDER_MAP = {
        "planning": "anthropic:claude-opus-4-5",
        "execution": "openai:gpt-5.1",
        "multimodal": "gemini:gemini-3-pro",
        "discovery": "xai:grok-4.1",
        "default": "anthropic:claude-opus-4-5"  # Claude-first bias
    }

    def route(self, task):
        """Select optimal provider for task"""
        task_type = self.classify_task(task)
        provider = self.PROVIDER_MAP.get(task_type, self.PROVIDER_MAP["default"])
        return provider

    def classify_task(self, task):
        """Classify task into type categories"""
        desc = task.description.lower()

        if any(kw in desc for kw in ["plan", "design", "architect", "coordinate"]):
            return "planning"
        elif any(kw in desc for kw in ["run", "execute", "shell", "code", "patch"]):
            return "execution"
        elif any(kw in desc for kw in ["image", "pdf", "screenshot", "diagram"]):
            return "multimodal"
        elif any(kw in desc for kw in ["real-time", "news", "trending", "social"]):
            return "discovery"
        else:
            return "default"

    def execute_with_provider(self, task):
        """Execute task with optimal provider"""
        provider = self.route(task)
        client = self.get_client(provider)

        # Wrap in ToolEnvelope for observability
        envelope = ToolEnvelope(
            tool_id=f"llm:{provider}",
            task_type=self.classify_task(task)
        )

        result = client.complete(task, envelope=envelope)
        return result
```

---

### 7. Conflict Resolution

SPINE detects and resolves conflicts across multi-agent outputs:

```python
class ConflictResolver:
    """
    Resolve contradictions across specialist agents.
    """

    CONFLICT_TYPES = [
        "factual",       # Mutually exclusive claims
        "definitional",  # Same term used differently
        "temporal",      # Different time windows
        "scope",         # Different contexts
        "metric",        # Different evaluation criteria
        "interpretive"   # Different judgments/weighting
    ]

    def detect_conflicts(self, outputs: list) -> list:
        """Find conflicts across agent outputs"""
        conflicts = []

        for i, output_a in enumerate(outputs):
            for j, output_b in enumerate(outputs[i+1:], i+1):
                conflict = self.compare_outputs(output_a, output_b)
                if conflict:
                    conflicts.append({
                        "agent_a": output_a.agent_id,
                        "agent_b": output_b.agent_id,
                        "type": conflict.type,
                        "claims": conflict.conflicting_claims
                    })

        return conflicts

    def resolve(self, conflicts: list) -> dict:
        """Resolve conflicts using synthesis strategies"""
        resolutions = []

        for conflict in conflicts:
            if conflict["type"] in ["scope", "temporal"]:
                # Reconcile via context
                resolution = self.reconcile_context(conflict)
            elif conflict["type"] == "factual":
                # Prefer explicit evidence
                resolution = self.prefer_evidence(conflict)
            else:
                # Generate verification prompt
                resolution = self.generate_verification(conflict)

            resolutions.append(resolution)

        return {
            "conflicts_found": len(conflicts),
            "resolutions": resolutions
        }
```

---

## SPINE vs Traditional Orchestration

| Aspect | Traditional (LangChain, etc.) | SPINE |
|--------|------------------------------|-------|
| **Primary Unit** | Chains/Nodes | Context Stacks |
| **Verification** | Post-hoc | DIALECTIC (built-in) |
| **Memory** | External DB | Minna Memory (native) |
| **Tools** | Function calling | MCP Resources + Tools |
| **Configuration** | Code-based | CLAUDE.md declarative |
| **Self-play** | Manual setup | DIALECTIC native |
| **Drift Prevention** | Not built-in | Intent anchoring |
| **Multi-Provider** | Generic support | Optimized routing per task |
| **Conflict Resolution** | None | 6-type detection + synthesis |
| **Observability** | Callbacks only | ToolEnvelope + TraceScope |
| **Token Optimization** | None | 57-87% savings |

---

## Integration with 8me

8me's tiers map to SPINE capabilities:

| 8me Tier | SPINE Usage |
|----------|-------------|
| Tier 0 | None (pure learning) |
| Tier 1 | Circuit breaker patterns |
| Tier 2 | Skill integration, context loading |
| Tier 3 | MCP resources and tools |
| Tier 3.5 | DIALECTIC, oscillation detection |
| Tier 4 | Full Adaptive MCP Orchestrator |

---

*Next: [Minna Memory Showcase](./05-minna-memory.md) - Cross-session persistence for AI agents*
