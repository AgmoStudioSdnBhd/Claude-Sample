---
name: claude-api-demo
description: >
  Generate simple demo code and an interactive HTML visualization that explains
  a Claude API concept to non-technical users. Use this skill whenever the user
  wants to understand, demo, or visualize how Claude API features work — including
  "explain claude api", "demo claude concepts", "visualize tool use", "show how
  agents work", "explain streaming", "show MCP", "what are skills", "how does
  claude use tools", "explain multi-agent", or any request to make Claude API
  capabilities intuitive for someone who doesn't code. Also trigger if the user
  asks to create a visual guide, explainer page, or interactive demo of any
  Claude/Anthropic API feature.
---

# Claude API Demo — Visual Explorations for Non-Technical Users

Generate a simple code example that demonstrates a Claude API concept, explain it
in plain English, then create an interactive HTML visualization so a non-technical
person can explore and understand the concept without reading code.

## Process

### 1. Identify the concept

Read the user's request and determine which Claude API feature they want to understand:

| Concept | What it is |
|---------|-----------|
| Tool Use | Claude calling external tools (search, code exec, APIs) |
| Multi-Agent | Multiple Claude instances collaborating on a task |
| Skills | Reusable workflows that trigger on specific tasks |
| Streaming | Getting Claude's response token by token in real time |
| MCP (Model Context Protocol) | Connecting Claude to external data sources |
| Prompt Caching | Reusing context to speed up repeated requests |
| Tool Choice | Claude deciding which tool to use for a given task |

If the user doesn't specify a concept, pick the most relevant one based on their
question, or ask them to clarify.

### 2. Generate simple concept code

Using knowledge from the `claude-api` skill, write a minimal, well-commented code
example that demonstrates the concept. Keep it simple:

- Use Python (most accessible language for non-technical readers)
- Maximum 30-50 lines
- Comment every key step in plain English
- Use the `@anthropic-ai/sdk` or direct API calls — whichever is clearer
- Include a "what's happening" comment block that explains each step

Save this to a file so the user can reference it later if they want.

### 3. Explain in plain English

Write a short explanation (3-5 short paragraphs) that:

- Uses a real-world analogy (restaurant, postal service, team workflow, etc.)
- Maps each part of the analogy to the technical concept
- Avoids jargon — or defines it inline if unavoidable
- References the code example as optional "behind the scenes" detail

### 4. Create the HTML visualization

Invoke the `html-explainer` skill to create an interactive, single-file HTML page
that visualizes this concept. Pass it:

- The concept name (e.g., "Tool Use in Claude API")
- The generated code example
- The plain English explanation
- Any specific analogy you used

The html-explainer will produce an interactive page with scenes, animations, and
clickable demos. Let it follow its own structure — don't prescribe the HTML layout.

### 5. Present everything together

Deliver three things to the user:

1. **Plain English explanation** — The analogy-based description
2. **Simple code example** — The minimal Python demo (clearly marked as optional)
3. **Interactive HTML page** — The visualization file, with instructions to open it

The explanation comes first. The code is supplementary. The HTML is the main
deliverable for sharing with non-technical audiences.

## Quality Checklist

- [ ] The explanation works for someone with zero coding experience
- [ ] The analogy is something everyday (cooking, shopping, conversations — not gaming jargon)
- [ ] The code example is under 50 lines and every key step is commented
- [ ] The HTML file is self-contained (no external dependencies)
- [ ] All three deliverables are present: explanation, code, and HTML
