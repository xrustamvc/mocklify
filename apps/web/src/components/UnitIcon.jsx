// Bo'lim sarlavhasining o'ng tomonidagi kichik tekis rasm. Asosiy rang --uc dan olinadi.
const ICONS = [
  // 0: suhbat pufakchalari
  <g key="0"><rect x="4" y="8" width="38" height="26" rx="8" fill="var(--uc)" /><path d="M12 34l-2 9 10-9z" fill="var(--uc)" />
    <rect x="26" y="20" width="34" height="24" rx="8" fill="#fff" stroke="var(--uc)" strokeWidth="3" /><path d="M52 44l3 8-11-8z" fill="#fff" stroke="var(--uc)" strokeWidth="3" strokeLinejoin="round" />
    <circle cx="36" cy="32" r="2.5" fill="var(--uc)" /><circle cx="43" cy="32" r="2.5" fill="var(--uc)" /><circle cx="50" cy="32" r="2.5" fill="var(--uc)" /></g>,
  // 1: uy
  <g key="1"><path d="M8 28L32 8l24 20" fill="none" stroke="var(--uc)" strokeWidth="5" strokeLinecap="round" strokeLinejoin="round" />
    <path d="M14 25h36v27H14z" fill="var(--uc)" /><rect x="27" y="35" width="10" height="17" rx="2" fill="#fff" /><rect x="18" y="31" width="7" height="7" rx="1.5" fill="#fff" /><rect x="40" y="31" width="7" height="7" rx="1.5" fill="#fff" /></g>,
  // 2: piyola
  <g key="2"><path d="M10 22h36v14a14 14 0 0 1-14 14h-8a14 14 0 0 1-14-14z" fill="var(--uc)" /><path d="M46 26h4a7 7 0 0 1 0 14h-5" fill="none" stroke="var(--uc)" strokeWidth="4" />
    <path d="M20 8c-3 4 3 6 0 10M30 6c-3 4 3 6 0 10M40 8c-3 4 3 6 0 10" fill="none" stroke="var(--uc)" strokeWidth="3" strokeLinecap="round" opacity=".55" /><rect x="6" y="52" width="46" height="4" rx="2" fill="var(--uc)" opacity=".4" /></g>,
  // 3: avtobus
  <g key="3"><rect x="6" y="8" width="52" height="38" rx="7" fill="var(--uc)" />
    {[11, 23, 35, 47].map((x) => <rect key={x} x={x} y="13" width="8" height="8" rx="2" fill="#fff" opacity=".9" />)}
    {[11, 23, 35, 47].map((x) => <rect key={x} x={x} y="26" width="8" height="8" rx="2" fill="#fff" opacity=".9" />)}
    <circle cx="17" cy="47" r="5" fill="#2B2E36" /><circle cx="47" cy="47" r="5" fill="#2B2E36" /></g>,
  // 4: samolyot
  <g key="4"><path d="M6 34l50-22c4-2 7 3 3 5L36 32l-6 18-6-2 2-14-12 4-4 6-5-2z" fill="var(--uc)" /><path d="M8 52h48" stroke="var(--uc)" strokeWidth="3" strokeLinecap="round" strokeDasharray="2 7" opacity=".5" /></g>,
  // 5: ochiq kitob
  <g key="5"><path d="M32 16c-8-6-18-7-26-5v36c8-2 18-1 26 5z" fill="var(--uc)" /><path d="M32 16c8-6 18-7 26-5v36c-8-2-18-1-26 5z" fill="var(--uc)" opacity=".7" />
    <path d="M12 20c5-1 10 0 14 2M12 27c5-1 10 0 14 2M12 34c5-1 10 0 14 2" stroke="#fff" strokeWidth="2" strokeLinecap="round" opacity=".8" /></g>,
  // 6: xarid sumkasi
  <g key="6"><path d="M12 20h40l-3 32H15z" fill="var(--uc)" /><path d="M23 26v-8a9 9 0 0 1 18 0v8" fill="none" stroke="var(--uc)" strokeWidth="4" strokeLinecap="round" />
    <circle cx="23" cy="27" r="2.5" fill="#fff" /><circle cx="41" cy="27" r="2.5" fill="#fff" /></g>,
  // 7: globus
  <g key="7"><circle cx="32" cy="30" r="22" fill="var(--uc)" /><ellipse cx="32" cy="30" rx="10" ry="22" fill="none" stroke="#fff" strokeWidth="2.5" opacity=".8" />
    <path d="M10 30h44M14 19h36M14 41h36" stroke="#fff" strokeWidth="2.5" opacity=".8" /></g>,
];

export default function UnitIcon({ index = 0, className = "" }) {
  return (
    <svg className={className} viewBox="0 0 64 58" width="64" height="58" aria-hidden="true">
      {ICONS[index % ICONS.length]}
    </svg>
  );
}
