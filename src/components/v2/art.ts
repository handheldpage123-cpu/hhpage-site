/** Industry line art from the designer's Concept 03, shared by the home page and the Industries page. */
const frame = (g: string) => `<svg viewBox="0 0 300 165" fill="none" aria-hidden="true"><circle cx="150" cy="82" r="70" fill="#ffffff0b" stroke="#ffffff20"/><circle cx="150" cy="82" r="55" stroke="#ffffff20" stroke-dasharray="3 6"/><g transform="translate(67 0)" stroke="#ffab78" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round">${g}</g><path d="M20 125h45l18-18M280 40h-45l-18 18" stroke="#ffffff35"/><circle cx="20" cy="125" r="4" fill="#ff853d"/><circle cx="280" cy="40" r="4" fill="#ff853d"/></svg>`;
export const industryArt: Record<string, string> = {
  dental: frame('<path d="M83 49C65 33 44 44 44 67c0 19 12 28 16 49 3 15 13 15 17 0l6-20 6 20c4 15 14 15 17 0 4-21 16-30 16-49 0-23-21-34-39-18Z"/><path d="M70 57q13 8 26 0"/>'),
  orthodontic: frame('<path d="M38 60q45-28 90 0v40q-45 28-90 0Z"/><path d="M38 80h90M56 52v56M83 46v68M110 52v56"/><rect x="48" y="72" width="16" height="16" rx="3"/><rect x="75" y="72" width="16" height="16" rx="3"/><rect x="102" y="72" width="16" height="16" rx="3"/>'),
  medical: frame('<rect x="44" y="43" width="78" height="83" rx="12"/><path d="M73 43v-8h20v8M83 60v25M70 72h26M58 103h50M58 113h32"/>'),
};
