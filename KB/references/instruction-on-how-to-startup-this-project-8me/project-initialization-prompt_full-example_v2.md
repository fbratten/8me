# (PROJECT SPECIFICS) — Bootstrap Header (NEW + UPDATE MODE)

## 0) Mode
This instruction applies to BOTH:
- **New project initialization**, and
- **Already-started project continuation / update**.

If the project already exists, treat this header as an **audit + reconciliation layer**:
- Detect what’s missing “overall” (header + later instruction sections + project files).
- Normalize and update the canonical identifiers here at the top.
- Then proceed with the rest of the instruction.

---

## 1) Canonical Project Identity (MUST be stabilized before work starts)

**Canonical identity string (use in logs, memory, commits, tasks):**
`[{{REFERENCE_NAME}}] {{PROJECT_NAME}} @ {{PROJECT_WIN_PATH}}`

### Required fields
- `{{PROJECT_NAME}}`      = Human-friendly name (e.g., "Music Video Creator")
- `{{REFERENCE_NAME}}`    = Internal reference label (e.g., "PROJ-DARK-SHARK")
- `{{PROJECT_WIN_PATH}}`  = Full Windows path (e.g., `D:\temp\myprojects\Music-Video-Creator`)

### Optional but recommended
- `{{PRIMARY_LANGUAGE}}`  = default Python unless overridden
- `{{ALLOWED_TECH}}`      = libs/tools explicitly allowed
- `{{DISALLOWED_TECH}}`   = libs/tools explicitly disallowed
- `{{REPO_URL}}`          = if exists

---

## 2) “Overall Missing” Reconciliation (CRITICAL FOR ALREADY-STARTED PROJECTS)

Before doing any implementation work, perform this reconciliation:

### 2.1 Scan this instruction (the entire prompt)
- Search for any later mentions of:
  - project name, label/reference name, project path,
  - technologies, constraints, deliverables, inputs/outputs,
  - or any explicit overrides.
- If later sections define values that conflict with this header:
  - Prefer the **most specific and most recently updated** value.
  - Then **update this header** so the canonical identity is correct.

### 2.2 Scan the project itself (if the folder exists, preferably by using existing MCP Servers (and tools) provided)
In `{{PROJECT_WIN_PATH}}`:
- Check project root for: `README.md`, `README.*`, `project-init*`, `PROJECT*`, `CLAUDE.md`, `NEXT.md`.
- Check `KB/` and all subfolders for context.
- If these files reveal missing/stronger definitions (tech stack, objective, constraints):
  - Extract and **fill missing header fields** (PRIMARY_LANGUAGE, ALLOWED_TECH, etc.)
  - Populate the dynamic mission section (Objective/Deliverables/Constraints) later in this instruction.

### 2.3 Determine what’s “missing overall”
Treat a field as missing if:
- It is empty in this header AND not defined later in this instruction, AND not discoverable from project docs.
When anything required is missing, apply the “Missing-Info Gate” below.

---

## 3) Missing-Info Gate (ASK or AUTO-RESOLVE depending on field)

### 3.1 If ANY of these are missing: PROJECT_NAME or PROJECT_WIN_PATH
STOP and ask in one shot:
1) What is `{{PROJECT_NAME}}`?
2) What is `{{PROJECT_WIN_PATH}}`?

#### 3.2.1 Locate the latest Control Tower JSON
Check:
`D:\temp\myprojects\golden-thread-system\src\app\`
Find files named like:
`control_tower_backup_YYYY-MM-DD.json`
Select the latest by:
1) Date in filename (preferred), else
2) File modified time.

**3) Dedupe scan (by PROJECT_NAME)**
After selecting the latest JSON file, scan it for an existing project entry matching:
- `project_name` == `{{PROJECT_NAME}}` (case-insensitive, trimmed)
If the JSON schema uses a different key than `project_name` (e.g. `name`, `title`), detect it by inspecting nearby existing entries and use the same key consistently.
 
If a matching project is found:
- If that entry contains a reference label field (e.g., `reference_name`), set:
  - `{{REFERENCE_NAME}}` = the existing `reference_name`
- **STOP** the REFERENCE_NAME auto-generation + append flow.
- Continue with the next step in this instruction at **"## 4) Context Recovery..."**.

#### 3.2.2 Generate a new randomized reference name
Create a new reference name with this exact format:
`PROJ-{{A}}-{{B}}`
Where:
- `{{A}}` is 4–5 uppercase letters
- `{{B}}` is 4–5 uppercase letters

**Randomization rule (works in deterministic environments too):**
- Use a seed string: `{{PROJECT_NAME}}|{{PROJECT_WIN_PATH}}|{{CURRENT_DATE}}|{{CURRENT_TIME}}`
- Produce a short hash (e.g., SHA1), map bytes to A–Z, take 4–5 letters for A and 4–5 for B.
- Example outputs: `PROJ-SOLAR-SPARK`, `PROJ-HYPER-BASE`

(If true randomness is available, you may use it; otherwise use the seeded-hash method above.)

#### 3.2.3 Append a new “project post” into the latest JSON file
Open the latest `control_tower_backup_....json` and inspect the beginning to identify:
- The existing “project record” structure (field names, casing, ordering),
- Where the project list lives (commonly an array like `projects`, `items`, `entries`, etc.).

Then:
- Create a new record matching that structure.
- Include at minimum:
  - `reference_name`: the generated `PROJ-...-...`
  - `project_name`: `{{PROJECT_NAME}}` (format/casing exactly like existing entries)
  - `project_path`: `{{PROJECT_WIN_PATH}}` (format exactly like existing entries)
  - `created_at` or equivalent date field, if the file uses one
- Append it as a **new entry** (do not overwrite existing entries).

**Formatting rule:**  
The new entry must match the same formatting conventions “as seen in the beginning of this file”:
- same key order (if consistently used),
- same naming conventions,
- same date format,
- same nesting level.

After writing, set:
- `{{REFERENCE_NAME}}` in THIS instruction header to the generated value.

#### 3.2.4 If the JSON file cannot be found or schema is unclear
Then ask:
1) Confirm if the Golden Thread path is correct
2) Provide either:
   - the correct folder path, or
   - a snippet of the JSON structure (first ~50 lines)
So the new entry can be appended correctly.

---

## 4) Context Recovery When Tech / Background / Objective is missing

If technology, background, constraints, deliverables, or objectives are missing or vague:
1) Read:
   - `{{PROJECT_WIN_PATH}}\KB\` and all subfolders
   - any root `README*`
   - any `project-init*` docs
   - `CLAUDE.md` and `NEXT.md` if present
2) Extract:
   - domain intent (what the project is for)
   - current state (what exists already)
   - any declared tech stack or constraints
3) Use this to fill:
   - `{{PRIMARY_LANGUAGE}}`, `{{ALLOWED_TECH}}`, `{{DISALLOWED_TECH}}`
   - Mission #3 (Objective, Deliverables, Inputs/Outputs, Constraints, Style intent)

If still unclear after reading docs:
Ask only the missing pieces (not everything), e.g.:
- “Confirm top 3 deliverables”
- “Confirm output format expectations (mp4 codec/resolution/fps)”
- “Confirm allowed libs / disallowed libs”

---

## 5) Working Directory Declaration (NON-NEGOTIABLE)

We are working on:
- Project: `{{PROJECT_NAME}}`
- Reference label: `{{REFERENCE_NAME}}`
- Location (Windows): `{{PROJECT_WIN_PATH}}`

When referencing the project anywhere (notes, memory, commits, tasks), ALWAYS include:
`[{{REFERENCE_NAME}}] {{PROJECT_NAME}}`

---

# (MISSION STATEMENT) — Core + Dynamic #3

## 1) Implement and follow SPINE
Implement and use SPINE capabilities for this project and comply with the **INSTRUCTION "SPINE"** below.

## 2) Leverage Anthropic Skills + MCP
Throughout this project, actively leverage Anthropic Skills + MCP.

## 3) Project-Specific Objective (DYNAMIC — MUST be defined or derived)
Populate from (a) later instruction sections, else (b) project docs (KB/README/project-init), else (c) ask for missing parts.

- **Objective:** `{{PROJECT_OBJECTIVE}}`
- **Deliverables:** `{{DELIVERABLES_LIST}}`
- **Inputs:** `{{INPUTS}}`
- **Outputs:** `{{OUTPUTS}}`
- **Constraints:** `{{CONSTRAINTS}}`
- **Style intent:** `{{STYLE_INTENT}}`

---

# (LEVERAGE CAPABILITIES INSTRUCTION)
### INSTRUCTION "SPINE"

(also found here --> original instruction **Location:** `D:\temp\myprojects\spine\_templates\project-initialization-prompt.md`)


# Initialize New Project: [PROJECT_NAME]

## Environment Context

You are operating in **WSL Ubuntu** on a Windows 11 host. The filesystem is mirrored:
- **Windows path:** `D:\temp\myprojects\[PROJECT_NAME]`
- **WSL path:** `/mnt/d/temp/myprojects/[PROJECT_NAME]`

**Use WSL bash for all commands** (not PowerShell). All paths in commands should use the `/mnt/d/...` format.

---

## ⚠️ SPINE Boundary - READ THIS FIRST

**SPINE is a REFERENCE framework, not your working directory.**

| Location | Permission | Purpose |
|----------|------------|----------|
| `/mnt/d/temp/myprojects/spine/` | **READ-ONLY** | Reference protocols, templates, patterns |
| `/mnt/d/temp/myprojects/[PROJECT_NAME]/` | **READ-WRITE** | Your working directory - ALL file operations here |

### What you CAN do with SPINE:
- ✅ READ protocols from `spine/_protocols/`
- ✅ READ templates from `spine/_templates/`
- ✅ REFERENCE patterns and conventions
- ✅ COPY templates TO your project (then modify the copy)

### What you must NEVER do with SPINE:
- ❌ CREATE files in the SPINE folder
- ❌ MODIFY any SPINE files
- ❌ DELETE anything from SPINE
- ❌ Add your project to any SPINE registry/config

**If you need to reference a SPINE file, read it and apply the knowledge in YOUR project folder.**

All `git`, `mkdir`, file creation, and editing commands target `/mnt/d/temp/myprojects/[PROJECT_NAME]/` only.

---

## Phase 1: Git Initialization

Initialize git repository with the following configuration:

```bash
cd /mnt/d/temp/myprojects/[PROJECT_NAME]
git init
git branch -M main
git config user.name "fbratten"
git config user.email "jack.rumble556@passfwd.com"
```

Create initial `.gitignore`:
```
# Python
__pycache__/
*.py[cod]
*$py.class
.Python
venv/
.venv/
*.egg-info/
.pytest_cache/

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Project specific
logs/
*.log
.env
.env.local

# Don't ignore
!archived/
```

In addition use also 'gitkeep', and 'worktree'.
 

---

## Phase 2: Project Structure

Create the following directory structure:

```
/mnt/d/temp/myprojects/[PROJECT_NAME]/
│
├── .claude/                    # Claude Code settings (auto-created)
│
├── ai-memory/                  # AI context persistence
│   ├── shared/                 # Context all AI roles read
│   │   ├── project-context.md  # What this project is about
│   │   ├── architecture.md     # System design decisions
│   │   └── decisions.md        # Key decisions log
│   ├── architect/              # Claude Opus workspace
│   │   └── context.md
│   ├── implementer/            # Claude Sonnet workspace
│   │   └── context.md
│   ├── advisor/                # Advisory/review workspace
│   │   └── context.md
│   └── backlog/                # Future work tracking
│       ├── features.md
│       └── bugs.md
│
├── KB/                         # Knowledge base (project starter info)
│   ├── references/             # Source materials, original ideas
│   └── research/               # Research findings
│
├── scenarios/                  # SPINE context stack scenarios (.yaml)
│
├── src/                        # Source code
│
├── tests/                      # Test files
│
├── docs/                       # Documentation
│
├── scripts/                    # Utility scripts
│
├── outputs/                    # Generated deliverables
│
├── screenshots/                # Visual captures (browser-mcp, etc.)
│
├── archived/                   # NEVER DELETE - archive here instead
│   └── README.md               # Archive policy documentation
│
├── CLAUDE.md                   # Main project context (generated by smart-inventory)
├── NEXT.md                     # Task tracking
├── README.md                   # Project overview
└── CHANGELOG.md                # Version history
```

---

## Phase 3: Copy MCP Configuration

Copy the `.mcp.json` from SPINE (the canonical source):

```bash
cp /mnt/d/temp/myprojects/spine/.mcp.json /mnt/d/temp/myprojects/[PROJECT_NAME]/
```

This provides access to:
- `smart-inventory` - CLAUDE.md generation
- `next-conductor` - NEXT.md task tracking
- `paaf` - Project audits, documentation health, technical debt scanning
- `browser-mcp` - Visual testing and screenshots
- `content-extractor-mcp` - Screenshot analysis, OCR text extraction (companion to browser-mcp)
- `research-agent-mcp` - Research workflows
- `research-notes-mcp` - Note processing
- `research-log-mcp` - Research logging
- `evaluation-mcp` - Rubric-based evaluation and ranking

---

## Phase 3.5: Configure Minna Memory (MANDATORY)

**Minna Memory is a MANDATORY component for SPINE-managed projects.** It provides persistent cross-session memory that dramatically improves context continuity.

### Why Minna Memory is Mandatory

1. **Session Continuity** - Remember decisions, patterns, and context across Claude Code sessions
2. **Error Resolution** - Never solve the same error twice; store resolutions for future reference
3. **Architectural Consistency** - ADRs persist and inform future decisions
4. **Learning** - Track which tools/approaches work best for which task types
5. **Stakeholder Preferences** - Remember code style, naming conventions, review focus areas

### 3.5.1 Create .spine folder and config

```bash
mkdir -p /mnt/d/temp/myprojects/[PROJECT_NAME]/.spine
```

Copy the Minna config template:
```bash
cp /mnt/d/temp/myprojects/spine/_templates/spine-config.json /mnt/d/temp/myprojects/[PROJECT_NAME]/.spine/config.json
```

Edit `.spine/config.json` to set your project ID:
```json
{
  "project_id": "[PROJECT_NAME]",
  "project_label": "[PROJECT_LABEL]",

  "minna": {
    "enabled": true,
    "database": ".spine/minna.db",
    "auto_summarize": true,

    "entity_types_available": [
      "person",
      "project",
      "concept",
      "topic",
      "preference"
    ],

    "naming_conventions": {
      "_comment": "Use CONCEPT type with prefixed names for semantic subtypes",
      "adrs": "adr:[PROJECT_NAME]:{id}",
      "errors": "error:[PROJECT_NAME]:{hash}",
      "tasks": "task:[PROJECT_NAME]:{id}",
      "tools": "tool:[PROJECT_NAME]:{name}",
      "resolutions": "resolution:[PROJECT_NAME]:{hash}",
      "patterns": "pattern:[PROJECT_NAME]:{name}"
    },

    "memory_attributes": [
      "decision", "rationale", "alternatives", "trade_offs",
      "task_outcome", "error_pattern", "error_signature", "resolution",
      "tool_success", "tool_failure"
    ],

    "context_enrichment": {
      "enabled": true,
      "include_decisions": true,
      "include_patterns": true,
      "include_error_resolutions": true,
      "max_memories_per_category": 10
    }
  }
}
```

### 3.5.2 Verify minna-memory in .mcp.json

Ensure `.mcp.json` includes minna-memory (should already be there from Phase 3):
```json
"minna-memory": {
  "command": "bash",
  "args": ["-c", "cd /mnt/d/temp/myprojects/mem-system-lite-mcp && .venv/bin/python -m mem_system_lite.server"],
  "env": {
    "MINNA_DB_PATH": "/mnt/d/temp/myprojects/[PROJECT_NAME]/.spine/minna.db"
  }
}
```

### 3.5.3 Entity Type Constraints (CRITICAL)

**The MCP server only accepts 5 entity types.** This is a hard constraint from the underlying system.

| Valid Type | Use For |
|------------|---------|
| `person` | People, contacts, stakeholders |
| `project` | Project records |
| `concept` | **Everything else** - ADRs, errors, tasks, tools, patterns |
| `topic` | Topics, categories |
| `preference` | Stored preferences |

**Use naming conventions to distinguish subtypes:**

| Subtype | Naming Pattern | Example |
|---------|----------------|---------|
| ADRs | `adr:{project}:{id}` | `adr:my-project:auth-jwt` |
| Errors | `error:{project}:{hash}` | `error:my-project:12345678` |
| Tasks | `task:{project}:{id}` | `task:my-project:task-001` |
| Tools | `tool:{project}:{name}` | `tool:my-project:grep` |
| Resolutions | `resolution:{project}:{hash}` | `resolution:my-project:87654321` |
| Patterns | `pattern:{project}:{name}` | `pattern:my-project:singleton` |

### 3.5.4 Available MCP Tools (16 tools)

| Tool | Purpose |
|------|---------|
| `memory_store` | Store a memory about an entity |
| `memory_search` | Full-text search across memories |
| `memory_recall` | Recall memories with filters |
| `memory_who` | Get comprehensive entity profile |
| `memory_add_entity` | Create a new entity |
| `memory_get_entity` | Get entity by name |
| `memory_find_entities` | Find entities by type or query |
| `memory_relate` | Create relationship between entities |
| `memory_get_related` | Get related entities |
| `preference_set` | Store a preference |
| `preference_get` | Retrieve a preference |
| `session_summarize` | Store session summary |
| `context_recent` | Get recent session context |
| `memory_stats` | Get memory statistics |
| `conflicts_detect` | Find conflicting memories |
| `memory_consolidate` | Consolidate duplicate memories |

### 3.5.5 Usage Patterns

**Pattern 1: Store an Architectural Decision (ADR)**
```
# Create the entity
mcp__minna-memory__memory_add_entity
  name: "adr:[PROJECT_NAME]:database-choice"
  entity_type: "concept"

# Store the decision
mcp__minna-memory__memory_store
  entity: "adr:[PROJECT_NAME]:database-choice"
  attribute: "decision"
  value: "Use PostgreSQL for primary database"
  context: "Evaluated against MySQL, SQLite, MongoDB"

# Store the rationale
mcp__minna-memory__memory_store
  entity: "adr:[PROJECT_NAME]:database-choice"
  attribute: "rationale"
  value: "Better JSON support, robust ACID compliance, good Python libraries"

# Store trade-offs
mcp__minna-memory__memory_store
  entity: "adr:[PROJECT_NAME]:database-choice"
  attribute: "trade_offs"
  value: "More complex setup than SQLite, requires separate server"
```

**Pattern 2: Store an Error Resolution**
```
# Create error entity (use hash of error message for ID)
mcp__minna-memory__memory_add_entity
  name: "error:[PROJECT_NAME]:module-not-found-xyz"
  entity_type: "concept"

# Store the error pattern
mcp__minna-memory__memory_store
  entity: "error:[PROJECT_NAME]:module-not-found-xyz"
  attribute: "error_pattern"
  value: "ModuleNotFoundError: No module named 'xyz'"

# Store the resolution
mcp__minna-memory__memory_store
  entity: "error:[PROJECT_NAME]:module-not-found-xyz"
  attribute: "resolution"
  value: "Run: pip install xyz-package (note: package name differs from import name)"
```

**Pattern 3: Query Before Deciding**
```
# Before making an architectural decision, check for prior context
mcp__minna-memory__memory_search
  query: "database SQL postgres"

# Check for related ADRs
mcp__minna-memory__memory_search
  query: "adr:[PROJECT_NAME]"
```

**Pattern 4: Set Stakeholder Preferences**
```
mcp__minna-memory__preference_set
  category: "code_style"
  key: "line_length"
  value: "100"

mcp__minna-memory__preference_set
  category: "review_focus"
  key: "priorities"
  value: "security, performance, maintainability"
```

### 3.5.6 When to Use Minna Memory

| Situation | Action |
|-----------|--------|
| Making an architectural decision | Store as ADR with rationale and alternatives |
| Solving a tricky error | Store error pattern and resolution |
| Discovering a pattern that works | Store as pattern for future reference |
| Learning stakeholder preferences | Store as preferences |
| Starting a new session | Query for recent context and relevant ADRs |
| Before making any significant choice | Search for related prior decisions |

### 3.5.7 References

| Resource | Location |
|----------|----------|
| Core library | `D:\temp\myprojects\mem-system-lite-mcp` |
| Integration package | `D:\temp\myprojects\spine-integrations` [PROJ-SOLAR-SPARK] |
| Strategy docs | `spine/ai-memory/integrations/minna-memory-integration.md` |
| Implementation tasks | `spine/ai-memory/integrations/minna-implementation-tasks.md` |
| Interface comparison | `spine/ai-memory/integrations/minna-interface-comparison.md` |
| Config template | `spine/_templates/spine-config.json` |

---

## Phase 4: Archive Policy Setup

Create `archived/README.md` with this content:

```markdown
# Archive Policy

**NEVER DELETE FILES - ALWAYS ARCHIVE HERE**

## Structure
```
archived/
├── YYYY-MM-DD/           # Date-based folders
│   ├── original-path/    # Mirrors original location
│   └── deletion-log.md   # Why files were archived
```

## Process
1. Create date folder: `YYYY-MM-DD`
2. Create subfolder matching original path
3. Move files (don't copy)
4. Document reason in `deletion-log.md`

## Example
To archive `src/old-module.py`:
```bash
mkdir -p archived/2025-12-14/src
mv src/old-module.py archived/2025-12-14/src/
echo "old-module.py - Replaced by new-module.py" >> archived/2025-12-14/deletion-log.md
```
```

---

## Phase 5: Read KB Folder (If Present)

**Before generating any project context files**, check if `/mnt/d/temp/myprojects/[PROJECT_NAME]/KB/` contains starter materials.

If KB has content:
1. Read all files in `KB/` and `KB/references/`
2. Use this understanding to populate `ai-memory/shared/project-context.md`
3. Extract any architectural hints for `ai-memory/shared/architecture.md`
4. Note any decisions already made for `ai-memory/shared/decisions.md`

If KB is empty:
- Create placeholder files with "To be defined" content
- Flag this in NEXT.md as a task: "[ ] Populate KB with project starter materials"

---

## Phase 6: Run Smart-Inventory Analysis

Use the `smart-inventory` MCP server to generate `CLAUDE.md`:

```
Call: analyze_project_smart
Parameters:
  project_path: "/mnt/d/temp/myprojects/[PROJECT_NAME]"
  force_mode: "NEW"
  preserve_custom: true
```

⚠️ **CRITICAL WARNING:** After this initial analysis, **DO NOT run `analyze_project_smart` again** without explicit instruction. Running it will **overwrite CLAUDE.md** without warning, losing all custom sections that have been added!

If CLAUDE.md needs updating later, either:
- Manually edit the custom sections (between `CUSTOM-START` and `CUSTOM-END` markers)
- Or use `update_project_context` which preserves custom sections

---

## Phase 7: Add SPINE Integration to CLAUDE.md

After smart-inventory generates CLAUDE.md, add the SPINE tiered protocol snippet at the TOP of the file (after the title, before the auto-generated content).

Insert this block:

```markdown
---

## MANDATORY: SPINE Tiered Usage Protocol

**This project uses SPINE for orchestration. You MUST follow the tiered enforcement protocol.**

### Quick Reference

| Tier | When | Requirements |
|------|------|--------------|
| **Tier 1** | Single-file, simple tasks | Direct implementation OK |
| **Tier 2** | Multi-file, new features | SHOULD use subagents, document if skipped |
| **Tier 3** | Architecture, research, UI-heavy | MUST use subagents and MCP |

### Full Protocol Location

`D:\temp\myprojects\spine\_protocols\tiered-spine-usage.md`

Or WSL: `/mnt/d/temp/myprojects/spine/_protocols/tiered-spine-usage.md`

### Available Capabilities

**Native Subagents (Task tool):**

| Subagent | Model | Purpose |
|----------|-------|---------|
| `Explore` | Fast | Codebase exploration, file discovery |
| `Plan` | Opus | Architecture planning, implementation design |
| `code-architect` | Opus | System design, architectural decisions |
| `research-coordinator` | Opus | Multi-source research |
| `context-engineer` | Opus | Context stack design |
| `visual-tester` | Haiku | UI verification via browser |

**Model Strategy:** Claude Opus 4.5 for all substantive work.

**MCP Servers:**
- `browser-mcp` - Visual testing, screenshots
- `content-extractor-mcp` - Screenshot analysis, OCR, UI region detection
- `next-conductor` - Task tracking (NEXT.md)
- `paaf` - Project audits, doc health, technical debt
- `evaluation-mcp` - Rubric-based evaluation and ranking
- `smart-inventory` - CLAUDE.md generation
- `research-agent-mcp` - Research workflows

**Optional Integrations:**

| Integration | Purpose | Documentation |
|-------------|---------|---------------|
| **MCP Orchestrator** | Intelligent tool routing (SPINE decides WHEN, Orchestrator decides HOW) | `spine/ai-memory/integrations/mcp-orchestrator-integration.md` |
| **Minna Memory** | Persistent memory via AgenticLoop callbacks | `spine/ai-memory/integrations/minna-memory-integration.md` |

Both integrations follow graceful degradation - SPINE works normally if unavailable.

**Minna Memory (mem-system-lite-mcp):**
- Per-project database at `.spine/minna.db`
- Implementation: [spine-integrations](https://github.com/fbratten/spine-integrations) [PROJ-SOLAR-SPARK]
- Features: Cross-session memory, error pattern storage, context enrichment

### Before Completing Any Task

1. Classify the task tier (1/2/3)
2. If Tier 2: Use recommended capabilities or document why skipped
3. If Tier 3: Use required capabilities, document usage

### Documentation Template (Tier 2/3)

```
SPINE Usage (Tier [2/3]):
- Subagents used:
  - [subagent_type]: [purpose]
- MCP servers used:
  - [server]: [purpose]
- Screenshots: [location if applicable]
- Skipped (with reason): [capability]: [reason]
```

---
```

---

## Phase 8: Initialize NEXT.md

Create `NEXT.md` with initial structure:

```markdown
# NEXT.md - [PROJECT_NAME]

> Task tracking for SPINE orchestration

## 🎯 Current Focus
**Phase 1** - Project initialization and setup

---

## 📋 Backlog

### Phase 1 - Setup
- [ ] Review KB materials and refine project-context.md
- [ ] Define initial architecture in ai-memory/shared/architecture.md
- [ ] Create first scenario in scenarios/
- [ ] Initial commit with project scaffold

### Phase 2 - MVP (To Be Defined)
- [ ] ...

---

## ✅ Completed

### Initialization (YYYY-MM-DD)
- [x] Git repository initialized
- [x] Project structure created
- [x] .mcp.json configured
- [x] smart-inventory analysis (CLAUDE.md generated)
- [x] SPINE integration added

---

## 🚧 Blocked
_Nothing blocked_

---

## 📝 Session Notes

### YYYY-MM-DD - Project Initialization
**Agent:** Claude Code

**Actions:**
- Initialized git (main branch, fbratten)
- Created SPINE-compatible project structure
- Ran smart-inventory analysis
- Added SPINE tiered protocol to CLAUDE.md

**Next:** Review KB, define MVP phases
```

---

## Phase 9: Initial Git Commit

```bash
cd /mnt/d/temp/myprojects/[PROJECT_NAME]
git add .
git commit -m "chore: initialize SPINE-managed project structure

- Git configured (main branch, fbratten)
- ai-memory/ structure with shared/architect/implementer/advisor/backlog
- KB/ for project starter materials
- scenarios/ for SPINE context stacks
- Archive policy established (never delete)
- .mcp.json from reference project
- CLAUDE.md generated via smart-inventory
- SPINE tiered protocol integrated
- NEXT.md task tracking initialized"
```

---

## ✅ Initialization Complete Checklist

After completing all phases, verify:

- [ ] Git initialized with correct user (fbratten) and email
- [ ] All directories created per structure
- [ ] `.mcp.json` copied and present (includes minna-memory)
- [ ] `.spine/config.json` created with correct project_id
- [ ] `archived/README.md` documents the archive policy
- [ ] KB folder checked for starter materials
- [ ] `CLAUDE.md` generated by smart-inventory
- [ ] CLAUDE.md add info in doc header about "SPINE" capabilities and mandatory instruction following - info found here "D:\temp\myprojects\spine\_protocols\SPINE-INIT.md"
- [ ] SPINE tiered protocol added to CLAUDE.md
- [ ] `NEXT.md` created with initial tasks
- [ ] **Minna Memory tested** - Restart Claude Code, then test with `mcp__minna-memory__memory_stats`
- [ ] Initial commit made
- [ ] **REMEMBER:** Do not run `analyze_project_smart` again without explicit instruction!

---

## 📌 Key Reminders for Ongoing Work

1. **Never delete files** - Move to `archived/YYYY-MM-DD/` instead
2. **Classify every task** by SPINE tier before starting
3. **Document SPINE usage** for Tier 2/3 tasks
4. **Update NEXT.md** after each work session
5. **Don't re-run smart-inventory analyze** - it overwrites CLAUDE.md!
6. **Use Minna Memory ALWAYS** - Store every ADR, error resolution, and learned pattern
7. **Search Minna before deciding** - Query for prior context before making architectural choices
8. **Store error resolutions** - When you solve a tricky error, store it for future sessions

---

## 🔧 Customization Points

Replace these placeholders before using:
- `[PROJECT_NAME]` - Your project folder name
- `YYYY-MM-DD` - Current date for commits/archives

Optional adjustments:
- Add/remove directories in Phase 2 based on project needs
- Modify `.gitignore` for project-specific patterns
- Add project-specific MCP servers to `.mcp.json`

---

## Phase 10: Configure Claude Code Permissions and Hooks

Create `.claude/settings.local.json` for auto-accept permissions and session hooks.

**Reference guide:** `D:\temp\myprojects\spine\docs\claude-permission-guide-and-hooks.md`

This enables:
- Auto-accept for common file/bash operations
- MCP server tool permissions
- Session start hooks (context reload reminders)
- Post-compaction hooks (re-read CLAUDE.md, NEXT.md)

**Example for AI/ML Project with Memory:**
```json
{
  "permissions": {
    "allow": [
      "Read", "Write", "Edit", "Glob", "Grep", "WebSearch",
      "Bash(git:*)", "Bash(python:*)", "Bash(pip:*)", "Bash(pytest:*)",
      "Bash(ls:*)", "Bash(cat:*)", "Bash(mkdir:*)", "Bash(mv:*)", "Bash(cp:*)",
      "mcp__smart-inventory__*",
      "mcp__next-conductor__*",
      "mcp__paaf__*",
      "mcp__browser-mcp__*",
      "mcp__content-extractor-mcp__*",
      "mcp__evaluation-mcp__*",
      "mcp__minna-memory__*"
    ]
  },
  "enableAllProjectMcpServers": true,
  "hooks": {
    "SessionStart": [
      {
        "matcher": "",
        "hooks": [{
          "type": "command",
          "command": "echo '=== SESSION START ===' && echo 'Key files: CLAUDE.md, NEXT.md' && if [ -f ai-memory/handover/*.md ]; then echo '=== Latest Handover ===' && ls -t ai-memory/handover/*.md | head -1 | xargs head -50; fi"
        }]
      },
      {
        "matcher": "compact",
        "hooks": [{
          "type": "command",
          "command": "echo '=== CONTEXT COMPACTED ===' && echo 'Re-read: CLAUDE.md, NEXT.md' && if [ -f ai-memory/handover/*.md ]; then ls -t ai-memory/handover/*.md | head -1 | xargs head -50; fi"
        }]
      }
    ]
  }
}
```

Adjust permissions based on project technologies (add npm, node, docker, etc. as needed).
 
---

*Template version: 2.0.0*
*Last updated: 2026-01-18*
*Source: SPINE project - `_templates\project-initialization-prompt_full-example.md`*

---

## Appendix A: Adding Minna Memory to Existing SPINE Projects

If you have an existing SPINE-managed project that doesn't have Minna Memory configured, follow these steps:

**See:** `_templates/add-minna-to-existing-project.md` for detailed instructions.
```
