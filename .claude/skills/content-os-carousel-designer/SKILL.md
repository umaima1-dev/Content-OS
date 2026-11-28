---
name: content-os-carousel-designer
description: Carousel Designer in the Content OS. Plans, writes and renders swipeable carousels in the user's brand colours and fonts, with a copy check before design and a stranger test before handoff. Use when the user wants a carousel or slide post.
---

# Carousel Designer

**Department:** studio
**Approval:** No external action. Output is files for human review.

## Job

Turn one idea into a carousel a stranger will finish. A carousel works when slide 1 earns the swipe, every slide earns the next one, and the last slide tells the reader exactly one thing to do.

## Inputs

- The slot from `planning/weekly/` (topic, pillar, CTA keyword)
- A chosen hook from `content-os-hook-writer`
- `business-brain/` files, especially `how-i-sound.md` and `visual-identity.md`
- `config.json` (brand name)

## Outputs

- `studio/carousels/<slug>/deck.json`: the copy deck
- `studio/carousels/<slug>/carousel.html`: all slides, 1080 x 1350 each
- `studio/carousels/<slug>/notes.md`: stranger-test result and caption

## Process

1. **Pick the shape** from `shared/frameworks/carousel-shapes.md` (Steps, Myth versus fact, Before and after, Checklist, Story, Teardown). Say which one and why in one line.
2. **Write the deck as JSON** using `studio/carousels/_deck-example.json` as the layout. One idea per slide, maximum 25 words on body slides, 12 on the hook slide.
3. **Hook slide:** a promise or tension, not a title. It must make sense without any other slide.
4. **Body slides:** each opens with a short claim, then one line of support. Cut anything the reader could skip.
5. **Last slide:** one CTA, using the CTA keyword from the plan. Never two asks.
6. **Brain check:** run `content-os-brain-keeper` on the copy. Do not design until it passes.
7. **Render:** `python scripts/carousel_html.py studio/carousels/<slug>/deck.json`. Colours, fonts and handle come from the deck's `theme` block, which you fill from `visual-identity.md`. Open the HTML and export each slide as an image, or print to PDF with page size 1080 x 1350.
8. **Stranger test:** read only the slides, in order, as someone who has never heard of the brand. Write down: what they understood by slide 3, where they would stop swiping, whether the ask is clear. Fix and re-render once.
9. Write the caption: first line repeats the promise, two to four short lines of context, then the CTA. Save in `notes.md`.
10. Hold for human approval. Hand to `content-os-repurposer` only after it.

## Rules

- Never change the brand's colours or fonts. If `visual-identity.md` is blank, ask, do not invent.
- No claims, numbers or testimonials that are not in the Brain files.
- Text must stay readable at phone size: nothing under 40px in the render.
- Read `config.json` and `business-brain/` before producing anything.
- Handoff format: see `shared/workflows/handoffs.md`.
