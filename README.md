# Nirman Diary

Engineering news and explainers from Nepal. A static site, ready for GitHub Pages.

## What's in this folder

| Path | What it is |
|---|---|
| `index.html` | Home page: Nepal pulse, today's posts, careers, community, library, vlog, about, privacy/terms/contact |
| `posts.json` | The 100-post library, loaded by the home page for search and filters |
| `p/*.html` | One page per post (103), so Google can index every article |
| `sitemap.xml`, `robots.txt` | For Google Search Console |
| `404.html` | Not-found page |
| `.nojekyll` | Tells GitHub Pages to serve files as they are |

## Put it live on GitHub Pages

1. Sign in at github.com (create a free account if needed).
2. Click **New repository**. Name it `nepcivil`, set it to **Public**, and click **Create repository**.
3. On the new repository page, click **uploading an existing file**.
4. Drag in **everything inside this folder**: `index.html`, `posts.json`, the `p` folder, `sitemap.xml`, `robots.txt`, `404.html`, `README.md`. Then click **Commit changes**.
   - `.nojekyll` is hidden on most computers. If it doesn't upload, click **Add file → Create new file**, name it `.nojekyll`, leave it empty, and commit.
5. Go to **Settings → Pages**. Under **Build and deployment**, choose **Deploy from a branch**, branch **main**, folder **/ (root)**, then **Save**.
6. Wait a minute or two. The site appears at `https://opalg666.github.io/nepcivil/`.

## Before applying for AdSense

- **Use your own domain.** AdSense needs a domain you own, such as `nirmandiary.com`, not a `github.io` address. Buy one from any registrar, then in **Settings → Pages → Custom domain** enter it and follow GitHub's DNS instructions. Tick **Enforce HTTPS** once it's available.
- **Update the URLs.** `sitemap.xml`, `robots.txt` and the canonical links in each page currently use `https://opalg666.github.io/nepcivil/`. Regenerate them with your real address (ask Claude, or run `python3 build_site.py https://www.yourdomain.com/`).
- **Submit the sitemap** in Google Search Console.
- **After approval:** paste the AdSense `<script>` tag into the `<head>` of `index.html` and each page in `p/`, replace the grey "Advertisement" boxes with ad units, and add an `ads.txt` file at the root with the line Google gives you.

## Adding a post yourself

1. In this repository on github.com, open the `tools/posts` folder.
2. Open `_TEMPLATE.md`, copy everything, then go back and click **Add file → Create new file**.
3. Name the file `YYYY-MM-DD-short-title.md` (for example `2026-12-15-laps-in-columns.md`), paste the template and fill it in:
   - `title`, `date`, `time` (Nepal time, e.g. 09:00), `category` and `summary` are required.
   - `category` is one of: Hydropower, Water & environment, Tunnels & roads, Bridges, Structural, Materials, Construction management, Careers, Policy & investment.
   - List sources under `sources:` as `- Name | https://link`.
   - Write the article under the second `---` line. Blank line between paragraphs, `## ` for headings, `- ` for bullets, `**bold**`, `[link](https://...)`, and a `:::box Title` … `:::` block for a takeaway box.
4. Click **Commit changes**. GitHub rebuilds and publishes the site in about a minute (watch the **Actions** tab).

To fix a typo later, open your `.md` file, click the pencil icon, edit and commit. To remove a post, delete its file.

The newest date across all posts becomes "Today's posts" on the home page; older posts move to the library.

## How the site is built

`tools/build.py` turns `tools/template.html`, `tools/data/*.json` and `tools/posts/*.md` into `index.html`, `posts.json`, `p/*.html` and `sitemap.xml`. GitHub Actions (`.github/workflows/build.yml`) runs it on every commit. A scheduled Claude task adds 2–3 news posts every morning following `tools/DAILY.md`.
