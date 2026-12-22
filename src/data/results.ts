/**
 * Client Results: one headline result per client (Steven, 2026-12-10). Shared by the home page (metric rings)
 * and the Work page (case-study cards) so the two never disagree.
 * Three different kinds of win (Steven, 2026-12-22): Hoffman traffic growth, Apex a dated Google Maps ranking, Mindful search visibility.
 * Apex: always name Google Maps and the search, never a bare "#1 on Google". Mindful: a visibility claim; never word it as traffic.
 */
export const clientResults = [
  {
    id: 'hoffman-orthodontics', client: 'Hoffman Orthodontics', metric: '9x', share: 0,
    headline: '9x organic traffic in 12 months',
    source: 'Source: Semrush, September 2025 to September 2026',
    sentence: 'Estimated monthly organic visits grew from 80 to 731 between September 2025 and September 2026.',
  },
  {
    id: 'apex-pulmonary', client: 'Apex Pulmonary Consultants', metric: '#1', share: 0,
    headline: 'From a brand-new practice to #1 on Google Maps in three months',
    source: 'Source: Google search results for "pulmonologist flower mound," 2026',
    sentence: 'Apex opened in February 2026 with no website. By June it held the #1 Google Maps result for its top local search, and by September its new site ranked #1 in the organic results too.',
  },
  {
    id: 'mindful-pediatric-dentistry', client: 'Mindful Pediatric Dentistry & Orthodontics', metric: '47x', share: 0,
    headline: '47x more appearances in Google search in a year',
    source: 'Source: Google Search Console, November 2025 and November 2026',
    sentence: 'Google showed the practice in search results 16,721 times in November 2026, up from 353 a year earlier.',
  },
];
