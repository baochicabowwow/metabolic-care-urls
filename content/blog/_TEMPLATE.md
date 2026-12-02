---
# HOW TO USE THIS TEMPLATE
# 1. Copy this file to content/blog/<your-slug>.md. The file name becomes the web address
#    (www.krestrel.com/blog/<your-slug>/): lowercase, hyphens, keywords first,
#    e.g. weighing-food-low-protein-diet.md. Files starting with _ (like this one) are skipped.
# 2. Fill in every setting below and replace the article text.
# 3. Run: python3 tools/build.py   (it lists every page it changed, or tells you what to fix)
# 4. Preview: python3 -m http.server 8000, open http://localhost:8000/blog/
# 5. Commit the .md file AND the pages the build changed, then push.
#
# Writing for Google and AI search:
# - Answer first. The takeaways and the first paragraph should answer the reader's question
#   on their own; AI search engines quote these.
# - Use question-shaped headings ("How do I…?", "What is…?") and make each section's first
#   sentence make sense by itself.
# - Link 2–3 related posts (the "related" list) and the matching feature on the Features page,
#   e.g. [meal logging](../../features/#diet). Anchors: #protein #diet #feeds #growth #labs
#   #meds #appointments #health-log #reports #circle #emergency #ai #everyday
# - Never recommend amounts, targets, formulas or doses: "your dietitian sets the range".
# Ideas and target searches for every feature: docs/FEATURES_FOR_BLOG.md

title: "[Post title: a question or promise, 50–65 characters]"
# seo_title: "[Optional: a different title for the browser tab and Google, ending | Krestrel]"
description: "[140–160 characters for Google and link previews: the main search phrase and the answer.]"
summary: "[One or two sentences shown on the blog cards.]"
category: "[A short topic, e.g. Diet & protein, Feeding & sleep, Appointments, AI & connectors]"
author: "[Your name]"
author_type: person          # person, or team for "the Krestrel team"
# author_role: Founder       # optional, shown after the name
published: 2026-12-02
# updated: 2026-12-02        # set this when you change a published post
reading_time: 5              # minutes
thumbnail: today             # screen on the card: today, diet, feeds, labs, growth, emergency, circle, ai, aiaccess
color: apricot               # card colour: apricot, coral, mint, lilac, slate
# mid_cta: "[Optional: text for a download box placed before the third section heading]"
# draft: true                # builds the page for previewing but keeps it off the blog index and sitemap
takeaways:
  - "[Takeaway 1: the direct answer]"
  - "[Takeaway 2]"
  - "[Takeaway 3]"
related:
  - ai-meal-logging
  - tracking-lysine
---
[Opening paragraph: the reader's problem in their words, then the answer in one or two sentences.]

## [Question-shaped heading?]

[Answer first, then detail. Short paragraphs. Real units: g, mg, ml, µmol/L. Use **bold** for
key phrases, *italic* sparingly, and [links](../../features/#protein).]

- A bulleted list
- Another point

## [How does Krestrel help with this?]

[Concrete steps in the app, with the real button names.]

> [!warning]
> **Krestrel is a record-keeping tool, not medical advice.** Confirm values and your child's plan
> with your metabolic dietitian and care team.

## Frequently asked questions

### [Question 1?]

[Answer 1. These questions are shown on the page and sent to Google as FAQ data.]

### [Question 2?]

[Answer 2.]
