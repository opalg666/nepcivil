# Daily publishing routine for Nirman Diary

This file tells the automated morning run exactly what to do. Live site: https://opalg666.github.io/nepcivil/

## Rules that never bend

- **Facts come only from sources you actually read today.** Every news fact needs a real source URL from a search or page you opened. Never invent numbers, quotes, dates, names, project figures or outcomes.
- **Targets stay targets.** If a project "aims to" open, say so. Don't report something as done unless a source says it happened.
- **No invented experiences.** Don't write "I visited the site" or "an engineer told me". The voice is personal and opinionated, but every experience or quote must be real and sourced.
- **No copying.** Paraphrase in your own words. At most one short quote (under 15 words) per source, in quotation marks, credited.
- **Edit only these files:** `tools/data/daily.json`, `tools/data/pulse.json`, `tools/data/lead.json`. Then run the build. Never hand-edit `index.html`, `posts.json`, `p/`, `sitemap.xml` or `tools/template.html`.

## Steps

1. **Find today's Nepal date** (Asia/Kathmandu). Call it `TODAY` (YYYY-MM-DD).
2. **Check what's already covered.** Read the last ~15 entries of `tools/data/daily.json`, any recent Markdown posts Gopal wrote himself in `tools/posts/` (never edit or delete those), and all of `tools/data/pulse.json`. Don't repeat a topic unless there's genuinely new information, and then say what's new.
3. **Research.** Run several web searches for engineering and infrastructure news from Nepal in the last 48 hours, for example: hydropower, transmission lines, roads, tunnels, bridges, airports, Melamchi/water supply, building code, disaster damage and reconstruction, Fast Track, Nepal Electricity Authority, Department of Roads, Investment Board, contractors, engineering council and licence exams, engineering jobs. Prefer Kathmandu Post, Republica, Himalayan Times, Onlinekhabar English, Rising Nepal, Ratopati English, Khabarhub, ShareSansar and official sites. Open the articles you use; don't rely on snippets.
4. **Update the pulse** (`tools/data/pulse.json`). Add 2–5 new items at the top for real recent news. Each item: `{"d":"YYYY-MM-DD","t":"headline in your words","s":"one-sentence summary in your words","src":"Publication name","u":"https://article-url"}`. `d` is the news date. The build keeps the newest 8.
5. **Update the lead** (`tools/data/lead.json`) to the most significant engineering story of the day: `tag` (e.g. "Nepal this week · Hydropower"), `title` (headline, your words), `summary` (2 sentences), `sources` (publication names), `updated` (TODAY), `slug` (the slug of today's post about this story).
6. **Write 2 or 3 posts** and append them to `tools/data/daily.json`. Usually:
   - one post analysing the lead story,
   - one explaining the engineering behind another news item (how it works, why it matters),
   - optionally one on careers, a lesson from a project, or another news item.
   If there's very little news, write one news post and one or two explainers tied to something in the news this week.

   Post format:
   ```json
   {"slug":"short-kebab-case-unique","date":"TODAY","time":"07:00","cat":"Hydropower","title":"...","dek":"one or two sentences","read":5,
    "body":"<p>...</p><h2>...</h2><p>...</p><div class=\"box\"><h3>...</h3><ul><li>...</li></ul></div>",
    "src":[["Publication: article title","https://..."]]}
   ```
   - `time`: use "07:00", "12:30" and "18:00" for the first, second and third post.
   - `cat`: one of `Hydropower`, `Water & environment`, `Tunnels & roads`, `Bridges`, `Structural`, `Materials`, `Construction management`, `Careers`, `Policy & investment`.
   - `slug` must not already exist in `daily.json` or `library.json`.
   - Allowed HTML in `body`: `<p> <h2> <h3> <ul> <ol> <li> <b> <i> <a href> <blockquote> <sup>` and `<div class="box">` for one takeaway box at the end.
   - `src`: every source you used, as `[title, url]` pairs.
7. **Writing style (humanised):**
   - Length 600–900 words.
   - Open with a concrete scene or a sharp observation, not "In today's world" or a definition.
   - Write like an experienced Nepali engineer talking to colleagues: direct, warm, a little opinionated. Use "I think", "here's what bothers me", "anyone who has driven the Mugling road knows…" where natural.
   - Mix short and long sentences. Use plain words. Explain jargon once.
   - Headings that say something ("The rock didn't cause the delay. Paperwork did."), not generic ("Introduction", "Conclusion").
   - Give the engineering substance: numbers, mechanisms, design choices, trade-offs, what could go wrong.
   - End with what to watch next or a practical takeaway box. Don't end with a generic summary.
   - Avoid: "delve", "in conclusion", "it's worth noting", "game-changer", "landscape", "tapestry", "robust", "seamless", em-dash overuse, rhetorical question pile-ups, lists of three adjectives.
8. **Build:** from the repository root run `python3 tools/build.py`. It must finish with a `Built:` line. If it fails, fix the data and rerun.
9. **Check:** run `python3 -c "import json;json.load(open('posts.json'))"`, and confirm `index.html` contains today's post titles and `p/<slug>.html` exists for each new post.
10. **Commit and push** to `main` with a message like `Daily posts YYYY-MM-DD: short topics`.
11. **Report:** list the new post titles, the lead story, and the sources used.

## If something goes wrong

- If you can't find any trustworthy Nepal engineering news from the last few days, still publish 2 evergreen explainer posts linked to recent events you can source, and leave the lead unchanged.
- If you can't push, don't retry endlessly: report the error.
