# Feature Backlog - 8me

## Priority 0 - MVP Starter ("Bare Bones")

- [ ] **Minimal self-explanatory script** - The absolute bare minimum working example
  - Ultra-clear, heavily commented code
  - No dependencies beyond `anthropic` SDK
  - Single file, < 100 lines
  - "Hello World" of autonomous loops
  - Perfect for newcomers to understand the core concept

## Priority 1 - MVP

- [ ] Simple Python script implementing basic Ralph loop
- [ ] Task file management (tasks.json)
- [ ] Claude API integration
- [ ] Basic verification mechanism

## Priority 2 - MCP Server

- [ ] FastMCP server implementation
- [ ] task://queue resource
- [ ] task://current resource
- [ ] add_task() tool
- [ ] complete_task() tool
- [ ] fail_task() tool

## Priority 3 - Orchestrator Client

- [ ] Async Python orchestrator
- [ ] MCP client connection
- [ ] Loop implementation
- [ ] Circuit breaker logic

## Priority 4 - Anthropic Skill

- [ ] Skill packaging
- [ ] Claude Code integration
- [ ] Testing in real environment

## Priority 5 - Documentation & Showcase

- [ ] GitHub Pages setup (8me-showcase)
- [ ] Beginner tutorials
- [ ] Architecture diagrams
- [ ] Video walkthroughs (future)

### Per-MVP Standalone Packaging
- [ ] **Tier 0**: Package `ralph-hello-world` as standalone product
- [ ] **Tier 1**: Package `ralph-loop-script` as pip-installable
- [ ] **Tier 2**: Package `ralph-skill` for Claude Code
- [ ] **Tier 3**: Package `ralph-mcp-server` as MCP server

### Showcase Repository (8me-mcp-showcase)
- [ ] Initialize showcase repo structure
- [ ] Create landing page for GitHub Pages
- [ ] Add demo/lab sections
- [ ] Link to downloadable MVP products
- [ ] Reference showcase procedures from:
  - `D:\temp\myprojects\showcasing-projects`
  - `D:\temp\myprojects\pipeline-build-for-publishing`

## Future Ideas

- [ ] Web UI for task monitoring
- [ ] Integration with other MCP servers
- [ ] Performance metrics dashboard
- [ ] Multi-agent orchestration
