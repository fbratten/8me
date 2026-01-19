# Orchestration Providers

> Comparison of major AI agent orchestration frameworks (2025-2026)

## Overview

The orchestration landscape has evolved rapidly. Here we compare the major players and show how they implement the patterns from our [Pattern Library](./02-patterns.md).

## Quick Comparison

| Framework | Focus | Best For | Complexity |
|-----------|-------|----------|------------|
| **LangChain/LangGraph** | Chains & graphs | Complex workflows | High |
| **CrewAI** | Multi-agent teams | Role-based collaboration | Medium |
| **AutoGen (Microsoft)** | Conversational | Agent chat/debate | Medium |
| **Semantic Kernel** | Enterprise | .NET/enterprise integration | High |
| **Haystack** | Pipelines | RAG & search | Medium |
| **DSPy (Stanford)** | Programmatic | Prompt optimization | Medium-High |
| **SPINE** | Context engineering | Claude Code, multi-provider, observability | Low-Medium |

## Comprehensive Feature Matrix

| Feature | LangChain | CrewAI | AutoGen | SPINE |
|---------|-----------|--------|---------|-------|
| **Multi-Provider** | ✅ Generic | ⚠️ Limited | ✅ Generic | ✅ Optimized per task |
| **Self-Play/Debate** | ⚠️ Manual | ⚠️ Critic agent | ✅ Group chat | ✅ DIALECTIC |
| **Oscillation Detection** | ❌ | ❌ | ❌ | ✅ 3-pattern |
| **Conflict Resolution** | ❌ | ❌ | ❌ | ✅ 6-type |
| **Atomic Instrumentation** | ⚠️ Callbacks | ❌ | ⚠️ Limited | ✅ ToolEnvelope |
| **Context Stacks** | ⚠️ Templates | ❌ Prompts | ❌ Prompts | ✅ 6-layer YAML |
| **Token Optimization** | ❌ | ❌ | ❌ | ✅ 57-87% savings |
| **Tiered Enforcement** | ❌ | ❌ | ❌ | ✅ Tier 1/2/3 |
| **MCP Native** | ❌ | ❌ | ❌ | ✅ |
| **Graceful Degradation** | ⚠️ | ❌ | ⚠️ | ✅ |
| **Cross-Session Memory** | ⚠️ External | ❌ | ⚠️ External | ✅ Minna |
| **Health Monitoring** | ❌ | ❌ | ❌ | ✅ |

---

## 1. LangChain / LangGraph

**Type:** Chain-based orchestration with graph support
**Language:** Python, JavaScript
**Website:** langchain.com

### Approach

LangChain pioneered the "chain" concept - composable units of LLM interaction:

```python
# LangChain style
from langchain import LLMChain, PromptTemplate

# Simple chain
chain = LLMChain(
    llm=ChatOpenAI(),
    prompt=PromptTemplate.from_template("Answer: {question}")
)

result = chain.run("What is 2+2?")
```

### LangGraph (Advanced)

For complex state machines and cycles:

```python
# LangGraph style - state machines
from langgraph.graph import StateGraph

workflow = StateGraph(AgentState)

# Add nodes
workflow.add_node("plan", planner_node)
workflow.add_node("execute", executor_node)
workflow.add_node("review", reviewer_node)

# Add edges with conditions
workflow.add_edge("plan", "execute")
workflow.add_conditional_edges(
    "execute",
    should_review,
    {"yes": "review", "no": "end"}
)

app = workflow.compile()
```

### Patterns Implemented

- ✅ Basic loops (chains)
- ✅ State machines (LangGraph)
- ✅ Multi-agent (agents)
- ⚠️ Self-play (manual implementation)
- ⚠️ Drift prevention (not built-in)

### Pros/Cons

| Pros | Cons |
|------|------|
| Huge ecosystem | Complexity can explode |
| Many integrations | Rapid API changes |
| Good documentation | Abstraction overhead |
| Active community | Learning curve |

---

## 2. CrewAI

**Type:** Multi-agent team orchestration
**Language:** Python
**Website:** crewai.com

### Approach

CrewAI focuses on agent "roles" working as a team:

```python
from crewai import Agent, Task, Crew

# Define agents with roles
researcher = Agent(
    role="Researcher",
    goal="Research topics thoroughly",
    backstory="Expert researcher with attention to detail"
)

writer = Agent(
    role="Writer",
    goal="Write clear, engaging content",
    backstory="Experienced technical writer"
)

# Define tasks
research_task = Task(
    description="Research the topic: {topic}",
    agent=researcher
)

write_task = Task(
    description="Write article based on research",
    agent=writer
)

# Create crew
crew = Crew(
    agents=[researcher, writer],
    tasks=[research_task, write_task],
    process="sequential"  # or "hierarchical"
)

result = crew.kickoff(inputs={"topic": "AI orchestration"})
```

### Patterns Implemented

- ✅ Multi-agent coordination
- ✅ Role-based execution
- ⚠️ Basic loops (task sequences)
- ⚠️ Self-play (manual with critic agent)
- ❌ Built-in gating

### Pros/Cons

| Pros | Cons |
|------|------|
| Intuitive role model | Less flexible than graphs |
| Easy multi-agent | Limited state management |
| Good for teams | Newer, less mature |
| Clear mental model | Role overlap issues |

---

## 3. AutoGen (Microsoft)

**Type:** Conversational multi-agent
**Language:** Python
**Website:** microsoft.github.io/autogen

### Approach

AutoGen models agents as conversation participants:

```python
from autogen import AssistantAgent, UserProxyAgent

# Assistant agent (AI)
assistant = AssistantAgent(
    name="assistant",
    llm_config={"model": "gpt-4"}
)

# User proxy (can execute code)
user_proxy = UserProxyAgent(
    name="user_proxy",
    human_input_mode="NEVER",
    code_execution_config={"work_dir": "coding"}
)

# Start conversation
user_proxy.initiate_chat(
    assistant,
    message="Write a Python function to calculate fibonacci"
)
```

### Self-Play in AutoGen

```python
# Two agents debating
critic = AssistantAgent(
    name="critic",
    system_message="You are a code reviewer. Find issues."
)

coder = AssistantAgent(
    name="coder",
    system_message="You write code. Address feedback."
)

# Group chat for debate
groupchat = GroupChat(
    agents=[coder, critic],
    messages=[],
    max_round=10
)
```

### Patterns Implemented

- ✅ Multi-agent (native)
- ✅ Self-play (group chat)
- ✅ Basic loops (conversation rounds)
- ⚠️ Gating (manual checks)
- ⚠️ Drift prevention (not built-in)

### Pros/Cons

| Pros | Cons |
|------|------|
| Natural conversation model | Can be verbose |
| Built-in code execution | Complex for simple tasks |
| Good for debate/review | Message overhead |
| Microsoft backing | Overkill for basic loops |

---

## 4. Semantic Kernel (Microsoft)

**Type:** Enterprise AI orchestration
**Language:** Python, C#, Java
**Website:** learn.microsoft.com/semantic-kernel

### Approach

Enterprise-focused with plugin architecture:

```python
from semantic_kernel import Kernel
from semantic_kernel.functions import KernelFunction

kernel = Kernel()

# Add AI service
kernel.add_service(AzureChatCompletion(...))

# Define semantic function
summarize = KernelFunction.from_prompt(
    "Summarize this text: {{$input}}"
)

# Execute
result = await kernel.invoke(summarize, input=long_text)
```

### Patterns Implemented

- ✅ Plugins (tools)
- ✅ Planners (auto-orchestration)
- ⚠️ Multi-agent (via plugins)
- ❌ Built-in self-play
- ⚠️ Enterprise integrations

### Pros/Cons

| Pros | Cons |
|------|------|
| Enterprise ready | Heavier setup |
| Multi-language | Microsoft ecosystem focus |
| Azure integration | Less community content |
| Planner feature | Steeper learning curve |

---

## 5. Haystack

**Type:** Pipeline-based NLP/LLM orchestration
**Language:** Python
**Website:** haystack.deepset.ai

### Approach

Focused on RAG and document processing pipelines:

```python
from haystack import Pipeline
from haystack.components.generators import OpenAIGenerator
from haystack.components.retrievers import InMemoryBM25Retriever

# Build pipeline
pipeline = Pipeline()
pipeline.add_component("retriever", InMemoryBM25Retriever(...))
pipeline.add_component("generator", OpenAIGenerator())

# Connect components
pipeline.connect("retriever", "generator")

# Run
result = pipeline.run({"retriever": {"query": "What is AI?"}})
```

### Patterns Implemented

- ✅ Pipelines (chains)
- ✅ RAG workflows
- ⚠️ Basic loops (pipeline cycles)
- ❌ Multi-agent
- ❌ Self-play

### Pros/Cons

| Pros | Cons |
|------|------|
| Great for RAG | Not for multi-agent |
| Clean pipeline API | Limited orchestration |
| Document focus | Narrow use case |
| Good eval tools | Less flexible |

---

## 6. DSPy (Stanford)

**Type:** Programmatic LLM compilation
**Language:** Python
**Website:** github.com/stanfordnlp/dspy

### Approach

Treats prompting as a compilation problem:

```python
import dspy

# Define signature (input/output spec)
class QA(dspy.Signature):
    """Answer questions based on context."""
    context = dspy.InputField()
    question = dspy.InputField()
    answer = dspy.OutputField()

# Create module
qa_module = dspy.ChainOfThought(QA)

# Compile with training data
teleprompter = dspy.BootstrapFewShot()
compiled_qa = teleprompter.compile(qa_module, trainset=examples)

# Use
result = compiled_qa(context="...", question="...")
```

### Patterns Implemented

- ✅ Programmatic prompts
- ✅ Automatic optimization
- ⚠️ Basic loops (module chains)
- ⚠️ Self-play (via assertions)
- ❌ Multi-agent

### Pros/Cons

| Pros | Cons |
|------|------|
| Automatic optimization | Paradigm shift required |
| Reproducible | Academic origin |
| Assertions built-in | Steeper learning curve |
| Research-backed | Less production examples |

---

## 7. SPINE (Featured)

**Type:** Context engineering & multi-provider orchestration
**Focus:** Claude Code integration, MCP-native, observability

### Approach

SPINE uses a different philosophy - context stacks, self-play, and atomic instrumentation:

```python
# SPINE-style context engineering (conceptual)
context_stack = ContextStack([
    SystemContext("You are a careful code reviewer"),
    ProjectContext.from_claude_md("./CLAUDE.md"),
    TaskContext(current_task),
    HistoryContext(recent_actions)
])

# Self-play via DIALECTIC
result = dialectic_loop(
    task=task,
    context=context_stack,
    max_rounds=5
)
```

### Multi-Provider Support

SPINE supports multiple LLM providers with **provider-specific optimization**:

| Provider | Best For |
|----------|----------|
| **Anthropic (Claude)** | Planning atoms (decompose_task, coordination) |
| **OpenAI (GPT)** | Execution atoms (run_shell, apply_patch, code) |
| **Google Gemini** | MCP resource atoms (multimodal, images, PDFs) |
| **xAI Grok** | Discovery atoms (real-time, social, live events) |

```python
# Provider-optimized routing (conceptual)
if task.type == "planning":
    provider = "anthropic:claude-opus-4-5"
elif task.type == "execution":
    provider = "openai:gpt-5.1"
elif task.type == "multimodal":
    provider = "gemini:gemini-3-pro"
```

### Atomic Instrumentation (ToolEnvelope)

Every tool/LLM call is wrapped in a universal envelope for traceability:

```python
envelope = ToolEnvelope(
    tool_id="mcp:browser-mcp:screenshot",
    correlation_id=uuid4(),
    trace_ids={"root": root_id, "parent": parent_id, "span": span_id},
    execution_mode="ASYNC",
    priority="HIGH",
    retry_strategy="EXPONENTIAL_BACKOFF",
    sandbox_profile="NETWORK_DISABLED"
)
```

### Advanced Features

| Feature | Description |
|---------|-------------|
| **Oscillation Detection** | 3-pattern detection (same error, file loop, A-B-A-B alternation) |
| **Conflict Resolution** | 6-type detection (factual, definitional, temporal, scope, metric, interpretive) |
| **Token Optimization** | 57-87% savings via code-to-call-tools pattern |
| **Fan-Out Pattern** | Parallel execution with graceful degradation |
| **Health Monitoring** | Component-level checks (LLM, memory, filesystem) |
| **Tiered Enforcement** | Tier 1/2/3 protocol for balancing capability vs overhead |

### Key Differentiators

| Feature | Traditional | SPINE |
|---------|-------------|-------|
| **Context** | Per-call prompts | 6-layer constitution stacks (YAML) |
| **Tools** | Function calling | MCP resources & tools |
| **Verification** | Post-hoc | Built into loop |
| **Memory** | External DB | Minna Memory (integrated) |
| **Providers** | Single provider | Multi-provider with routing |
| **Instrumentation** | Callbacks | ToolEnvelope + TraceScope (universal) |
| **Conflict Handling** | None | 6-type detection + synthesis |
| **Degradation** | Fail hard | Graceful fallback |

### Patterns Implemented

- ✅ Self-play (DIALECTIC)
- ✅ Oscillation detection (3 patterns)
- ✅ Gating (tiered enforcement)
- ✅ Drift prevention (intent anchoring)
- ✅ MCP integration (native)
- ✅ Multi-provider routing
- ✅ Atomic instrumentation
- ✅ Fan-out/pipeline patterns
- ✅ Conflict resolution
- ✅ Health monitoring

### Why SPINE for 8me?

1. **Native Claude integration**: Built for Claude Code
2. **Context engineering**: First-class 6-layer context stacks
3. **MCP-native**: Uses MCP for tools and resources
4. **Minna Memory**: Cross-session persistence built-in
5. **Multi-provider**: Route to optimal provider per task type
6. **Observability**: Full instrumentation with ToolEnvelope
7. **Graceful degradation**: Optional integrations, fallbacks built-in

---

## Choosing a Framework

### Decision Tree

```
Do you need multi-agent?
├─ No → Do you need RAG?
│       ├─ Yes → Haystack
│       └─ No → Simple loop (8me Tier 0-1)
│
└─ Yes → Do agents need to debate?
         ├─ Yes → AutoGen or SPINE
         └─ No → Do you need role-based teams?
                 ├─ Yes → CrewAI
                 └─ No → LangGraph
```

### Recommendations by Use Case

| Use Case | Recommended |
|----------|-------------|
| Learning orchestration | 8me Tier 0-1 |
| Simple automation | 8me Tier 1-2 |
| Claude Code integration | SPINE |
| Complex workflows | LangGraph |
| Team simulation | CrewAI |
| Code review/debate | AutoGen |
| RAG systems | Haystack |
| Enterprise/.NET | Semantic Kernel |
| Research/optimization | DSPy |

---

## The 8me Philosophy

Before reaching for a framework, consider:

1. **Do you need it?** Simple loops solve many problems
2. **Complexity cost**: Frameworks add abstraction overhead
3. **Debugging difficulty**: More layers = harder debugging
4. **Lock-in risk**: Framework APIs change frequently

The 8me progression:
- **Tier 0**: Understand the raw loop
- **Tier 1**: Add verification and safety
- **Tier 2**: Integrate with Claude Code
- **Tier 3**: Add MCP for external state
- **Tier 3.5**: Understand when to use frameworks
- **Then**: Choose framework if needed

---

*Next: [SPINE Integration](./04-spine-integration.md) - How SPINE implements these patterns*
