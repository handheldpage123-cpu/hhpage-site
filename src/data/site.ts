/**
 * Single source of truth for the agency's identity. Every page, every schema
 * block and llms.txt read from here so nothing drifts.
 *
 * Proof points marked `verify` were pulled from the current hhpage.com and
 * need a sign-off before launch (see DECISIONS.md).
 */
export const site = {
  name: 'HH Page',
  shortName: 'HHPage',
  legalName: 'hhpage Inc.',
  url: 'https://hhpage.com',
  tagline: 'We know the work. And we know what works.',
  description:
    'HH Page is a digital marketing and advertising agency for dental, orthodontic, and medical practices. Websites, hosting, SEO, Google and Meta advertising, listings, reputation management, and media production from one team.',
  phone: '+1 (832) 979-7258',
  phoneHref: '+18329797258',
  email: 'support@hhpage.com',
  supportEmail: 'support@hhpage.com',
  serviceArea: 'United States',
  basedIn: 'Houston, TX',
  supportHours: 'Monday to Friday, 8am to 5pm Central',
  founded: 2011, // verify
  // Primary conversion (Q1): booked strategy call.
  primaryCta: { label: 'Book a strategy call', href: '/book/' },
  secondaryCta: { label: 'See our work', href: '/work/' },
  social: {
    // Fill in before launch. Empty entries are skipped in schema sameAs.
    linkedin: '',
    facebook: '',
    instagram: '',
    googleBusiness: '',
  },
  // Shown as the three-column stat bar under the hero on the main pages.
  proof: [
    { value: '100+', label: 'Practices served', verify: false },
    { value: '15 Years', label: 'Digital marketing experience', verify: false },
    { value: 'Nationwide Reach', label: 'Based in Houston, TX', verify: false },
  ],
  // Closing call to action used on every page unless the page sets its own.
  cta: {
    title: 'Big plans for your business? Put us to work.',
    body: "Tell us what you're working toward, what's getting in the way, or what you think your marketing could be doing better. We'll talk through where we can help and what makes sense for your business.",
    label: "Let's Talk",
    href: '/contact/',
  },
  // The three sections of the /services/ index, in order. Each service names its group in frontmatter.
  serviceGroups: [
    { id: 'foundation', eyebrow: 'Digital Foundation', heading: 'Give every visitor a good place to land.', lede: "Build a better online experience with a website that's designed to perform, easy to use, and kept in good shape." },
    { id: 'visibility', eyebrow: 'Visibility & Discovery', heading: 'Be where your next customer is looking.', lede: 'Reach people searching for what you offer, browsing their feeds, or comparing businesses in their area.' },
    { id: 'reputation', eyebrow: 'Reputation & Connection', heading: 'Give people more reasons to choose you.', lede: 'Make the people, experience, and reputation behind your business easier to discover and get to know.' },
  ],
  team: {
    owner: 'Jacob Forbis',
    director: 'Steven Lynch',
    founder: 'Shervin Kalina',
  },
  analytics: {
    ga4: 'G-0GT1QP7FC7',
    gtm: '', // optional; leave blank to load GA4 directly
  },
  equalBrowseScript: 'https://app.equalbrowse.com/panel/js/60d5877ce6/accessibility.js',
  // Menu order set by Steven 2026-12-17. Industries, How we work and Work are left out of the header and footer
  // menus until he finishes those pages; the pages themselves still exist.
  nav: [
    { label: 'About', href: '/about/' },
    { label: 'Services', href: '/services/' },
    { label: 'Blog', href: '/blog/' },
  ],
  footerNav: [
    { label: 'Support', href: '/support/' },
    { label: 'Contact', href: '/contact/' },
    { label: 'Privacy policy', href: '/privacy-policy/' },
  ],
} as const;

export type Site = typeof site;
