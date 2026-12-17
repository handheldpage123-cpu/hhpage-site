/** Industry line art from the designer's Concept 03, shared by the home page and the Industries page. */
const frame = (g: string) => `<svg viewBox="0 0 300 165" fill="none" aria-hidden="true"><circle cx="150" cy="82" r="70" fill="#ffffff0b" stroke="#ffffff20"/><circle cx="150" cy="82" r="55" stroke="#ffffff20" stroke-dasharray="3 6"/><g transform="translate(67 0)" stroke="#ffab78" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round">${g}</g><path d="M20 125h45l18-18M280 40h-45l-18 18" stroke="#ffffff35"/><circle cx="20" cy="125" r="4" fill="#ff853d"/><circle cx="280" cy="40" r="4" fill="#ff853d"/></svg>`;
export const industryArt: Record<string, string> = {
  dental: frame('<path d="M83 49C65 33 44 44 44 67c0 19 12 28 16 49 3 15 13 15 17 0l6-20 6 20c4 15 14 15 17 0 4-21 16-30 16-49 0-23-21-34-39-18Z"/><path d="M70 57q13 8 26 0"/>'),
  orthodontic: frame('<path d="M38 60q45-28 90 0v40q-45 28-90 0Z"/><path d="M38 80h90M56 52v56M83 46v68M110 52v56"/><rect x="48" y="72" width="16" height="16" rx="3"/><rect x="75" y="72" width="16" height="16" rx="3"/><rect x="102" y="72" width="16" height="16" rx="3"/>'),
  medical: frame('<rect x="44" y="43" width="78" height="83" rx="12"/><path d="M73 43v-8h20v8M83 60v25M70 72h26M58 103h50M58 113h32"/>'),
};

/** Service line icons (24px grid, stroke = currentColor), shared by the home page and the Services pages. */
const svg = (d: string) => `<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">${d}</svg>`;
export const serviceIcon: Record<string, string> = {
  'website-hosting': svg('<rect x="3.5" y="4" width="17" height="6.5" rx="1.5"/><rect x="3.5" y="13.5" width="17" height="6.5" rx="1.5"/><path d="M7 7.25h.01M7 16.75h.01M11 7.25h6M11 16.75h6"/>'),
  'web-design-development': svg('<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 8.5h18M6 6.25h.01M8.5 6.25h.01M9.5 12.5 7.5 14.5l2 2M14.5 12.5l2 2-2 2"/>'),
  'paid-search': svg('<path d="M3.5 17.5 9.5 11.5l4 4 7-7"/><path d="M15 8.5h5.5V14"/>'),
  'meta-advertising': svg('<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="4.75"/><circle cx="12" cy="12" r="1.2"/>'),
  seo: svg('<circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.5 15.5 5 5"/>'),
  'review-management': svg('<path d="m12 3.5 2.6 5.3 5.9.9-4.25 4.1 1 5.85L12 16.9l-5.25 2.75 1-5.85L3.5 9.7l5.9-.9Z"/>'),
  'media-production': svg('<rect x="3" y="6" width="13" height="12" rx="2"/><path d="m16 10.5 5-3v9l-5-3"/>'),
  'listing-management': svg('<path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11Z"/><circle cx="12" cy="10" r="2.4"/>'),
  'accessible-web-design': svg('<circle cx="12" cy="12" r="9"/><circle cx="12" cy="7.4" r="1.1"/><path d="M7.5 10h9M12 10v4.5M12 14.5l-2.5 4M12 14.5l2.5 4"/>'),
  'social-media': svg('<circle cx="6" cy="12" r="2.6"/><circle cx="17.5" cy="6" r="2.6"/><circle cx="17.5" cy="18" r="2.6"/><path d="m8.3 10.8 6.9-3.6M8.3 13.2l6.9 3.6"/>'),
};
/** Check mark for solution cards. */
export const checkIcon = svg('<path d="m5 12.5 4.5 4.5L19 7.5"/>');
