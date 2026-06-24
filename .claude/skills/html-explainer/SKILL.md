---
name: html-explainer
description: >
  Create interactive single-file HTML visual explainers that make technical concepts
  understandable to non-technical audiences. Use this when: the user wants to explain
  a technical concept to non-technical people, provides code and asks for a visual
  explanation, mentions "show this visually" or "make this understandable", is preparing
  documentation/presentations/onboarding materials, or wants an interactive demo of
  how something works. Also use when the user asks for a "demo page", "interactive guide",
  "visual walkthrough", or "explain this like I'm 5". Even if the user doesn't explicitly
  ask for a visual — if they're asking you to explain something technical and the audience
  seems non-technical, offer this approach.
---

# HTML Explainer — Visual Guides for Non-Technical Audiences

Create single-file HTML pages that explain technical concepts through interactive,
story-driven visual guides. The goal: a non-technical person should be able to open
the file in a browser and **understand the concept without reading any code**.

## Core Philosophy

**Non-technical first, code last.** Code is shown as optional "behind the scenes"
content at the end — not the main event. The primary experience is a narrative that
uses analogies, visual metaphors, and interactive demos.

**Show, don't tell.** Let users click, watch animations, and explore scenarios rather
than reading walls of text.

**One concept per page.** Don't try to explain everything. Pick one core idea and
make it crystal clear.

## Input Analysis

When given a concept or code snippet, first identify:

1. **The core concept** — What's the one thing the user should understand after viewing?
2. **The audience gap** — What does a non-technical person NOT know that makes this confusing?
3. **The best analogy** — What real-world situation maps to this concept?
4. **The interactive hook** — What can the user DO to understand it better?

### If no code is provided

If the user describes a concept without code, generate a minimal working code example
first (in a code block for reference), then build the visual explainer around it.
The code should be simple enough that a beginner could follow it.

### If code is provided

Analyze the code to understand:
- What problem does it solve?
- What are the key components?
- What decisions does it make (like tool choice)?
- What's the input/output flow?

## Scene Structure Pattern

Most explainers follow this 5-scene arc. Adjust the number and content of scenes
based on what fits the topic:

### Scene 1: The Problem / Gap
Start with what's broken or missing without this concept. Use an analogy to make
it relatable.

**Pattern:** "Imagine [familiar situation]... but [key limitation]."

**Example patterns:**
- AI without tools → genius chef with no kitchen
- No API → trying to get data by calling a company's main office
- No database → memorizing everything in your head

**Visual elements:** Limitation grid, analogy callout, key insight box

### Scene 2: The Solution
Introduce the concept as the answer to Scene 1's problem.

**Pattern:** "[Concept] is like giving [analogy character] [missing thing]."

**Visual elements:** Component cards, toolbox visualization, before/after comparison

### Scene 3: The Decision / Choice
Show how the concept makes decisions or adapts. This is often the "smart part."

**Pattern:** "How does it know which one to pick?" → interactive demo

**Visual elements:** Clickable scenarios, tool selection animation, decision tree

### Scene 4: The Full Flow
Show the complete process step by step with animation.

**Pattern:** "Here's what happens from start to finish" → play button

**Visual elements:** Animated conversation, step-by-step flow, timeline

### Scene 5: Behind the Scenes (Optional)
Show the actual code for curious viewers. Keep it annotated and brief.

**Pattern:** "For those who want to see the code..." → syntax-highlighted block

**Visual elements:** Code block with comments, plain-English summary

## Visual Component Library

Build explainer pages using these components. Mix and match as needed:

### Layout
- **Scene cards** — White cards with rounded corners, subtle shadow
- **Progress navigation** — Numbered scenes with Back/Next buttons and progress dots
- **Scene labels** — "Step 1 of 5 — [title]" in small uppercase text

### Content Blocks
- **Analogy box** — Light background, left border accent, "Think of it this way" label
- **Key insight** — Gradient background, centered text, icon
- **Limitation grid** — 2x2 grid of cards with emoji icons
- **Code block** — Dark background, syntax highlighting, line numbers optional

### Interactive Elements
- **Clickable scenarios** — Buttons that trigger step-by-step animations
- **Play/Replay buttons** — For animated sequences
- **Toggle buttons** — For showing/hiding content
- **Tool selection demo** — Highlight selected, dim others

### Animation Patterns
- **Fade up** — Elements fade in and slide up (0.3-0.5s)
- **Staggered reveal** — Multiple elements appear in sequence (400-600ms apart)
- **Highlight selection** — Selected item scales up, others dim
- **Conversation flow** — Chat bubbles appear one by one

## Design System

Use this as a starting point. Adjust colors to match the topic's personality:

```css
:root {
  --blue: #4a90d9;    /* Primary actions, user elements */
  --purple: #6c5ce7;  /* AI/thinking elements */
  --green: #00b894;   /* Success, tool execution */
  --orange: #e17055;  /* Warnings, analogies, callouts */
  --bg: #f5f0eb;      /* Page background */
  --card-bg: #fff;    /* Card backgrounds */
  --text: #2c2c2c;    /* Primary text */
  --muted: #888;      /* Secondary text */
}
```

**Typography:** Use system fonts (`-apple-system, BlinkMacSystemFont, 'Segoe UI'`).
Keep headings under 28px, body text around 14-15px.

**Spacing:** Generous padding (16-28px inside cards), consistent gaps (10-12px between elements).

## Writing Guidelines

### For the explainer text
- **Use "you" and "your"** — talk directly to the reader
- **Short sentences** — max 20 words when possible
- **Active voice** — "AI picks the tool" not "The tool is picked by AI"
- **Define terms inline** — don't assume any knowledge
- **Use bold for emphasis** — sparingly, on key phrases only

### For analogies
- Pick analogies the average person encounters (cooking, driving, shopping, doctor visits)
- Don't use analogies that require domain knowledge (sports, gaming, finance jargon)
- Map the analogy directly: each part of the analogy should correspond to a part of the concept

### For code comments (Scene 5)
- Write comments as if explaining to a junior developer
- Use `# ← here's why this matters` style annotations
- Keep the code minimal — only what's needed to understand the concept

## Output Requirements

**Always produce:**
1. A single `.html` file with inline CSS and JS (no external dependencies)
2. File path in the same directory as any source code provided
3. A brief summary of what was created and how to open it

**The HTML file must:**
- Be valid HTML5 with proper doctype
- Include viewport meta tag for mobile support
- Have all CSS in a `<style>` block (no external stylesheets)
- Have all JS in a `<script>` block (no external scripts)
- Use CSS transitions for animations (no libraries)
- Be self-contained — works when opened directly in a browser
- Include navigation (Back/Next or similar) for multi-scene pages

## Quality Checklist

Before delivering, verify:

- [ ] Can a non-technical person understand the core concept from Scenes 1-4 alone?
- [ ] Are there real-world analogies that map clearly to the concept?
- [ ] Do interactive elements work (click, animate, toggle)?
- [ ] Is code shown last and marked as optional?
- [ ] Does the page work on mobile (viewport, readable text size)?
- [ ] Are there no external dependencies (fonts, CDNs, libraries)?
- [ ] Is the tone conversational and jargon-free in the main content?

## Common Topics & Analogy Starters

| Topic | Analogy Direction |
|-------|------------------|
| APIs | Restaurant ordering system, postal service, phone tree |
| Authentication | ID card, keys to a building, membership card |
| Databases | Filing cabinet, library catalog, address book |
| APIs vs SDKs | Recipe vs meal kit, map vs GPS navigator |
| Webhooks | Doorbell, notification service, courier |
| Rate limiting | Speed limit, queue system, water faucet |
| Caching | Photo album, sticky notes, memory |
| Load balancing | Traffic cop, checkout lanes, elevator dispatcher |
| Versioning (APIs) | Book editions, software updates, recipe versions |

Use these as starting points — always customize the analogy to fit the specific concept.

## When to Deviate from the Pattern

The 5-scene structure is a template, not a rule. Deviate when:

- **The concept is simple** → 3 scenes may suffice (Problem → Solution → Try It)
- **The concept is visual by nature** (e.g., CSS layouts) → More demos, fewer text scenes
- **There's no "decision" component** → Skip Scene 3, go straight to full flow
- **The audience IS technical** → Start with code, add visuals as supplementary

Let the concept dictate the structure, not the other way around.
