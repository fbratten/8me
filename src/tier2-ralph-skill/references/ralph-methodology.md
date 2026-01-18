# The Ralph Wiggum Methodology

> "Don't aim for perfection. Loop persistently until done."

## Origin

Named after the Simpsons character Ralph Wiggum - known for oblivious but relentless persistence. The methodology was popularized by Geoffrey Huntley for autonomous AI coding workflows.

**Historical note:** For those of us who've been in the AI trenches, this simple loop-until-done pattern was *the* common approach before all the bells and whistles arrived - before sophisticated gating mechanisms, multi-agent orchestration frameworks, state machines, and the explosion of agentic tooling we see today. Sometimes the old ways persist because they work. While modern systems add layers of complexity for edge cases and scale, the humble persistent loop remains surprisingly effective for many real-world tasks.

## Core Insight

LLMs are stochastic. They might not nail it the first time. Instead of fighting this:

```
Traditional: One perfect shot → Failure = Start over
Ralph Way:   Many attempts × Verification → Eventually correct
```

## The Formula

```
Success = Imperfect AI × Persistent Loop × External Verification
```

- **Imperfect AI**: Accept that outputs need checking
- **Persistent Loop**: Keep trying until verified
- **External Verification**: Don't trust - verify with tests, files, reality

## Stateful World, Stateless Agent

The key architectural insight:

```
┌─────────────────────────────────────────────────────────────┐
│                    EXTERNAL STATE                           │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐   │
│  │  Files   │  │  Tests   │  │   Git    │  │   Logs   │   │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘   │
│                         ▲                                   │
│                         │ read/write                        │
│                         │                                   │
│  ┌──────────────────────┴───────────────────────────────┐  │
│  │              STATELESS AGENT                          │  │
│  │  - No memory between runs                            │  │
│  │  - Reads state from world                            │  │
│  │  - Writes results to world                           │  │
│  │  - Can be reset without losing progress              │  │
│  └───────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

Progress is stored externally. If the agent crashes, restarts, or runs out of context - the work remains.

## Circuit Breakers

Persistence doesn't mean infinite. Always include:

1. **Iteration limits** - Hard cap on total attempts
2. **Error detection** - Stop if same error repeats
3. **Output hashing** - Detect identical outputs (stuck)

## When to Use

**Good for:**
- Multi-step coding tasks
- Bug fixing with tests
- Documentation generation
- Repetitive operations

**Less suited for:**
- Creative work requiring human judgment
- Tasks with no clear "done" state
- One-shot queries

## Further Reading

- Geoffrey Huntley's original posts on Ralph methodology
- Anthropic's Claude Code documentation
- MCP (Model Context Protocol) for tool integration
