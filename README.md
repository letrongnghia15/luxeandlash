# The Luxe and Lash — website

Static website for The Luxe and Lash (Lynnwood, WA), rebuilt from the GoDaddy Airo draft. Plain HTML/CSS/JS, hosted free on GitHub Pages. No build step needed to publish.

## Pages
`index.html` · `services.html` · `about.html` · `book.html` · `contact.html` · `privacy.html` · `terms.html` · `404.html`

## Before going live (TODO)
1. **Images** – add these files to `images/` (names must match):
   `hero.webp`, `services-lash.webp`, `services-brows.webp`, `services-skincare.webp`, `about.webp`, `logo.png`.
   Until they are added, the image areas show a dark gold gradient.
2. **Phone** – replace `(425) 555-1234` (placeholder).
3. **Booksy link** – replace `https://booksy.com` with the studio's own Booksy page.
4. **Forms** – create a free form at formspree.io and replace `YOUR_FORM_ID`.
5. **Reviews** – paste real client reviews in the "What Our Clients Say" section of `index.html` (template is in a comment there).
6. **Team** – confirm the artist names/bios on `about.html` and `book.html`.
7. **Hours** – confirm Saturday hours (the GoDaddy draft had both 10–6 and 10–7).

## Custom domain
When the domain (e.g. theluxeandlash.com) is ready:
1. Repo **Settings → Pages → Custom domain**: enter the domain, then tick **Enforce HTTPS**.
2. At the domain registrar, add DNS records: 4 `A` records for `@` → `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`, and a `CNAME` for `www` → `letrongnghia15.github.io`.
3. Change `SITE` in the build script (or find/replace `https://letrongnghia15.github.io/luxeandlash/`) to the new domain so canonical URLs, sitemap and schema point to it.
4. Submit `sitemap.xml` in Google Search Console and set up the Google Business Profile with the same name, address and phone.
