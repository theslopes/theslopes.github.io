# Slope — v0.2
Slope homepage, compact native-size player, centered navigation, 3 category routes,
9 proposed draft games, SEO generation and GitHub Pages deployment.

## Before you publish
- Choose your public organization name. Example: slope-unblocked.
- Create a public organization repository named exactly <organization>.github.io.
- Confirm you are permitted to embed the Y8 game on this website. The embed URL supplied
  for this project is https://www.y8.com/embed/slope. This package does not reproduce
  or host the game itself.
- The public website brand is Slope. Category choices and draft game choices are provisional.
- GitHub Pages is intended for permitted static site use. Review its usage limits and terms,
  especially before commercializing the site.
- No Google Analytics, ads, accounts, or recently-played tracking are included.

## Upload and launch using GitHub's website (no local coding or Python required)
1. Extract this ZIP on your computer. Open the extracted directory containing this README.
2. Open your new PUBLIC repository on GitHub. Ensure the default branch is named main.
   If it is completely empty, initialize it with a README first (or create one using Add file).
3. Open Settings > Pages. Under Build and deployment, set Source to GitHub Actions.
4. Return to Code > Add file > Upload files. Upload the contents of the extracted directory,
   NOT the outer directory itself. Preserve folders: assets, data, scripts, templates.
   If replacing the initial README, confirm the replacement.
   Use commit message: feat: initialize Slope website and static SEO build
5. IMPORTANT: Ensure the hidden .github/workflows/deploy.yml file is uploaded with the exact
   path. If your file explorer or GitHub upload did not include it, create it separately:
   Add file > Create new file, enter .github/workflows/deploy.yml, open the extracted copy
   in a text editor, copy its COMPLETE contents, and commit using:
   ci: automate GitHub Pages build and deployment
   Also upload .gitignore if it was hidden (not required by the build).
6. Open the Actions tab and select Build and deploy Slope Play (existing workflow name). If no run starts, choose
   Run workflow, select main and click Run workflow. Wait for both build and deploy to pass.
7. Open Settings > Pages and visit the published website link. The pipeline gets the final
   canonical site address from GitHub; there is no domain value for you to edit.
8. Test the game loads; verify its license/embedding permission, keyboard controls, fullscreen,
   reload, search and favorites on desktop and mobile. Check provider content and policies.
   Send screenshots if anything doesn't work.

Official references:
- https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site
- https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site
- https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits

## Current content and SEO behavior
The program generates a homepage, game directory, category directory, running/arcade/racing pages,
about and privacy pages, a non-indexed blog placeholder and a 404 page.
Nine proposed games are drafts; they do not become public, playable pages or sitemap entries until
we have the authorized HTTPS embed, researched original content and metadata. At this milestone
ONLY the Slope homepage is included in the sitemap. Other listings/category pages become indexable
when their actual game content is available. There are no fake ratings or ratings markup.
Use the final GitHub Pages site URL as the Search Console URL-prefix property and submit sitemap.xml.
For a project-site URL /Slope/, robots.txt is within that path and is not a host-level robots file;
the root organization site is preferred for correct control of robots.txt.

## Future publishing (you do not need to edit this yourself)
Send the game name and embed URL/code to your assistant; it will provide complete replacement
data/games.json and any needed images or other changed files, with individual commit messages.
The build automatically creates the game page, category grids, related games, catalog and sitemap.
Set status to published only after all required fields are complete. Optional thumbnails can use
authorized images in assets/images (set thumbnail to assets/images/filename.webp).
To change the site's visible brand: edit data/site.json. No external navigation links or provider
credit buttons are permitted in first-party output. The build validator rejects outbound links.
If a game has a fixed-size embedded player, set numeric native_width and native_height to its
verified native dimensions; the complete frame will be proportionally scaled. Third-party
embedded content is controlled by its host and may require attribution. Only use permitted embeds.
The blog is intentionally unpublished from navigation until content is ready. No existing game
code or artwork is recreated; third-party content is embedded.

## Local development (optional, for testers)
Requires Python 3.10+; no third-party Python packages.
    python3 scripts/test_build.py
    python3 scripts/build.py
    python3 scripts/validate.py dist --base-url http://localhost:8000/
    python3 -m http.server 8000 --directory dist
Open http://localhost:8000/ in a browser. The default localhost URLs are for preview only.
To build for a specific Pages site use:
    python3 scripts/build.py --base-url https://your-organization.github.io/
Never upload generated dist or Python __pycache__ directories to the repo. The workflow generates
the deployment artifact itself. It publishes dist, not the source files.
To test the JavaScript syntax (Node.js optional): node --check assets/js/main.js

## Commit messages / file delivery
If you upload everything at once, use:
    feat: initialize Slope website and static SEO build
If uploading or replacing files individually:
| File | Commit message |
| --- | --- |
| data/site.json | chore: define site identity and initial categories |
| data/games.json | content: add Slope homepage content and planned game drafts |
| templates/layout.html | feat: add shared site layout and navigation |
| templates/game.html | feat: create responsive game player and content template |
| templates/listing.html | feat: add reusable game and category listings |
| assets/css/style.css | style: add dark responsive card design |
| assets/js/main.js | feat: implement game controls search and favorites |
| assets/images/icon.svg | feat: add original site favicon |
| scripts/build.py | feat: generate static pages and technical SEO files |
| scripts/validate.py | test: validate links sitemap and game placement |
| scripts/test_build.py | test: cover root and project Pages paths |
| .github/workflows/deploy.yml | ci: automate GitHub Pages build and deployment |
| .gitignore | chore: exclude local build artifacts |
| README.md | docs: document installation and publishing |
| TEST-REPORT.md | docs: record local validation and pending browser checks |
