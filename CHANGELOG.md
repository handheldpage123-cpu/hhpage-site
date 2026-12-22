# Changelog

## Unreleased — Apex Pulmonary case study refresh (2026-12-22)

Steven asked for the Apex result on the home page and its case-study page to lead with the ranking win.

- **Home and Work cards** (`src/data/results.ts`): Apex is now "From a brand-new practice to #1 on Google Maps in three months" (the earliest confirmed #1: map result on Jun 2, 2026; organic #1 confirmed Sep 26) with a "#1" ring (was the 61% organic share).
- **Case study** (`src/content/case-studies/apex-pulmonary.md`): new title, meta, numbers table, three takeaways and story (new practice, complete optimized site at launch, 2026 and 2027 SEO and AI search practices, ranking timeline), plus three on-page questions. Figures now cover launch through November 2026.
- **Graphics** (`src/assets/viz/apex/`): ranking timeline, visits by channel since launch, and since-launch result tiles replace the October versions.
- **Case-study template** (`src/pages/work/[slug].astro`, all three studies): moved from the old `Base` layout to design v3 (`InnerV3`, Arial, current header and footer). Order: navy hero, headline results bar (`highlights`), At a Glance, results with charts, the story, Before and After table (one card per metric on phones), Common Questions accordion (`faqs`, with FAQPage schema), other case studies, closing band. Styles are the `cs-` block in `inner-v3.css`. Checked at 390, 768 and desktop widths, light and dark. Chart lettering is small at phone width.
- **Home page set** (Steven, 2026-12-22): three different kinds of win, so the cards do not read alike: Hoffman traffic growth (9x), Apex Google Maps ranking (#1 three months after launch), Mindful search visibility (47x). Mindful's card and case study lead with the 47x figure again; its Google Maps result is the second takeaway. SAVED FOR LATER: Angleton Family Dental (#1 Google Maps for "dentist in angleton tx" since Jun 30, 2026; cited in Google AI Overviews for 25 searches; but keyword footprint and estimated traffic fell through 2026, and launch date and blog authorship need confirming) and Stevenson Smiles (domain first ranked Sep 2026, too early; revisit spring 2027). Neither report has Business Profile or Search Console connected.
- **Mindful** (first pass, superseded by the line above for the headline): led with "#1 on Google Maps for pediatric orthodontist searches in McKinney" (live checks from McKinney, Dec 22, 2026: #1 map result for "pediatric orthodontist mckinney", "pediatric orthodontist mckinney tx" desktop and mobile, and "pediatric dentist and orthodontist mckinney"; #2 for "kids orthodontist mckinney tx"). No earlier snapshots exist for these searches, so the page says "seven months after launch" and makes no claim about when #1 was first reached. Not in the map results or local top 10 for "pediatric dentist mckinney". New charts: local rankings, Search Console impressions by month, since-launch tiles (GA4 and GBP, May 11 to Nov 30, 2026). The two Semrush keyword charts were removed.
- **Supporting art** (Steven, 2026-12-22: ChatGPT image generation, model gpt-image-2.6-sunburst, 3 images): one illustration per case study beside the hero title on wide screens (`art`), and a 1200x630 share image per case study (`ogImage`, built from the illustration plus the client name and headline). No people, logos or generated text. Originals in `design/art/case-studies/`.
- **Default share image**: `public/og-default.png` (1200x630) now exists; every page without its own `ogImage` uses it. Built from the white logo file and the site tagline. The logo source is only 300px wide, so it is slightly soft; replace when a larger logo file is available.
- **Sources note**: new optional `sourcesNote` field on case studies replaces the default Semrush note when figures come from elsewhere.
- Data: DataForSEO Google result snapshots (Feb 24, Apr 13, Jun 2, Jul 27, Sep 26, 2026) and a live check from Flower Mound on Dec 22, 2026; GA4 and Google Business Profile, Mar 1 to Nov 30, 2026 (from the client's Looker Studio report). FOLLOW-UP: client sign-off and a quote; supporting art from ChatGPT image generation is pending Steven's API key.

## Unreleased — menu (2026-12-17)

- Menu is now About, Services, Blog (`site.nav`), in the header and the footer. Industries, How we work and Work are hidden from both menus until Steven finishes those pages; the pages still exist and the home page still links to them.

## Unreleased — service pages in the v3 style (2026-12-17)

Steven asked for the service pages to match the home page and the new internal pages now; the designer will review afterwards. No mockup exists for these, so they are built from the same parts.

- **Services index** (`src/pages/services/index.astro`): navy hero with the tagline and booking button, stat bar, the three service groups as icon cards (same icons as the home page, now in `src/components/v2/art.ts`), orange closing band.
- **Service page template** (`src/pages/services/[slug].astro`, all ten services): navy hero with breadcrumb, booking button and "Last updated"; stat bar; centred intro; solutions as three cards; process as numbered cards (3, 4 or 5 steps); HH Page Advantage as a navy band; the testimonial video block on Media Production; card-style FAQ as on the home page; orange closing band.
- Copy, titles, meta descriptions, schema and Markdown twins are unchanged.
- `check:a11y` also covers `/services/`, `/services/seo/` and `/services/media-production/`.
- Stacked on the internal pages branch (PR #32).

## Unreleased — internal pages on the designer's mockups (2026-12-17)

The designer's page mockups (`design/comps/designer-2026-12-17/`) applied to five pages: About, Blog, How we work, Industries and Work.

- New `src/layouts/InnerV3.astro` (wraps BaseV2), `src/styles/inner-v3.css`, and `src/components/v2/InnerHero.astro`, `StatBar.astro`, `CtaBand.astro`. The five pages no longer use `Base.astro` / `global.css`.
- **About:** navy hero, stat bar, philosophy cards with icons, team cards with an initials banner, orange closing band.
- **How we work:** hero with the booking button, stat bar, "after hello" intro with the speech-bubble art, four numbered process cards, navy client-ownership band.
- **Industries:** three cards with the home page's line art (moved to `src/components/v2/art.ts`).
- **Blog:** wide post card with artwork; "Read" goes to the post (the mockup linked back to the blog index).
- **Work:** case-study cards with the site screenshot in a browser frame, logo, headline number and summary.
- Copy, titles, meta descriptions, schema and Markdown twins are unchanged; the mockups' text matched the site.
- Fonts: Arial with heavy headings, as on the home page (Steven, 2026-12-17). The mockups were set in Figtree.
- Work cards use the home page's Client Results headline and sentence per client (`src/data/results.ts`, now shared by both pages), and show the white client logos in dark mode. The case-study files are unchanged.
- Colours use the shared tokens, so the pages also work in dark mode (the mockups are light only).
- Shared header and footer (also on the home page): the current section is underlined in the menu; the footer adds the tagline, support email and support hours, as in the mockups. The phone call / book bar stays on phones.
- `check:a11y` now covers the five pages as well as the home page.
- Not changed: Services, Contact, Book, Support, and the single industry, blog post and case-study pages (still on the earlier template).

## Unreleased — home page review fixes (2026-12-15)

From Steven's decisions in the Rebuild Console's Home page review.
- **A1** Footer phone and llms.txt links get a 44px tap area.
- **A2** Hero form says "All fields are required."
- **A3** `LeadForm` shows errors as text under each field (aria-invalid, aria-describedby, focus to the first problem) instead of browser pop-ups. Applies to every form that uses the component (home hero, Contact, Support). New `--error` token, light and dark.
- **A4** "Explore the case study" sits on a solid navy strip with white text on the Website Designs cards.
- **D1** Hero form button now reads "Request my strategy call"; "Book a strategy call" stays for the calendar.
- **D2** Logo row is the 8 most legible logos in one row (Guardian Capital out); 4 per row on tablets, 2 on phones.
- **D3** Home footer reads "© 2026 Hand Held Page. All rights reserved." `site.legalName` (schema, llms.txt) is unchanged until the legal entity name is confirmed.
- **D5** "See all our work" removed under Client Results; the button under Website Designs stays.
- **N3** `npm run check:a11y` runs axe-core (WCAG 2.2 A/AA) on the built home page in light and dark mode on every PR. One new dev package: axe-core. It drives the runner's own Chrome, so no browser package.
- Skipped by Steven: D4 (Website Designs cards), D6 (ring headings), N2 (designer note).

## Unreleased — designer fonts/colours and new phone number (2026-12-15)

- Home page now uses the designer's Arial type and her light and dark palettes (`home-v3.css` maps them onto the v2 tokens). Two holds for WCAG: form-field borders stay at 3:1, and the focus ring is navy (light) / light orange (dark). Bricolage Grotesque and Figtree no longer load on the home page; Jost stays for the logo wordmark.
- Phone number changed site wide to (832) 979-7258 (`site.ts`, plus the lead-form error message). Header, footer, mobile call bar, schema and llms.txt all read it from `site.ts`.

## Unreleased — home page design v3 (2026-12-15)

Steven chose the designer's Concept 03 (`design/comps/designer-2026-12-15/hhpage-v3.html`) with the Services section from her v2 concept (`hhpage-v2.html`).

- **Home** (`src/pages/index.astro`, new `src/styles/home-v3.css`): light header and pill buttons; hero with orange second tagline line, stats inside the hero, trend-line art and a white strategy-call form card (same GHL short form); static "Practices we work with" logo grid (replaces the rotating strip; dark mode keeps the white logos); Services as nine cards with icons (v2 concept); Advantage as three tiles; Client Results as metric rings (9x, 61%, 47x) in place of the charts; new Website Designs section (desktop and phone frames from the case-study screenshots); industry cards with line art; card-style FAQ; centred orange closing band; compact footer.
- Kept from the site, not the concept: site fonts and AA-checked colour tokens, "HH Page" brand name, H1 "Digital Marketing and Advertising Agency", phone in the header, line icons in place of the concept's text symbols.
- Only the home page uses BaseV2, so the header and footer changes affect the home page only.

## Unreleased — revised copy and site structure (2026-12-02)

Source: Google Doc "HHPage.com Rebuild – Revised Copy" (17 pages). This branch also carries the four held branches it depends on: case studies (#8), home redesign (#9), contact form (#13) and booking-first hero (#14).

- **Structure.** Three new service pages: `/services/website-hosting/`, `/services/meta-advertising/`, `/services/media-production/`. `/services/accessibility/` is now `/services/accessible-web-design/` and `/contact/thank-you/` is now `/thank-you/` (both 301 in `_redirects`). The `/services/` index is grouped into Digital Foundation, Visibility & Discovery, and Reputation & Connection (`site.serviceGroups`; each service names its `group`).
- **Service pages are structured data, not Markdown.** Every service follows one outline from frontmatter: hero (`title`, `lede`), stat bar, `intro`, `solutions`, `process`, `advantage`, optional `video`, `faqs`, `cta`. `outcomes`, `includes` and the Markdown body are gone. `summary` is the home-page card line and `indexBlurb` the services-index paragraph.
- **Home.** Booking-first hero keeps the short form with the new H1 and subhead. Sections now run: stat bar, The HHpage Advantage, Our Services (nine cards; organic social stays off the home page and footer), Client Results, Businesses We Serve, FAQ, closing call to action. "The deal" and "Why practices switch" sections are removed.
- **Client Results** reads `home.headline` / `home.blurb` from each case study's frontmatter and keeps the featured takeaway's graphic. Case-study pages themselves are unchanged.
- **About, How We Work, Book, Contact, Thank-you** rewritten to the doc. Team bios and the five general FAQs updated in their content files.
- **Shared.** Stat bar is three columns (100+, 15 Years, Nationwide Reach) from `site.proof`. The closing call to action defaults to `site.cta` ("Let's Talk" to `/contact/`); pages pass their own title and body. FAQ heading is "Frequently Asked Questions". Tagline, description and "Based in Houston, TX" updated in `site.ts`; llms.txt and the Markdown twins follow the new content.
- **Not in the doc, so unchanged:** industries pages, case-study pages, blog, support, privacy policy, billing/ACH.
- **Open items:** testimonial video URL for Media Production (`video.url`, placeholder until set); `PUBLIC_GHL_CALENDAR_URL` for the Book page; meta descriptions on the revised pages were written to fit the new copy and need a review.

## Unreleased — booking-first home hero (2026-11-20)

- Home hero rebuilt from design direction 7 (booking first): H1 "Book a strategy call. Leave with a plan and a price.", three things the call covers, the phone number, and a short strategy call form in the hero. Text sits on a fixed navy tint over the photo so it reads the same in light and dark themes (new tokens `--navy`, `--on-navy`, `--on-navy-muted`, `--accent-on-navy`).
- `LeadForm` gains `variant="short"` (name, practice name, email, phone, specialty) and `location`. The short form posts to the same GoHighLevel contact webhook with `form_name: "contact"` plus `form_location: "home_hero"`, and redirects to `/contact/thank-you/`. The full eight-field form on `/contact/` is unchanged.
- The hero photo is a generated placeholder (`public/images/placeholder-hero-office*.webp`), labeled on the page. Replace it with a real client office photo before launch.
- "The deal" list moved out of the hero to its own short section under the proof bar.

## Unreleased — contact form fields for GoHighLevel (2026-11-13)

- Contact form (`LeadForm kind="contact"`) now collects: name, practice name, medical specialty (free text with suggestions), email, phone, practice URL (optional), best way to communicate (phone / text / email), and "How can we help you?", with a Submit button. The support form is unchanged.
- New `/contact/thank-you/` confirmation page (noindex, out of the sitemap): success message, contact details, Book a strategy call link. The contact form redirects there after GHL accepts the post.
- Payload keys sent to the GHL inbound webhook: `name`, `first_name`, `last_name`, `practice`, `specialty`, `email`, `phone`, `practice_url`, `preferred_contact`, `message`, `form_name`, `page`, `submitted_at`.

## Unreleased — hidden billing/ACH pages and hidden-page plumbing (2026-10-29)

- `/billing/` and `/ach/` recreated from the legacy WordPress pages as hidden pages: `noindex` meta, `X-Robots-Tag` at the edge, `Disallow` in robots.txt, excluded from the sitemap, llms.txt and all navigation. The payment forms are inert (every field disabled, nothing posts) because a static site must not collect raw card/bank details; a secure payment page is tracked on the Operations board.
- `/proposals/*` reserved with the same hidden-page treatment; the four proposal pages (dental, healthcare, med-spa, chiropractic-pt) port over once the `galaxy2jake/hhpage-proposals` source is available.
- `_redirects`: `/billing/` and `/ach/` no longer bounce to `/support/`; `/ach-payment/` now 301s to `/ach/`.

## Unreleased — copy revisions from review round 2 (2026-10-29)

- Google Ads: gateway-services strategy section, clean account per client, service pages as landing pages, call-tracking FAQ.
- Listing management: GBP managed + syndication; no per-directory claiming; provider listings as an add-on.
- Review management: basic vs advanced plans, gatekeeping flow.
- Social media: `featured: false`, hidden from home and footer, "On request" on the services index.
- Accessibility: standards-first framing; widget is a usability aid.

## Unreleased — copy revisions from review round 1 (2026-10-29)

- Positioning reframed: transparent and fairly priced, no "cheaper than agencies" claims.
- Support hours corrected to Mon–Fri 8–5 Central; based in Texas.
- Old-site stats (92%, 99%) removed; proof bar now two stats with placeholders noted.
- Local Services Ads folded into the Google Ads page; `/services/local-services-ads/` 301s there.
- Essentials plan described (no prices). Contract and dev-fee language updated.
- Websites page: no CRM-wiring claims; simple-design stance; handover language.
- SEO page: zero-click framing, syndication not claiming, twice-yearly audits, content left alone after launch.
- Google Ads page: Google call tracking only; fees described not priced.
- Review management: reviews page + pop-up widget called out; Essentials vs advanced.
- CTA and book page: short presentation on the call; "no deck" removed.

## Unreleased — Phase 1: structure with draft copy (2026-10-28)

- Astro 7 scaffold, TypeScript strict, plain CSS with design tokens (light + dark).
- Layout, header with mobile nav, footer, CTA band, proof bar, FAQ accordion, breadcrumbs.
- Content collections with Zod schemas: services (8), industries (4), team (3), FAQs (5), case studies (1 placeholder, draft), posts (1 draft).
- Pages: home, services index + 8 detail, industries index + 4 detail, how we work, work, about, contact, support, book, blog index + post, privacy policy, 404.
- Native lead forms (contact, support) posting JSON to GoHighLevel inbound webhooks; mailto fallback until configured.
- GA4 loaded after page load; conversion events `book_call_click`, `form_submit`, `phone_click`, `email_click`.
- EqualBrowse accessibility widget, deferred.
- JSON-LD: Organization/ProfessionalService, WebSite, WebPage, BreadcrumbList, Service, FAQPage, Person, Article, ContactPage.
- `@astrojs/sitemap`, robots.txt allowing AI search crawlers, `llms.txt`, `llms-full.txt`, Markdown twin of every key page, `<link rel="alternate" type="text/markdown">`.
- `_redirects` from the old WordPress URLs; `_headers` with HSTS, CSP, caching.
- CI: build, llms.txt checks, internal link check. Dependabot (PRs only). CODEOWNERS.
