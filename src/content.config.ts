import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

/**
 * Required frontmatter for every page-producing entry. These fields feed
 * <title>, meta description, schema, llms.txt and the content plan sheet.
 */
const page = {
  title: z.string(),
  metaTitle: z.string().max(60).optional(),
  description: z.string().min(70).max(160), // meta description
  summary: z.string().max(200), // one sentence for llms.txt
  primaryKeyword: z.string(),
  targetQuestions: z.array(z.string()).default([]),
  primaryCta: z.enum(['book', 'contact', 'support']).default('book'),
  datePublished: z.coerce.date(),
  dateModified: z.coerce.date(),
  refreshCadence: z.enum(['quarterly', 'semiannual', 'annual']).default('quarterly'),
  ogImage: z.string().optional(),
  draft: z.boolean().default(false),
  order: z.number().default(100),
};

/** Shared shape of a titled section on a service page: small label above the heading, then the heading. */
const section = z.object({ eyebrow: z.string(), heading: z.string() });
const titled = z.object({ title: z.string(), body: z.string() });

/**
 * Service pages are fully structured (no Markdown body) so every page follows the
 * same outline: hero, intro, solutions, process, advantage, FAQ, closing call to action.
 */
const services = defineCollection({
  loader: glob({ pattern: '**/*.{md,mdx}', base: './src/content/services' }),
  schema: z.object({
    ...page,
    shortName: z.string(), // footer, breadcrumbs, home page card
    homeName: z.string().optional(), // home page card name when it differs from shortName
    indexName: z.string(), // name on the /services/ index
    linkLabel: z.string(), // "About SEO" link text on the /services/ index
    group: z.enum(['foundation', 'visibility', 'reputation']), // section of the /services/ index (see site.serviceGroups)
    availability: z.string().optional(), // e.g. "Available upon request"
    lede: z.string(), // line under the H1
    indexBlurb: z.string(), // paragraph on the /services/ index
    homeOrder: z.number().optional(), // position on the home page; featured services only
    icon: z.string().default('spark'),
    featured: z.boolean().default(true), // false = page exists but is not on the home page
    intro: section.extend({ body: z.array(z.string()).min(1) }),
    solutions: section.extend({ items: z.array(titled).min(1) }),
    process: section.extend({ steps: z.array(titled).min(1) }),
    advantage: section.extend({ body: z.array(z.string()).min(1) }),
    video: z.object({ heading: z.string(), caption: z.string(), url: z.string().default('') }).optional(), // url = embed URL; empty shows a placeholder
    faqs: z.array(z.object({ q: z.string(), a: z.string() })).default([]),
    cta: z.object({ title: z.string(), body: z.string() }),
    schemaType: z.literal('Service').default('Service'),
  }),
});

const industries = defineCollection({
  loader: glob({ pattern: '**/*.{md,mdx}', base: './src/content/industries' }),
  schema: z.object({
    ...page,
    shortName: z.string(),
    painPoints: z.array(z.string()).min(3),
    recommendedServices: z.array(z.string()).min(2), // service slugs
    faqs: z.array(z.object({ q: z.string(), a: z.string() })).default([]),
  }),
});

const caseStudies = defineCollection({
  loader: glob({ pattern: '**/*.{md,mdx}', base: './src/content/case-studies' }),
  schema: z.object({
    ...page,
    client: z.string(),
    industry: z.string(), // industry slug
    services: z.array(z.string()), // service slugs
    website: z.string().url().optional(),
    results: z.array(z.object({ metric: z.string(), before: z.string(), after: z.string(), period: z.string().optional() })).min(1),
    quote: z.object({ text: z.string(), name: z.string(), role: z.string() }).optional(),
    placeholder: z.boolean().default(false),
    /** Home-page Client Results copy; falls back to the featured takeaway's headline and blurb. */
    home: z.object({ headline: z.string(), blurb: z.string() }).optional(),
    /** Fields below drive the full case-study layout and the home-page results section. */
    location: z.string().optional(), // "Leawood & Prairie Village, KS"
    launched: z.string().optional(), // "February 27, 2026" — when we launched the site, if we built it
    screenshot: z.string().optional(), // /images/work/<slug>-home.jpg
    logo: z.string().optional(), // /images/work/<slug>-logo.png (transparent PNG; shown on a white tile)
    takeaways: z
      .array(
        z.object({
          key: z.string(), // stable id, e.g. "organic-traffic"
          eyebrow: z.string(), // "Organic traffic"
          headline: z.string(), // "80 → 731 monthly organic visits"
          blurb: z.string(),
          viz: z.string(), // "<client>/<file>.svg" under src/assets/viz
          featured: z.boolean().default(false), // the one shown on the home page
        }),
      )
      .default([]),
    sources: z.array(z.string()).default([]), // "Semrush, Nov 2026", "Google Analytics, Oct 2026"
    art: z.string().optional(), // /images/work/art/<slug>.webp — decorative illustration beside the hero title (ChatGPT image generation; originals in design/art)
    /** Three or four headline results shown in a bar under the hero. */
    highlights: z.array(z.object({ value: z.string(), label: z.string() })).max(4).default([]),
    /** Questions shown as an accordion near the end of the page (also FAQPage schema). */
    faqs: z.array(z.object({ q: z.string(), a: z.string() })).default([]),
    sourcesNote: z.string().optional(), // replaces the default note after the sources list when the figures come from elsewhere
  }),
});

const team = defineCollection({
  loader: glob({ pattern: '**/*.{md,mdx}', base: './src/content/team' }),
  schema: z.object({
    name: z.string(),
    role: z.string(),
    bio: z.string(),
    headshot: z.string().optional(),
    linkedin: z.string().url().optional(),
    author: z.boolean().default(false), // may be credited on blog posts
    order: z.number().default(100),
  }),
});

const faqs = defineCollection({
  loader: glob({ pattern: '**/*.{md,mdx}', base: './src/content/faqs' }),
  schema: z.object({
    question: z.string(),
    answer: z.string(),
    topic: z.enum(['pricing', 'process', 'websites', 'seo', 'ads', 'general']).default('general'),
    order: z.number().default(100),
  }),
});

const posts = defineCollection({
  loader: glob({ pattern: '**/*.{md,mdx}', base: './src/content/posts' }),
  schema: z.object({
    ...page,
    author: z.string(), // team slug
    tags: z.array(z.string()).default([]),
  }),
});

export const collections = { services, industries, caseStudies, team, faqs, posts };
