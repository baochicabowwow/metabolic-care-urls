---
# The Features page (www.krestrel.com/features/). Run `python3 tools/build.py` after editing.
# Each "## " heading is a chapter: {#id} is its link anchor, the line under it is its intro.
# Each "### " heading is a feature:
#   {#id}          link anchor, e.g. features/#protein (the homepage tabs and blog posts link to these)
#   nav="..."      the short name in the side menu
#   screen=...     the app screenshot: today, diet, feeds, labs, growth, emergency, circle, ai, aiaccess
#                  (leave it out and the feature becomes a compact text card)
#   color=...      the screenshot panel colour: apricot, coral, mint, lilac, slate
# Under a feature: one paragraph, then a bulleted list.
title: "Features: Protein, Formula, Labs & More | Krestrel"
description: "Every Krestrel feature: daily protein against your dietitian’s range, meal logging, metabolic formula, labs, growth, medicines, appointments, emergency plan, care circle and AI."
kicker: Features
hero_title: Everything in Krestrel, built around the ==metabolic diet.==
hero_intro: An iPhone and iPad app for every family, with extra depth for children on metabolic diets. Five parts, starting with the diet.
---
## Diet & protein {#ch-diet}
The heart of Krestrel: a running protein total you can trust, and meals logged by weight.

### Daily protein against your dietitian’s range {#protein nav="Diet & protein" screen=today color=apricot}
Krestrel tracks total protein for the day against a minimum, a maximum or both, set by your metabolic dietitian. A per-kilogram range is worked out against your child’s most recent weight, so the allowance moves as they grow.

- Meals and formula add up into one running total
- The range is shown as a simple band, with no red or green verdict
- Amino-acid estimates (for example lysine, phenylalanine or leucine) from the mg-per-gram factor your dietitian gives you, labelled as estimates
- Values are frozen when you log, so correcting a food never changes past days

### Meal logging and the food database {#diet nav="Meal logging" screen=diet color=coral}
Search one result per food, choose raw or cooked, and enter the weight from your kitchen scale. Krestrel scales the per-100 g values, and each meal counts toward the Today total as soon as you log it.

- Food-composition data from USDA FoodData Central, the Canadian Nutrient File, UK CoFID, German BLS and French Ciqual
- Custom foods and package-label entry (per serving or per 100 g)
- Saved meals for the plates you make every week
- Import your dietitian’s food list from CSV
- First-foods journal and a reaction log that feeds the allergy list

## Feeding & growth {#ch-feeding}
Formula and bottles counted automatically, and the weight that sets the range.

### Bottles, metabolic formula and nursing {#feeds nav="Formula & feeds" screen=feeds color=mint}
Log breast milk, formula or metabolic formula by volume. Protein comes from your child’s formula concentration, per 100 ml or per 100 g of powder, and a recipe change applies from the date you choose.

- Nursing, sleep, pumping and tummy-time timers shared across the care circle
- Yesterday’s feed at the same time suggested with one tap
- Spit-up, vomiting, refused and fussy outcomes
- A configurable day start so overnight feeds stay with the right day

### Growth on WHO percentile curves {#growth nav="Growth" screen=growth color=apricot}
Weight, length or height and head circumference, charted against WHO percentile curves from birth to five years. The newest weight drives a per-kilogram protein range.

- kg, lb or lb + oz; cm or ft + in
- Percentiles shown in reports and tables

## Labs & health records {#ch-records}
Everything the clinic asks about, kept in one place and easy to bring along.

### Lab results against your clinic’s target range {#labs nav="Labs" screen=labs color=slate}
Record blood levels against the target range your clinic set, and see each analyte’s trend with the target band shaded. Import a lab PDF and review every value before anything is saved.

- Phenylalanine, leucine, methionine, lysine, homocysteine, ammonia and any other analyte
- “Less than” values and one-sided ranges
- Text PDFs read on the server, scanned PDFs read on your device
- Duplicate results merged, original reports stored privately

### Medicines and doses {#meds nav="Medicines"}
Keep the medication list in one place and log each dose. A dose one caregiver logs shows on everyone’s phone, with the time since the last one on the Today screen and the home-screen widget.

- Active and discontinued medicines
- Recent doses and time since the last dose

### Appointments, providers and questions {#appointments nav="Appointments"}
One record per provider, grouped by specialty, with visits and notes. Questions you think of between visits are saved to the provider and carried forward until they’re answered.

- Visit notes you can find months later
- Archive providers you no longer see

### Health log {#health-log nav="Health log"}
Record seizures (with type), vomiting, hypoglycemia, lethargy, fever, allergic reactions and hospital stays, each with a severity, alongside the feeds and doses around them.

- Temperature with measurement site
- Milestones and diapers too

### Timeline, reports and export {#reports nav="Timeline & reports"}
See every entry on one day as a list or a calendar, look at trends over any range of days, and email yourself a CSV of your history, de-identified by default.

- Daily average, total and days logged
- Growth table with percentiles and lab charts

## Family & emergencies {#ch-family}
Everyone who helps on one record, and a plan ready for the hard days.

### Care circle and permissions {#circle nav="Care circle" screen=circle color=mint}
Invite co-parents, grandparents and sitters by email or link. Primary caregivers set what each person can do, in groups: logging, photos, reports, clinical changes, private areas and AI apps.

- Several primary caregivers allowed
- Permissions enforced by the database, not just hidden in the app
- Multiple children with a quick switcher

### Emergency and sick-day plan {#emergency nav="Emergency plan" screen=emergency color=coral}
Write down your team’s sick-day instructions and contacts once. Krestrel builds an emergency summary from your child’s profile, medicines, protein limits, allergies and that plan, and you can share it as text in a tap.

- Available offline
- Contacts with phone numbers

## AI & everyday {#ch-ai}
Log in plain words from the assistant you already use, plus the small things that help at 3am.

### Works with Claude and ChatGPT {#ai nav="Works with AI" screen=aiaccess color=lilac}
Connect Krestrel to Claude or ChatGPT and ask about, or add to, the care log in plain words. You choose each child and each area, and whether the assistant may read or also add.

- Log meals, feeds, doses and health events; add appointment questions
- Lab values an assistant reads from a report wait as drafts you confirm
- Every request listed under Recent AI activity; one switch turns it off for the family
- An assistant can’t edit your logs or change settings, and deletes only if you turn that on

### Widgets, offline use and comfort settings {#everyday nav="Everyday"}
Home-screen widgets show the time since the last bottle, meal, diaper and dose. Krestrel keeps working offline and sends new entries when you’re back online.

- Dark mode and adjustable text size
- Metric or US units
- Delete your account and all records from Settings
