// Oddiy chiziqli ikonkalar (tashqi kutubxonasiz)
const base = { width: 24, height: 24, viewBox: "0 0 24 24", fill: "none", stroke: "currentColor",
  strokeWidth: 2, strokeLinecap: "round", strokeLinejoin: "round" };

const make = (paths) => (props) => <svg {...base} {...props}>{paths}</svg>;

export const Icons = {
  vocab: make(<><path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H20v15H6.5A2.5 2.5 0 0 0 4 20.5z" /><path d="M4 20.5A2.5 2.5 0 0 0 6.5 23H20v-5" /><path d="M9 8h7M9 12h5" /></>),
  daily: make(<><path d="M12 3l2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 16.4 6.8 19.1l1-5.8L3.5 9.2l5.9-.9z" /></>),
  practice: make(<><path d="M4 19V5a2 2 0 0 1 2-2h12v18H6a2 2 0 0 1-2-2z" /><path d="M8 7h6M8 11h6" /></>),
  mock: make(<><circle cx="12" cy="13" r="8" /><path d="M12 9v4l2.5 2.5M9 2h6" /></>),
  explore: make(<><circle cx="12" cy="12" r="9" /><path d="M15.5 8.5l-2 5-5 2 2-5z" /></>),
  profile: make(<><circle cx="12" cy="8" r="4" /><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6" /></>),
  shadowing: make(<><path d="M3 12h2l2-6 3 12 3-9 2 6 2-3h4" /></>),
  aiTalk: make(<><path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.4A8 8 0 1 1 21 12z" /><path d="M9 11h.01M12 11h.01M15 11h.01" /></>),
  games: make(<><rect x="2" y="7" width="20" height="11" rx="5" /><path d="M7 11v3M5.5 12.5h3M15 12h.01M18 13.5h.01" /></>),
  speaking: make(<><rect x="9" y="3" width="6" height="11" rx="3" /><path d="M5 11a7 7 0 0 0 14 0M12 18v3" /></>),
  leaderboard: make(<><path d="M8 21V11H4v10M14 21V5h-4v16M20 21v-7h-4v7" /></>),
  shop: make(<><path d="M5 8h14l-1 12H6z" /><path d="M9 8V6a3 3 0 0 1 6 0v2" /></>),
  flame: make(<><path d="M12 22c4 0 7-2.7 7-7 0-4-3-6-4-9-2 2-2 4-2 4s-1-3-4-5c0 4-4 6-4 10 0 4.3 3 7 7 7z" /></>),
  bolt: make(<><path d="M13 2L4 14h7l-1 8 9-12h-7z" /></>),
  close: make(<><path d="M6 6l12 12M18 6L6 18" /></>),
  check: make(<><path d="M5 12.5l4.5 4.5L19 7" /></>),
  lock: make(<><rect x="5" y="11" width="14" height="10" rx="2" /><path d="M8 11V8a4 4 0 0 1 8 0v3" /></>),
  headphones: make(<><path d="M4 15v-3a8 8 0 0 1 16 0v3" /><rect x="3" y="14" width="5" height="7" rx="2" /><rect x="16" y="14" width="5" height="7" rx="2" /></>),
  reading: make(<><path d="M2 5.5C5 4 8.5 4 12 6.5 15.5 4 19 4 22 5.5V19c-3-1.5-6.5-1.5-10 1-3.5-2.5-7-2.5-10-1z" /><path d="M12 6.5V20" /></>),
  pen: make(<><path d="M4 20l4-1 11-11a2.1 2.1 0 0 0-3-3L5 16z" /><path d="M14 7l3 3" /></>),
  calc: make(<><rect x="5" y="3" width="14" height="18" rx="2" /><path d="M8 7h8M8 12h.01M12 12h.01M16 12h.01M8 16h.01M12 16h.01M16 16h.01" /></>),
  speaker: make(<><path d="M4 9v6h4l5 4V5L8 9zM16.5 8.5a5 5 0 0 1 0 7" /></>),
};
