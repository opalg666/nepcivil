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
2. Click **New repository**. Name it `nirman-diary`, set it to **Public**, and click **Create repository**.
3. On the new repository page, click **uploading an existing file**.
4. Drag in **everything inside this folder**: `index.html`, `posts.json`, the `p` folder, `sitemap.xml`, `robots.txt`, `404.html`, `README.md`. Then click **Commit changes**.
   - `.nojekyll` is hidden on most computers. If it doesn't upload, click **Add file → Create new file**, name it `.nojekyll`, leave it empty, and commit.
5. Go to **Settings → Pages**. Under **Build and deployment**, choose **Deploy from a branch**, branch **main**, folder **/ (root)**, then **Save**.
6. Wait a minute or two. The site appears at `https://YOUR-USERNAME.github.io/nirman-diary/`.

## Before applying for AdSense

- **Use your own domain.** AdSense needs a domain you own, such as `nirmandiary.com`, not a `github.io` address. Buy one from any registrar, then in **Settings → Pages → Custom domain** enter it and follow GitHub's DNS instructions. Tick **Enforce HTTPS** once it's available.
- **Update the URLs.** `sitemap.xml`, `robots.txt` and the canonical links in each page currently use `https://YOUR-USERNAME.github.io/nirman-diary/`. Regenerate them with your real address (ask Claude, or run `python3 build_site.py https://www.yourdomain.com/`).
- **Submit the sitemap** in Google Search Console.
- **After approval:** paste the AdSense `<script>` tag into the `<head>` of `index.html` and each page in `p/`, replace the grey "Advertisement" boxes with ad units, and add an `ads.txt` file at the root with the line Google gives you.

## Adding new posts

New daily posts go into the `POSTS` list in `index.html` (or the library in `posts.json`), then the post pages and sitemap are rebuilt and re-uploaded.
