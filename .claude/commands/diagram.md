---
description: Draw an on-brand draw.io diagram for the tutorial docs as a .drawio.svg file, and include it in a page with a caption and alt text
argument-hint: "[what the diagram should show, and which page it belongs on]"
---

Make one diagram for the tutorial docs. Write the file by hand: no draw.io install, no export step.

What the user wants (may name the page too): $ARGUMENTS

If it's unclear what the diagram should show or which page it goes on, read the likely pages in `docs/` and decide. Ask only if two pages fit equally well. Use the `project-norms` skill before touching the docs.

## Steps

1. **Plan the picture.** Read the page it belongs on, so the diagram uses the same names and terms as the text (e.g. the same view names, the same HTMX attributes). Keep it small: the fewest boxes and arrows that show the idea. This is a SUPER SIMPLE tutorial, so one idea per diagram. Done when you can list every box, arrow and label.

2. **Name and place the file.** See [Files](#files). Done when you have a path like `docs/goal-2/diagrams/htmx-swap-flow.drawio.svg`.

3. **Write the `.drawio.svg`.** See [File format](#file-format) and [Brand](#brand). Done when the file holds both the visible SVG and the matching draw.io model, with every box and arrow at the same coordinates in each.

4. **Look at it.** Screenshot it in Chromium with the project's Playwright (the same engine readers see it in), to a PNG outside the repo, and read the image:

   ```
   uv run playwright screenshot --viewport-size=<svg width>,<svg height> "file://$PWD/docs/.../name.drawio.svg" <scratch dir>/name.png
   ```

   Use this rather than ImageMagick, which drops arrowheads and picks the wrong font.

   Fix anything that looks off and render again. Done when no text overflows its box, nothing overlaps, arrows start and end on box edges, and the margins are even.

5. **Include it in the page.** See [Including it in the docs](#including-it-in-the-docs). Done when the page has the image with a caption and alt text, and `quarto render docs/<page>.qmd` builds without errors.

6. Tell the user the file path and the page it went into.

## Files

- Put each diagram in a `diagrams/` folder beside the page that uses it:
  - `docs/diagrams/` for top-level pages (`docs/03-why-this-matters.qmd`, ...).
  - `docs/goal-N/diagrams/` for pages in a goal section.
- Name it after what it shows, in kebab-case, ending `.drawio.svg`: `htmx-request-cycle.drawio.svg`, `alpine-toggle-state.drawio.svg`. Not after the page or a number.
- If a diagram with that meaning already exists, update it rather than making a second one.

## File format

A `.drawio.svg` is a normal SVG that also carries its draw.io source in a `content` attribute, so it shows in the browser and opens for editing in draw.io (desktop, web, or the VS Code extension).

```xml
<svg xmlns="http://www.w3.org/2000/svg" version="1.1" width="640" height="200" viewBox="0 0 640 200" content="&lt;mxfile&gt;&lt;diagram id=&quot;htmx-request-cycle&quot; name=&quot;Page-1&quot;&gt;&lt;mxGraphModel&gt;&lt;root&gt;&lt;mxCell id=&quot;0&quot;/&gt;&lt;mxCell id=&quot;1&quot; parent=&quot;0&quot;/&gt;
  ... one mxCell per box / arrow ...
&lt;/root&gt;&lt;/mxGraphModel&gt;&lt;/diagram&gt;&lt;/mxfile&gt;">
  <!-- visible SVG: one <rect>+<text> per box, one <path>/<line> per arrow -->
</svg>
```

- The `content` value is the `<mxfile>` XML, uncompressed, XML-escaped (`<` → `&lt;`, `>` → `&gt;`, `"` → `&quot;`, `&` → `&amp;`).
- Boxes are vertex cells: `<mxCell id="browser" value="Browser" style="..." vertex="1" parent="1"><mxGeometry x="20" y="60" width="140" height="60" as="geometry"/></mxCell>`.
- Arrows are edge cells with `source` and `target` set to box ids, so they stay attached when someone moves a box in draw.io: `<mxCell id="e1" value="GET /todos" style="..." edge="1" parent="1" source="browser" target="server"><mxGeometry relative="1" as="geometry"/></mxCell>`.
- Give cells readable ids (`browser`, `server`, `e-request`).
- The visible SVG must match the model: same positions, sizes, labels and colours. Put the arrowhead in a `<defs><marker>` and use it on each arrow.
- Size the SVG to the content plus a 20px margin. Keep it at most ~760px wide so it fits the page column.

## Brand

Match `docs/prelude.scss`.

### Colour says what a thing is

Readers learn the colours from one diagram and carry them to the next, so a colour always means the same kind of thing, on every page. Pick a box's style from what the thing *is*, never from what this diagram is about. There is no "highlight" colour: if one box matters most, say so in the caption.

| What the thing is | Style | Examples |
|---|---|---|
| Where code runs: the browser and the server | Midnight `#06213b`. As a single box: fill `#06213b`, text `#FFFFFF`. When the diagram shows what runs inside it: an outlined container, no fill, stroke `#06213b`, bold `#06213b` label at the top (draw.io `fillColor=none;fontStyle=1;verticalAlign=top;arcSize=6`) | Browser, Server, Django server |
| Frontend code: JavaScript that runs in the browser | Fill `#7BBF68` (soft green), no visible stroke, text `#06213b` | HTMX, Alpine, jQuery code, Angular app, Frontend code |
| Everything else | Fill `#FFFFFF`, stroke `#5e8d83` (muted teal), text `#06213b` | Page / DOM, templates, partials, URL configs, views, models, backend code, build steps, tests, data |
| Arrows and arrow labels | `#2F4F4F` (slate gray) | All connections |
| Code text | `#B87333` (copper bronze), monospace | Attributes, URLs, file and function names (`hx-get`, `/todos/`, `views.home`). Only on white boxes or arrow labels; on a green or midnight box, use that box's text colour |

- Use the same label for the same thing across diagrams: "Browser", "Page", "Server" (or "Django server" once the page is about our Django app). Before drawing, look at the existing diagrams in `docs/**/diagrams/` and reuse their labels and styles.
- Something that doesn't fit a row above goes in "Everything else". Don't invent a new colour.

### Everything else

- Background: transparent (the page behind is `#FEFFFA`).
- Text: `font-family="Lato, sans-serif"` (draw.io style `fontFamily=Lato`), 14px for box labels, 12px for arrow labels. Use `"Exo 2", sans-serif` bold only for an optional diagram title, and usually leave the title to the caption.
- Boxes: rounded corners (`rx="8"`, draw.io `rounded=1;arcSize=12`), 1.5px stroke, generous padding around text.
- Flat style: no shadows, gradients or icons.
- Lay out left-to-right for a request/response flow, top-to-bottom for a sequence of steps. Line things up on a grid (multiples of 10).

## Including it in the docs

Use a Quarto figure, with the path relative to the page:

```markdown
![When you click the button, HTMX asks Django for a fragment of HTML and swaps it into the page.](diagrams/htmx-request-cycle.drawio.svg){#fig-htmx-request-cycle fig-alt="Three boxes left to right: Browser, Django server, and the todo list partial. An arrow labelled hx-get /todos/ goes from Browser to Django. An arrow labelled HTML fragment comes back, and an HTMX box shows it swapping it into the list."}
```

- **Caption**: one sentence saying what the reader should take away, in the page's voice. Not "Diagram of X".
- **Alt text** (`fig-alt`): describes what is drawn for someone who can't see it: the boxes, the arrows, their labels and the order things happen. Don't mention colours, and don't repeat the caption.
- **Id**: `#fig-` plus the file name without `.drawio.svg`, so the text can refer to it with `@fig-htmx-request-cycle`.
- Place it right after the paragraph that introduces the idea.
