# Editing the website's words

All the text for the homepage, the Features page, the Works with AI page and the blog lives in
the plain text files in this folder. You edit a file, run one command, and every page that uses
that text is rebuilt.

```
content/
  pages/home.md        homepage: headline, tabs, FAQ, app details for search engines
  pages/features.md    Features page: chapters and features
  pages/ai.md          Works with AI page
  pages/blog.md        blog index page: heading and intro
  blog/<slug>.md       one file per blog post (the file name is the web address)
  blog/_TEMPLATE.md    copy this to start a new post
```

## The routine

1. Edit a file in `content/` (any text editor works, including the one on github.com).
2. In Terminal, in the website folder: `python3 tools/build.py`
   It lists every page it changed. If something is wrong in a file it stops and tells you the
   file, often the line, and what to fix.
3. Preview: `python3 -m http.server 8000` and open http://localhost:8000 (Ctrl+C to stop).
4. Commit the `.md` file **and** the pages the build changed, then push.

Nothing to install: it uses the Python that comes with macOS (3.9 or newer).

## A file has two parts

**Settings** between the two `---` lines at the top: `name: value` lines, and lists:

```
title: Counting Protein (and Lysine) Without Losing the Plot
takeaways:
  - First point
  - Second point
```

- Lines starting with `#` are notes to yourself and are ignored.
- Put a value in "double quotes" if it starts with a symbol, such as `"[` or `"**`.
- Use spaces, not tabs, to indent list items.

**The article** below the settings, in simple Markdown:

| You type | You get |
|---|---|
| `## Heading` / `### Smaller heading` | section headings |
| a blank line between paragraphs | separate paragraphs |
| `**bold**`, `*italic*`, `==highlight==` | **bold**, *italic*, apricot highlight |
| `[link text](../../features/#diet)` | a link (external links are fine too) |
| `- item` or `1. item` | a bulleted or numbered list |
| `> text` | a blue callout box |
| `> [!warning]` on the first line, then `> text` | an amber callout box |
| a `\| table \|` with a `\|---\|` line under the header | a table (leave the first header cell empty to make the first column bold row labels; add `Table: caption` below it for a caption) |
| a ` ```chat ` block with `You:`, `Claude:`, `tool:`, `note:` lines | an example AI conversation |
| a line starting with `<` | raw HTML, copied as-is (rarely needed) |

## Blog posts

Copy `blog/_TEMPLATE.md` to `blog/your-post-name.md`. The template explains every setting.

- **Where each setting shows up:**
  - The post page uses the title, byline, key takeaways, article and FAQ.
  - The blog index and the "Keep reading" cards on related posts use the `title`, `summary`,
    `category`, `published` date, `reading_time`, `thumbnail` screen and `color`.
  - Google and link previews use `description` and `seo_title`. The newest post is featured
    at the top of the blog index.
- **FAQ:** the `## Frequently asked questions` section at the end is shown on the page *and*
  sent to Google as FAQ data, so write each answer as a complete sentence.
- **Sitemap and llms.txt:** the build adds every post to `sitemap.xml` (dated by `updated`, or
  `published`) and to the Blog list in `llms.txt`.
- **Drafts:** `draft: true` builds the page so you can preview it at `/blog/your-post-name/`,
  but leaves it off the blog index, the sitemap and llms.txt.
- **Share image:** a post's share image is `assets/og/<post-name>.png` if it exists; otherwise
  the homepage image is used. Ask for one to be made when you publish.
- **Same-day order:** posts published on the same day are ordered by `order:` (lower first).

## Screens and colours

- **Screens** (app screenshots, in `assets/screens/`): `today`, `diet`, `feeds`, `labs`,
  `growth`, `emergency`, `circle`, `ai`, `aiaccess`.
- **Colours:** `apricot`, `coral`, `mint`, `lilac`, `slate`.

## What the build never touches

These are still edited directly as HTML:
- the privacy and terms pages (`privacy/`, `terms/`)
- the Support page and its guides (`support/`)
- the AI sign-in page (`oauth/`)
- the invite page (`invite/`)

Don't change anything inside `<main>` of `oauth/consent/` or `invite/accept/` without testing a
real Claude/ChatGPT connection and an invite link.
