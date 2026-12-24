# Slope — v0.8
Fourteen published game pages, three category routes, original gameplay guides, related games, editorial cross-links, supplied branding support, a responsive shared footer, policy pages, and GitHub Pages deployment.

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
   NOT the outer directory itself. Preserve folders: assets, data, scripts, templates, verification.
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
   canonical site address from GitHub; the local build default is https://theslopes.github.io/.
8. Test the game loads; verify its license/embedding permission, keyboard controls, fullscreen,
   reload, search and favorites on desktop and mobile. Check provider content and policies.
   Send screenshots if anything doesn't work.

Official references:
- https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site
- https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site
- https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits

## Current content and SEO behavior
Fourteen published game pages are generated:
- Running Games (5): Slope, Slope 2, Slope 3, Run 3 and Tunnel Rush.
- Racing Games (4): Drift Boss, Drift Hunters, Escape Road and Drive Mad 2
  (Drive Mad Winter edition).
- Arcade Games (5): Subway Surfers, Speed Stars, Moto X3M, Moto X3M 2 and
  Moto X3M 3 (Pool Party edition, identified accurately in its gameplay guide).
Drive Mad 3 is reserved as a draft because the supplied Fancade URL was
unrelated. Four other proposed games remain unpublished drafts.
Every published game page links directly to the other thirteen games in the
Related Games grid, prioritizing its category, and has contextual editorial
links. The grid supports up to 24 other games before selecting a subset.
Category pages and the all-games directory provide additional crawlable
links. All three categories are populated and indexable. Published pages
and indexable directories enter sitemap.xml, including About Us, Privacy Policy
and DMCA Policy. Drafts, 404 and the blog placeholder do not. The current build
contains 22 indexable canonical URLs. All three policy pages link to one another
and to the homepage, and every content page links to them through the footer.
The sitemap and robots.txt are generated automatically on every deployment.

## Google Search Console (one-time owner verification)
1. Navigate to https://search.google.com/search-console/ and sign in.
2. Add a URL-prefix property for https://theslopes.github.io/ (including the final slash).
3. Choose the HTML file verification method and download the Google-provided file.
4. Upload the original, unchanged file into the repository's verification/ folder.
   Commit it, wait for GitHub Actions to deploy, and open the file's public URL at
   the website root to confirm it is available. Do not upload the file directly
   to the repository root: the workflow publishes generated dist, not raw source.
5. Return to Search Console and click Verify. Keep the verification file in the
   repository, so it remains available after future deployments.
6. In the verified property, open Sitemaps, enter sitemap.xml and click Submit.
   The sitemap URL is https://theslopes.github.io/sitemap.xml.
Alternative: choose HTML tag verification, copy the tag's content value into
   google_site_verification in data/site.json, deploy and click Verify.
Google verification requires an actual ownership credential from the account owner.
This update does not include a fabricated token or automatically verify the account.

Official Google instructions:
- https://support.google.com/webmasters/answer/9008080
- https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap

## Policy pages
The About Us and Privacy Policy describe Slope's own editorial role and its actual
website features. They do not name external websites, but accurately disclose that
embedded players and service operators may process data, and that game materials
remain subject to the rights of their respective owners. The DMCA Policy describes
notice contents but intentionally does not list a public email, as requested. It
is informational and does not constitute a registered agent designation or claim
of safe-harbor eligibility. Review the applicable legal requirements and provide
a suitable copyright-notice channel before relying on it for statutory compliance.
Official information: https://www.copyright.gov/dmca-directory/

## Upload your supplied branding and featured images
Place these exact lowercase filenames in assets/images/ (not in the generated dist folder):
- slope-logo.webp
- favicon.png
- slope.webp
- slope-2.webp
- slope-3.webp
- drift-boss.webp
- run-3.webp
- tunnel-rush.webp
- drift-hunters.webp
- escape-road.webp
- drive-mad-2.webp
- drive-mad-3.webp (reserved; not displayed until the game is published)
- subway-surfers.webp
- speed-stars.webp
- moto-x3m.webp
- moto-x3m-2.webp
- moto-x3m-3.webp (Pool Party)

Use actual WebP and PNG files as appropriate; do not merely rename extensions.
The site automatically uses the logo, favicon and corresponding game images when
they are present. Game images appear on their corresponding category pages and Related Games
tiles. The related grid sits after all game content, directly above the footer.
Individual game articles do not contain a featured image, while social-preview
image metadata is retained. The All games directory remains available through
internal links but is no longer in the header. The header shows direct links to
all three categories with inline decorative icons. The header logo is unchanged from v0.3; the footer reuses the same logo.
No cropping or replacement is applied.
Until upload, the site uses its existing text/icon brand, SVG favicon and initial-based
category card placeholders with no broken images.
A 16:9 image (for example, 1200 x 675 px) is recommended for the gameplay illustrations.

## Future publishing (you do not need to edit this yourself)
Send the game name and embed URL/code to your assistant; it will provide complete replacement
data/games.json and any needed images or other changed files, with individual commit messages.
The build automatically creates the game page, category grids, related games, catalog and sitemap.
Set status to published only after all required fields are complete. Optional thumbnails can use
authorized images in assets/images (set thumbnail to assets/images/filename.webp). Missing optional artwork uses a safe fallback.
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
    python3 scripts/validate.py dist --base-url https://theslopes.github.io/
    python3 -m http.server 8000 --directory dist
Open http://localhost:8000/ in a browser. Local builds use the configured canonical URL.
To build for a different Pages site use:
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
| data/games.json | content: publish five additional game guides and cross-links |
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
