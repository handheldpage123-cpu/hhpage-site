/**
 * Everything llms.txt, llms-full.txt and the per-page Markdown twins need,
 * built from the same content collections and site data as the HTML pages.
 * Nothing here is hand-written, so it cannot drift from the site.
 */
import { getCollection } from 'astro:content';
import { site } from '@/data/site';

export type LlmPage = {
  path: string; // "/services/seo/"
  mdPath: string; // "/services/seo.md"
  title: string;
  summary: string;
  section: 'Core' | 'Services' | 'Industries' | 'Case studies' | 'Optional';
  body: string; // markdown body
  dateModified?: Date;
};

const abs = (p: string) => `${site.url}${p}`;

function staticPages(): LlmPage[] {
  const facts = [
    `**Name:** ${site.name} (${site.shortName}), legal name ${site.legalName}.`,
    `**What we do:** website development, website hosting and management, website accessibility (EqualBrowse), SEO and content marketing, business listing management, Google advertising (Google Ads and Local Services Ads), Meta advertising, reputation management, organic social media management (on request), and video production and photography (produced by our parent company, The Customer Story).`,
    `**Who we serve:** primarily dental, orthodontic and medical practices across the United States, plus businesses outside healthcare when the fit is right. Based in Houston, Texas.`,
    `**Experience:** 15 years of digital marketing experience; 100+ practices served.`,
    `**How we price:** website projects have a fixed quote upfront; ongoing services have a set monthly fee and run month to month. Clients own their website, domain, advertising accounts and data.`,
    `**Contact:** ${site.phone}, ${site.email}. Support ${site.supportHours}. Book a call: ${abs('/book/')}.`,
  ].join('\n');

  return [
    { path: '/', mdPath: '/index.md', title: site.name, summary: site.tagline, section: 'Core', body: `${site.description}\n\n## Facts\n\n${facts}` },
    { path: '/how-we-work/', mdPath: '/how-we-work.md', title: 'How we work', summary: 'We do our homework, put the plan in writing, and get on with the work.', section: 'Core', body: `1. Understanding: we review your website, search visibility, advertising and competitors.\n2. Planning: a written plan that prioritizes the work, explains each recommendation and lays out the cost.\n3. Working: our team handles the technical work and brings you in when your input or approval matters.\n4. Learning: monthly reports connect rankings, tracked inquiries and advertising costs with the work behind them.\n\nYour website, domain, advertising accounts and data stay yours.` },
    { path: '/about/', mdPath: '/about.md', title: 'About HH Page', summary: 'A small team with 15 years of digital marketing experience and 100+ practices served.', section: 'Core', body: `Team: ${site.team.owner} (Owner), ${site.team.director} (Director of Operations), ${site.team.founder} (Founder and Advisor).` },
    { path: '/contact/', mdPath: '/contact.md', title: 'Contact HH Page', summary: 'Send a message, call the office, or reach client support.', section: 'Core', body: `Phone: ${site.phone}\nClient support: ${site.supportEmail}\nLocation: Houston, TX, serving businesses nationwide.\nBook a call: ${abs('/book/')}` },
    { path: '/book/', mdPath: '/book.md', title: 'Book a strategy call', summary: 'A complimentary strategy call about your goals, your current marketing and your next steps.', section: 'Core', body: `Book at ${abs('/book/')} or call ${site.phone}.` },
    { path: '/support/', mdPath: '/support.md', title: 'Client support', summary: 'Existing clients submit website and account support requests here.', section: 'Optional', body: `Support form at ${abs('/support/')}. Urgent: ${site.phone} or ${site.supportEmail}.` },
    { path: '/privacy-policy/', mdPath: '/privacy-policy.md', title: 'Privacy policy', summary: 'How hhpage.com handles submitted information and analytics.', section: 'Optional', body: `See ${abs('/privacy-policy/')}.` },
  ];
}

export async function allLlmPages(): Promise<LlmPage[]> {
  const services = (await getCollection('services', ({ data }) => !data.draft)).sort((a, b) => a.data.order - b.data.order);
  const industries = (await getCollection('industries', ({ data }) => !data.draft)).sort((a, b) => a.data.order - b.data.order);
  const studies = await getCollection('caseStudies', ({ data }) => !data.draft);
  const posts = (await getCollection('posts', ({ data }) => !data.draft)).sort((a, b) => b.data.datePublished.getTime() - a.data.datePublished.getTime());

  const pages: LlmPage[] = [...staticPages()];
  pages.push({ path: '/services/', mdPath: '/services/index.md', title: 'Digital Marketing Services', summary: 'All services, grouped, with a one-line description each.', section: 'Services', body: site.serviceGroups.map((g) => `## ${g.eyebrow}\n\n${services.filter((s) => s.data.group === g.id).map((s) => `- [${s.data.indexName}](${abs(`/services/${s.id}/`)}): ${s.data.indexBlurb}`).join('\n')}`).join('\n\n') });
  for (const s of services) {
    const d = s.data;
    const faqs = d.faqs.map((f) => `### ${f.q}\n\n${f.a}`).join('\n\n');
    const list = (items: { title: string; body: string }[]) => items.map((i) => `### ${i.title}\n\n${i.body}`).join('\n\n');
    pages.push({
      path: `/services/${s.id}/`, mdPath: `/services/${s.id}.md`, title: d.title, summary: d.summary, section: 'Services', dateModified: d.dateModified,
      body: `${d.lede}\n\n## ${d.intro.heading}\n\n${d.intro.body.join('\n\n')}\n\n## ${d.solutions.heading}\n\n${list(d.solutions.items)}\n\n## ${d.process.heading}\n\n${d.process.steps.map((x, i) => `${i + 1}. **${x.title}.** ${x.body}`).join('\n')}\n\n## ${d.advantage.heading}\n\n${d.advantage.body.join('\n\n')}${faqs ? `\n\n## Frequently Asked Questions\n\n${faqs}` : ''}`,
    });
  }
  pages.push({ path: '/industries/', mdPath: '/industries/index.md', title: 'Industries', summary: 'Specialties we serve with a playbook for each.', section: 'Industries', body: industries.map((i) => `- [${i.data.shortName}](${abs(`/industries/${i.id}/`)}): ${i.data.summary}`).join('\n') });
  for (const i of industries) {
    const faqs = i.data.faqs.map((f) => `### ${f.q}\n\n${f.a}`).join('\n\n');
    pages.push({
      path: `/industries/${i.id}/`, mdPath: `/industries/${i.id}.md`, title: i.data.title, summary: i.data.summary, section: 'Industries', dateModified: i.data.dateModified,
      body: `${i.data.description}\n\n## Common problems\n\n${i.data.painPoints.map((p) => `- ${p}`).join('\n')}\n\n${i.body ?? ''}\n\n## Recommended services\n\n${i.data.recommendedServices.map((slug) => `- ${abs(`/services/${slug}/`)}`).join('\n')}${faqs ? `\n\n## FAQ\n\n${faqs}` : ''}`,
    });
  }
  pages.push({ path: '/work/', mdPath: '/work/index.md', title: 'Our work', summary: 'Case studies with before-and-after numbers.', section: 'Case studies', body: studies.length ? studies.map((c) => `- [${c.data.title}](${abs(`/work/${c.id}/`)}): ${c.data.summary}`).join('\n') : 'Case studies are being written up.' });
  for (const c of studies) {
    pages.push({ path: `/work/${c.id}/`, mdPath: `/work/${c.id}.md`, title: c.data.title, summary: c.data.summary, section: 'Case studies', dateModified: c.data.dateModified, body: `${c.data.description}\n\n## Results\n\n${c.data.results.map((r) => `- ${r.metric}: ${r.before} → ${r.after}${r.period ? ` (${r.period})` : ''}`).join('\n')}\n\n${c.body ?? ''}${c.data.faqs.length ? `\n\n## Common Questions\n\n${c.data.faqs.map((f) => `### ${f.q}\n\n${f.a}`).join('\n\n')}` : ''}` });
  }
  pages.push({ path: '/blog/', mdPath: '/blog/index.md', title: 'Blog', summary: 'Plain-language notes on practice marketing.', section: 'Optional', body: posts.map((p) => `- [${p.data.title}](${abs(`/blog/${p.id}/`)}): ${p.data.summary}`).join('\n') || 'No posts yet.' });
  for (const p of posts) {
    pages.push({ path: `/blog/${p.id}/`, mdPath: `/blog/${p.id}.md`, title: p.data.title, summary: p.data.summary, section: 'Optional', dateModified: p.data.dateModified, body: `${p.data.description}\n\n${p.body ?? ''}` });
  }
  return pages;
}

export function renderPageMarkdown(p: LlmPage): string {
  const meta = [`Canonical: ${abs(p.path)}`, p.dateModified ? `Last updated: ${p.dateModified.toISOString().slice(0, 10)}` : null].filter(Boolean).join('  \n');
  return `# ${p.title}\n\n> ${p.summary}\n\n${meta}\n\n${p.body.trim()}\n`;
}

export function renderLlmsTxt(pages: LlmPage[]): string {
  const sections: LlmPage['section'][] = ['Core', 'Services', 'Industries', 'Case studies', 'Optional'];
  const out: string[] = [];
  out.push(`# ${site.name}`);
  out.push('');
  out.push(`> ${site.description}`);
  out.push('');
  out.push(`HH Page (Hand Held Page, also known as HHPage), based in Houston, Texas, is a digital marketing and advertising agency serving dental, orthodontic and medical practices across the United States: website development, hosting and accessibility, SEO and content marketing, listing management, Google and Meta advertising, reputation management, social media, and video production and photography. Website projects are quoted upfront; ongoing services are month to month; clients own their website, accounts and data. Contact: ${site.phone}, ${site.email}. Full text of every page: ${abs('/llms-full.txt')}.`);
  out.push('');
  for (const sec of sections) {
    const list = pages.filter((p) => p.section === sec);
    if (!list.length) continue;
    out.push(`## ${sec}`);
    out.push('');
    for (const p of list) out.push(`- [${p.title}](${abs(p.mdPath)}): ${p.summary}`);
    out.push('');
  }
  return out.join('\n');
}

export function renderLlmsFull(pages: LlmPage[]): string {
  const head = `# ${site.name}: full site text\n\n> ${site.description}\n\nGenerated at build from the same content as ${site.url}. Index: ${abs('/llms.txt')}.\n\n---\n\n`;
  return head + pages.map((p) => renderPageMarkdown(p)).join('\n---\n\n');
}
