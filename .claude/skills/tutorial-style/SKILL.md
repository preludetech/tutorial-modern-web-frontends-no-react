---
name: tutorial-style
description: Style guide for tutorial pages (page structure, voice, code blocks, callouts). Use before writing or editing any goal page, concept page or other tutorial prose.
---

# Tutorial style guide

The reader is a **beginner** following along at their keyboard. Every page should feel small, friendly and impossible to get lost in. Before writing a new page, read the finished pages of the same kind in this tutorial and match them.

## Each goal has three kinds of page

A tutorial is a series of goals. Each goal adds one small feature to a working app, and gets its own folder.

### The goal page (the folder's `index`)

Three short sections, a sentence or two each:

- `## Where we are now`: what the app does right now, and what's missing.
- `## User story`: "As a user, when I ..., ...".
- `## Technically speaking`: what has to change under the hood to make the story true.

### Concept page (e.g. "Introduction to X", "How X works")

Teaches the idea before the reader touches the code.

- Open with one sentence on what the tool or idea is, then the big idea as a short numbered list.
- Use tiny, generic examples, not the project's real files.
- Build on the previous goal: "In goal 1, ... This time, ...".
- Link each attribute, function or API to its official docs on first mention.
- End with `## Learn more`: a short bullet list of official links.

### Writing the code: the walkthrough

In this order:

1. A one-line opener that starts "Right now, ...".
2. `## Goal`: bullets of what this page achieves.
3. A `callout-tip` naming the branch with the finished code.
4. Numbered steps: `## 1. Add a URL`, `## 2. Add a view`, ... Each heading is a short imperative.
5. `## N. Try it out`: say how to run the app, and exactly what the reader should see. Celebrate the win with 🎉.
6. Optionally `## What we just did`: a diagram plus a numbered walk through the whole journey, naming the file or line responsible at each hop.
7. `## Recap`: one bullet per thing learned, starting "We ...".

## Steps

- **Order steps so nothing is used before it exists.** Imports come before the code that needs them. If a step leaves the app briefly broken (it points at something not written yet), say so: "That's expected. We'll write it next."
- Start each step by naming the file to open: "Open `app/views.py`."
- Say *why* before *what*, in one sentence: "We need a way to point at a specific item, so add an `id` ...".
- After code, explain it with a bullet per piece: `` `thing` `` then what it does.
- When one line carries the new idea, pull it out on its own and explain each part.
- After several edits to one file, show the whole file: "Here's the whole file now:".
- Let a realistic failure happen when it teaches something: "It doesn't work!", show how to spot it, explain, fix, then "Try it again".
- **Show what really happens.** Send the reader to the tool that reveals it (browser dev tools, terminal output, a log) so they see the result, not just the code that produced it.
- When we take a shortcut, say it's fine for our purposes, what a serious project would do, and link the docs. One or two sentences, no more.

## Code blocks

- Give every project file a filename: ```` ```{.python filename="app/views.py"} ````.
- Split long lines or tags one argument or attribute per line, aligned under the first.
- Show only the part of the file that changes, with enough around it to find the spot.
- Use the same names as the finished code on the branches.

## Callouts

- `callout-tip`: the "if you get stuck" branch pointer.
- `callout-note collapse="true"`: background a beginner might lack. Title it as the question the reader would ask ("What's an `id` in HTML?"). Keeps the main path short for those who already know.
- `callout-warning`: a mistake beginners actually make. Give it a title, show ✅ right and ❌ wrong, then what happens if you get it wrong.

## Voice

- Plain words, short sentences, one idea per sentence. Second person for the reader ("you"), "we" for what we build together.
- **Define a term in bold the first time**, then use it the same way everywhere.
- Explain jargon in passing: "a CDN (Content Delivery Network)".
- **Never imply something should be simple, easy, obvious, quick or straightforward for the reader.** That includes "just" in the sense of "only" ("just add a line"). If the reader is confused, they'll feel stupid. Describe what the thing does instead: "Here's how it works:", not "The idea is simple:".
  - This is about the reader's experience. Arguing for simplicity is fine: "simple architecture means simple context", "start small".
  - It applies to our own prose only. Quotes from elsewhere (such as the Zen of Python) stay word for word. Never reword a quote to follow this guide.
- **No slop.** Don't end a section with a punchline that restates what was just said ("That's the big idea: ...", "And that's the magic!"). Don't hype ("powerful", "perfect", "seamless"). If a sentence adds nothing new, cut it.
- British spelling (labelled, colour).
- Scope stays tiny. Name what we skip rather than half-teaching it.

## Diagrams

Use one when a flow crosses a boundary (browser and server, process and database). Every figure has a caption that states the takeaway and full alt text describing each box and arrow.
