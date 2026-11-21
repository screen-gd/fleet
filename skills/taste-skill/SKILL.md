---
name: design-taste-frontend
description: "Art direction for websites and app screens. Use when a frontend looks generic or needs a visual direction."
disable-model-invocation: true
---

# Taste

Art direction for websites and app screens. Run when Screen explicitly names this skill.

Apply [Fleet's runtime rules](../../docs/agents/skill-runtime.md) and the current repository's instructions. Keep the existing brand, stack and local edits. Browser capture, headless Chrome and live testing require a browser request in the current task. This skill does not grant permission to publish, delegate, install services or discard files.

## Choose the surface

- **Website:** a landing page, company site, shop, portfolio or product marketing page. Read [references/website-workflow.md](references/website-workflow.md) for the updated Taste 2.5.1 starter, layouts, photographs, icons, copy and checks.
- **App screen:** a dashboard, settings, inbox, billing, editor or other working interface. Read [references/app-screens.md](references/app-screens.md) for Fleet's retained app workflow. Its `draw.mjs --app`, app library, CSS, charts and inspection helpers remain available. Website screen-height, hero and moment rules do not apply to app screens.
- **Both:** use each route for its own surface, sharing the product's palette and typeface.

## Local design and verification

Screen's brief wins over kit defaults. Keep near-black dark backgrounds with white primary text, skeletons for loading, and borderless controls without padded focus rings. Keep keyboard focus visible through an appropriate text, color or background change. Motion needs a purpose and reduced-motion support; a deal does not require ambient loops, scroll scenes or an entrance on every page. Keep verified production contact details; `.example` data is for demos.

Use the project's existing deployment mode. A Next.js request alone does not require static export. Record justified validator waivers when these preferences or the approved brief differ from a kit rule.

No Stop hook is installed. The new website dealer writes local gate state; run the gate manually only for authorized browser work. Without it, run available source and copy checks, report browser checks as unrequested and visuals as unverified, and complete the requested task.
