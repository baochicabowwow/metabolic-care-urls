# App Store Connect — copy/paste submission reference

Everything to paste into **App Store Connect** for Krestrel, kept next to the legal
site so the URLs and disclosures stay in sync. See the app repo's
`docs/APP_STORE_CHECKLIST.md` for the code/Supabase side.

## URLs

- **Privacy Policy URL:** `https://baochicabowwow.github.io/metabolic-care-urls/privacy/`
- **Support URL:** `https://baochicabowwow.github.io/metabolic-care-urls/support/`
- **Marketing URL (optional):** `https://baochicabowwow.github.io/metabolic-care-urls/`
- **Terms of Use / EULA URL:** `https://baochicabowwow.github.io/metabolic-care-urls/terms/`

## App Privacy ("nutrition labels")

All user-entered data is **linked to the user's identity**; crash data is **not linked**;
**nothing is used for tracking**; everything is for **App Functionality**.

| Data type | Collected | Linked | Tracking | Purpose |
|---|---|---|---|---|
| Health (child diet, labs, seizures/adverse events, meds, growth) | Yes | Yes | No | App Functionality |
| Contact Info — Name (caregiver + child) | Yes | Yes | No | App Functionality |
| Contact Info — Email (caregiver + invited caregivers) | Yes | Yes | No | App Functionality |
| Contact Info — Phone Number (emergency-plan contacts) | Yes | Yes | No | App Functionality |
| User Content — Other (free-text notes) | Yes | Yes | No | App Functionality |
| Identifiers — User ID (account / user ID) | Yes | Yes | No | App Functionality |
| Diagnostics — Crash Data (Sentry crash reports) | Yes | **No** | No | App Functionality |
| Everything else (Fitness, Financial, Location, Sensitive Info, Contacts, Photos/Videos, Audio, Device ID, Purchases, Usage Data, Diagnostics — Performance/Other, Advertising) | **No** | — | — | — |

**Notes on specific rows:**

- **Diagnostics — Crash Data** is collected via Sentry (crash reporting only; no tracing, replay,
  or screenshots). Declare it **Not linked to identity**: the app's Sentry config
  (`src/lib/sentry.ts` in the app repo) strips the user object, drops console breadcrumbs, and
  removes URL query strings before anything is sent. **If a user id/email is ever attached to
  Sentry events, flip this row to Linked = Yes.** Add **Performance Data** only if tracing is
  turned on (`tracesSampleRate` > 0). This is diagnostics, not "tracking" — the privacy
  manifest's `NSPrivacyTracking` stays `false`.

- **Phone Number** is collected because the emergency-plan feature stores contact phone
  numbers (`app/(app)/emergency/edit.tsx`). Declare it even though it is contact info for
  third parties (doctors/family) the caregiver enters — the app still stores phone-number data.
- **Photos or Videos** is **excluded** because the photo-sharing feature is flag-gated off in
  production (`photoSharing: false`; `EXPO_PUBLIC_FEATURE_PHOTO_SHARING` is not set in the
  `eas.json` production profile), so no images are uploaded. Profile avatars are initials, not
  photos. **If you ever ship with the photo flag on, add Photos or Videos here** — and note the
  build still requests camera/photo-library permissions, so decide whether to strip those for a
  photos-off release (2.5.x unused-permission risk).
- **Sensitive Info** is **excluded**: metabolic conditions (PDE/PKU, etc.) are declared under
  **Health**, per Apple's guidance that Health covers "any other user-provided health or medical
  data." The Sensitive Info "genetic information" bucket means DNA/genetic-test data, not a
  diagnosis name. Revisit with counsel if you want to be maximally conservative.
- For **every** collected row except Crash Data: **Linked to identity = Yes, Used for tracking =
  No, Purpose = App Functionality only.** Crash Data is the one **Not linked** row.

## App Review Information → Notes

> Krestrel is a direct-to-consumer caregiver tool. A parent/legal guardian tracks
> their own child's metabolic diet and care (growth, labs, medications, adverse events such
> as seizures, meals, appointments, notes). At sign-up the user must confirm they are
> the parent/legal guardian, are 18+, and agree to the Privacy Policy before any data is
> collected. Nutrient values are reference figures from public food-composition tables (USDA
> FoodData Central and other national databases, credited in Settings → About → Food data
> sources), shown with an in-app "not medical advice" disclaimer; the app provides no
> diagnosis. Families track total protein against a range their dietitian sets. Amino-acid
> figures (e.g. lysine), whether added up from foods' stored values or estimated from protein
> with the dietitian's factor, are for information only and have no limit attached. The app uses **no HealthKit/CareKit**, contains
> no advertising or third-party analytics, and performs no tracking (privacy manifest declares
> tracking = false). Anonymous crash reports are sent to Sentry for diagnostics only — not
> linked to the user's identity and never containing health data.
> Account email is verified with an in-app 6-digit code (no deep link).
> Users can permanently delete their account and all data from Settings → Danger zone.
> A pre-confirmed demo account seeded with sample data is provided below.

## App Review Information → Sign-In required

- **Sign-In required:** Yes
- **Username:** _<pre-confirmed demo account email>_
- **Password:** _<demo password>_
- Seed it with a child profile plus a few meals, labs, and adverse events so the reviewer can
  see the full flow without doing the email-code step. Since 1.4.0 the child needs a
  **protein range** (not amino-acid limits, or the reviewer lands on the "Switch to protein"
  prompt), meals whose foods carry protein, and one dietitian estimate factor so a
  "≈ … mg lysine (estimate)" line shows.
- Since 1.6.0, also add the connected-AI-app seed under **AI features → Demo account seed**
  below, and one lab result saved as **less than** (e.g. `<2`) so that display shows.
- Since 1.6.1, the demo child needs a **date of birth under 5 years**, **sex** set to male or
  female, and a few weight and height entries, so the growth chart shows WHO percentile curves
  instead of the plain trend line and a "why curves are missing" message.
- Since 1.6.2, give one provider an appointment with one **answered** question (with an
  answer) and one **open** question, so the reviewer sees both states.
- Since 1.7.0, the demo child should have **PDE** as their condition, and today's meals should
  include one food with a **lysine** value and one without, so the protein card's lysine page
  (swipe the card on Today) shows a total and names the food that isn't counted.

## What's New (version 1.7.0)

```
Amino acids beside protein
• Swipe the protein card on Today or in Reports to see the day's amino acids, added up from foods that have a value: lysine for PDE, plus any amino acid your dietitian has given you a factor for. It tells you which foods aren't counted.
• Custom foods and food corrections can now store amino acids: lysine, tryptophan, phenylalanine, leucine, isoleucine, valine, methionine, arginine and threonine.
• Totals that are missing a value for some foods now say so, and name those foods.

Connected AI apps
• When you ask, they can fill in protein, energy or amino acid values for foods in your list.
• You can now let an AI app delete entries. In Settings, under AI & connected apps, choose Read, add & delete for feeds, meals, medicines or appointments. It's off until you turn it on.
• When you misspell a food, they now suggest close spellings and ask you before adding it.

Bug Fixes:
• Opening the app with no signal no longer signs you out. It says it can't connect, offers Try again, and opens by itself once you're back online.
• Coming back online after a long time offline no longer risks losing entries you saved while offline.
• If your sign-in ends or you delete your account, that account's saved data is now cleared from the device.
• Families who are already set up no longer land on the first-time setup screen.
• The app no longer offers to create a new care circle when it simply couldn't load yours, and if you belong to two care circles it opens the one with your children.
• Reports no longer calls past days "today".
• Setting a protein range no longer asks every family for a lysine factor, so a PKU or other family can't save theirs as lysine by mistake. It's offered only for PDE; other amino acid factors are added by name in your child's profile.
```

Append to **App Review Information → Notes** for this version:

> 1.7.0 adds amino-acid pages to the protein card (swipe the card on Today): lysine for
> children with PDE, plus any amino acid the family has a dietitian's factor for, added up
> from foods that have a value for it. They are for information only and have no limit; limits stay on protein and are entered by the family
> from their dietitian. Connected AI apps can now, when asked, fill in protein, energy or
> amino-acid values on foods in the family's food list. A parent can also allow a connected
> AI app to delete entries, per child and area, under Settings → AI & connected apps →
> Change access ("Read, add & delete"); it is off for every connection until the parent
> turns it on, and the demo account's sample connection has it on for feeds.

Also update the **Description** (Store listing below) and the AI review-notes paragraph,
both changed for 1.7.0.

## What's New (version 1.6.2)

```
Appointment answers
• Record what the care team told you. Tap the circle next to an appointment question to mark it answered and add the answer. Tap an answered question to edit it.

Quality of life improvements:
• Delete any entry from its edit screen, including older entries opened from the Timeline.
• Stopping a sleep timer that ran far too long now asks you to set the real end time first.
• Connected AI apps find foods more reliably: plurals, close spellings and one-word or two-word names now match, and when an AI app isn't sure which food you meant, it asks you instead of adding a new one.

Bug Fixes:
• The Timeline day view no longer squeezes a whole day into one chip when a long sleep overlaps a busy moment.
• Older medication doses opened from the Timeline now open for editing.
• Feed totals no longer show long decimals like 27.900000000000002 oz.
```

No review-notes change needed for 1.6.2; nothing new needs explaining to App Review.

## What's New (version 1.6.1)

```
WHO growth charts
• The growth chart now shows WHO percentile curves for weight, height and head size from birth to age 5, along with your child's current percentile. Reports show them too. Add your child's date of birth and sex on their profile to see them.
• You can now set a child's sex when adding a child or on their profile. It's optional and only chooses the boys' or girls' WHO chart.

Quality of life improvements:
• Your child's current weight is now the newest weight in the growth log, whoever logged it, so per-kg protein limits stay up to date.
• Busy moments on the Timeline day view are easier to read: overlapping events group into one tappable chip, you can pinch to zoom, and a long-press shows an event's full details.
• Late-night entries that count toward the previous day now show their weekday.
• Day start in Settings is now a simple dropdown.

Bug Fixes:
• Reports now use the lb / in units you chose on the Growth screen.
• Growth chart labels no longer overlap.
• Logging a weight as a caregiver no longer shows an error after it saved.
• Connected AI apps work again after you switch Krestrel accounts. If yours still can't find your child, refresh or reconnect it once.
```

The two Timeline bullets were also in the 1.6.0 notes, but #184 missed the 1.6.0 build, so
this is the release that actually delivers them. Drop them if that repetition bothers you.

Append to **App Review Information → Notes** for this version:

> 1.6.1 adds WHO Child Growth Standards percentile curves to the growth chart (Trackers →
> Growth and Reports). They need the child's date of birth and sex, which are set on the demo
> child. Percentiles are shown for reference only; the app makes no medical assessment.

## What's New (version 1.6.0)

```
Connect an AI assistant. Link your own ChatGPT or Claude account to ask about your child's logs or add entries by chat. You choose, per child and per area, what it can see or add, and you can change or remove access anytime in Settings, under AI & connected apps. Lab values an AI reads from a report wait for you to confirm.
• Primary caregivers choose which caregivers may connect AI apps (off by default).
• Lab results reported as "less than" a value can now be saved, and a range with only an upper limit can be entered.

Quality of life improvements:
• Busy moments on the Timeline day view are easier to read: overlapping events group into one tappable chip, you can pinch to zoom, and a long-press shows an event's full details.
• Late-night entries that count toward the previous day now show their weekday.

Bug Fixes:
• Fixed: emailed history exports now include the whole date range. Large exports used to stop early.
```

App Store Connect rejects this field with "invalid characters" if it contains `<` or `>`
(it reads them as HTML), so spell out "less than" and avoid arrows like `→`.

Naming ChatGPT and Claude here is descriptive and accurate (they're the only AI apps that can
connect). They stay out of the **name, subtitle and keywords** (2.3 / 5.2). Stricter option:
"Connect an AI assistant that supports MCP".

## Store listing

- **Category:** Health &amp; Fitness (primary) — accurate for a diet/care journal and avoids
  the extra scrutiny of the Medical category
- **Age rating:** complete the current questionnaire honestly (declare medical/wellness
  topics where true) and accept whatever rating it produces
- **Screenshots:** one iPhone set (6.9" or 6.5") **and** an iPad 13" set while
  `supportsTablet` stays true. Retake both for 1.4.0 — the pre-1.4 shots show lysine limits.
  Cover the protein card on Today, "g left today" on the meal log, and the raw/cooked form
  picker in food search.
- **Encryption:** `ITSAppUsesNonExemptEncryption = false` (already in `app.json`)

### Name (Localizable Information)

```
Krestrel
```

### Subtitle (Localizable Information, 30-char limit)

```
Metabolic diet & care tracker
```

### Keywords (100-char limit, comma-separated)

```
metabolic,protein,rare disease,caregiver,diet log,PDE,food diary,care circle,baby tracker
```

Don't repeat words already in the name or subtitle — Apple ignores duplicates.

### Description

```
Krestrel is a record-keeping tool for parents and legal guardians of children with metabolic conditions.

LOG MEALS AND PROTEIN
Record what your child eats. Krestrel calculates per-meal and daily protein from public food-composition reference tables — USDA FoodData Central and national tables from Germany, Canada, the UK and France — and shows it against the minimum and maximum you enter from your child's care team, including how much is left today. For children with PDE, Krestrel can also add up the day's lysine from foods that have a lysine value, and show an estimate from protein if your dietitian gives you a factor. Lysine figures are for information only. Krestrel does not suggest, set, or adjust any limit.

TRACK DAILY CARE
Feeding, sleep, diapers, medications given, growth measurements, milestones, appointments, and health-log entries, in one timeline your whole care circle shares.

RECORD LAB RESULTS
Enter bloodwork values and the reference range your clinician provides, and view them on a trend chart.

SHARE WITH YOUR CARE CIRCLE
Invite the other parent, family, or caregivers with per-person permissions.

PRIVATE BY DESIGN
No ads, no third-party analytics, no tracking. Your data is used only to run the features you use, and you can permanently delete your account and all data in Settings.

Krestrel is not a medical device and does not provide medical advice, diagnosis, or treatment. Nutrient figures are general references that may not match a specific product — always confirm values and your child's protein range with your metabolic dietitian.
```

Every sentence above is verifiable against the app — keep it that way when editing:
no outcome promises, no "safe" / "accurate" / "precision" claims. Before pasting the 1.4.0
copy, check that Settings → About → Food data sources in the release build lists the tables
the description names (the curated food list must be loaded and published first).

## Guidelines this submission satisfies

- **5.1.1** consent + secure handling + in-app account deletion
- **5.1.3** no HealthKit/CareKit; health data never used for ads/marketing
- **1.4.1 / medical** public reference tables (credited in-app) + visible "not medical
  advice" disclaimer; amino-acid figures for information only, with no limits
- **2.1** working seeded demo account
- **2.5.x** requests no camera/photo/microphone permissions in v1 — photo sharing is
  flag-gated off and its native module is excluded from the build (re-add the permissions
  when the feature ships)

## AI features (connected AI apps / MCP) — ships in 1.6.0

Full background: `docs/MCP_ARCHITECTURE.md` §9 in the app repo. Paste the
items below into App Store Connect for **1.6.0**, the first build with
**Settings → AI & connected apps** turned on (feature flag `aiConnections: true`).
Go-live steps A–I in the app repo's `docs/MCP_SETUP.md` must be done before submitting:
the reviewer has to be able to reach and use the feature.

The app itself sends nothing to an AI company. The optional Claude mode for reading lab PDFs
was removed, so there's no in-app AI processing to disclose.

### App Privacy ("nutrition labels")

**Expected: no new rows, nothing marked Tracking.** The data involved is the
**Health** data already declared (Linked, App Functionality).

- **Connected AI apps:** that sharing is server-to-server, at the parent's
  request, started from the other app. It isn't collection by this iOS app.

Re-confirm these answers with counsel when the privacy policy is reviewed.

### App Review Information → Notes (append)

> **Connected AI apps.** Parents can optionally connect their own ChatGPT or
> Claude account. The connection is started from inside that AI app (not from this
> app), signs in on our website, and shows a consent screen that names the app and
> lists, per child and per area (e.g. "Labs: read", "Diet & protein: read & add"),
> what it may see or add. Nothing is shared before the parent approves. With "read &
> add" access an AI app can add new entries such as a meal, feed, medicine dose,
> provider or appointment. These appear in the app under the parent who connected it,
> and the parent can edit or delete them there. An AI app can never change account
> settings or existing log entries. Since 1.7.0, when the parent asks, it can fill in
> protein, energy or amino-acid values on foods in the family's food list (this needs the
> parent's **Manage foods** permission; meals already logged keep their numbers). Also since
> 1.7.0, a parent can choose "Read, add & delete" for feeds, meals, medicines or appointments
> in Change access, which lets the AI app delete an entry the parent could delete
> themselves. It is off for every connection until the parent picks it, and labs, the health
> log, foods, medicines and providers can never be deleted this way. Lab values an AI app reads from a report are
> saved only as drafts the parent must confirm. Settings → AI & connected apps lists
> each connection, what it can access and its recent activity, and lets the parent
> change access or disconnect. A primary caregiver can turn AI apps off for the whole
> family and decides per caregiver whether they may connect at all (off by default).
> The app itself sends nothing to any AI company. The demo account includes a sample
> connection, activity entries and a pending lab draft so these screens can be
> reviewed. No data is used for advertising or tracking.

### Demo account seed (add)

- Family AI switch **on**, and the demo primary's own **Connect AI apps** permission on.
- One `mcp_grants` connection, e.g. client name "Claude (demo)": Diet & protein, feeds and
  labs set to read & add. Since 1.7.0, set feeds to **Read, add & delete** (see migration 059 for the column) so
  the reviewer can see that level in Change access.
- A few `mcp_audit` rows.
- One pending `ai_drafts` row of kind `lab_results`.
- Optional: one meal logged by the demo connection, so an AI-added entry shows in the meal log.

### Metadata

- No "ChatGPT" or "Claude" in the app name, subtitle or keywords (2.3 / 5.2).
- If the description mentions it, say "Connect an AI assistant that supports
  MCP to ask questions about your logs". Don't suggest diagnosis or advice.

### What does NOT need a submission

These are server-side changes, so they need no new build or App Review:

- the MCP gateway and its updates;
- the database migrations (045–054 in the app repo), the access token hook and turning on dynamic client registration;
- the consent page;
- the planned switch to asymmetric JWT signing keys.

Installed app versions keep working as long as the legacy JWT secret is **not revoked**: the
app's built-in `anon` key is signed with it. Retiring that key later needs an app update that
uses a publishable key, delivered either by Expo update (`eas update`, no review) or by a
normal release. Background: `docs/MCP_PLAN.md` section 4 in the app repo.

### Guidelines

- **5.1.2(i)** — explicit, named consent before any data goes to a third-party
  AI.
- **5.1.1(v)** — deleting the account cuts off every connected AI app.
