# Billu Bhayankar
A responsive Next.js App Router editorial blog with five creative/digital-lifestyle niches, 40 long-form articles and original local WebP editorial covers. The design uses a clean, Astra-inspired editorial layout rather than copying Astra.
## Local setup
Use Node.js 22 or 24. Extract the ZIP and run:
```sh
npm ci
cp .env.example .env.local
npm run dev
```
Open http://localhost:3000. Run npm test for article checks, npm run build for the production build, then npm start.
## GitHub and Vercel
Create an empty GitHub repository. In the extracted project:
```sh
git init
git add .
git commit -m "Initial Billu Bhayankar release"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/billu-bhayankar.git
git push -u origin main
```
Import the repository into Vercel as a Next.js project. Keep the default build command and output settings. Set NEXT_PUBLIC_SITE_URL to the actual production HTTPS domain (no trailing slash), then deploy. Configure the variables below and redeploy when changing public variables. Point a custom domain to Vercel if desired. Do not commit secrets.
## Advertising
Set NEXT_PUBLIC_ADSENSE_CLIENT to the actual ca-pub identifier and NEXT_PUBLIC_ADSENSE_SLOT to your responsive unit. The script and slots render only when configured. Set ADS_TXT to the exact authorized seller lines supplied by your providers (newline or literal backslash-n supported). Check /ads.txt on the production domain. Third-party networks can be integrated in components/ad.tsx using their approved script and placement requirements. Advertising approval is not guaranteed. Configure a suitable consent management platform before enabling ads where required; review current provider rules.
## Contact
Create a Resend account, verify a sender domain and set RESEND_API_KEY, CONTACT_FROM and CONTACT_EMAIL. The POST endpoint validates data server-side, checks origin and uses a honeypot. It reports unconfigured delivery rather than claiming success. Add hosted rate limiting/WAF before accepting public traffic at scale. Use a test message after deployment; no email is sent without credentials.
## Editorial and policy
Content is stored in content/posts.json with individual titles, unique slugs, dates, categories, example-driven sections and local WebP assets. Images are original programmatic editorial illustrations, not stock photos. Articles use a shared lesson/workshop structure; edit and review wording before commercial publishing. No third-party plagiarism scan was performed. The author is the site editorial organization rather than invented personal identities. Customize the legal notices to match your jurisdiction, retention practices, business identity, actual vendors and consent setup; the supplied generic draft is not legal advice.
## Search and SEO
/blog supports query search, category filters and 9-item pagination. Each post includes article JSON-LD, metadata, canonical URL, related posts and table of contents. /sitemap.xml and /robots.txt are generated. Use the actual site URL in production and submit the sitemap to search engines. Update posts.json and add a corresponding local asset to publish more articles.

## Verification performed
- Dependency installation and Next.js production build (53 generated pages) completed.
- Content validation: 40 distinct slugs, 40 local covers; post bodies range from 1,190 to 1,272 words.
- HTTP smoke tests: all 49 main/article/SEO routes, search empty state, category counts, pagination and invalid contact validation passed.
- To repeat smoke tests, run npm start -- --hostname 127.0.0.1 --port 3412 in one terminal, then node scripts/smoke.mjs in another.
- Live provider delivery, real advertising, visual device testing and independent plagiarism testing were not performed.
