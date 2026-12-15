// Daily English bo'limlari uchun manzara: osmon, bulutlar, tepaliklar, daraxtlar. Rang bo'limga qarab o'zgaradi.
const THEMES = [
  { sky: ["#E9F9D8", "#CFF2B0"], hills: ["#A8E27A", "#7ACB3F", "#58A700"], tree: "#3F8A00", accent: "#FFD84D" },   // yashil vodiy
  { sky: ["#E1F5FF", "#BDE8FF"], hills: ["#8FD3F7", "#4FB8EE", "#1C8ED0"], tree: "#1475AD", accent: "#FFFFFF" },   // dengiz bo'yi
  { sky: ["#F6EBFF", "#E6CCFF"], hills: ["#D5A6FF", "#B57CF0", "#9257D6"], tree: "#6F3BB0", accent: "#FFE5F6" },   // binafsha kech
  { sky: ["#FFF2DE", "#FFDDB0"], hills: ["#FFC27A", "#FFA23F", "#E57F0F"], tree: "#B85F00", accent: "#FFF6CC" },   // kuzgi
  { sky: ["#FFE9E9", "#FFCACA"], hills: ["#FF9E9E", "#FF7171", "#E04848"], tree: "#B52E2E", accent: "#FFF1D6" },   // shafaq
  { sky: ["#E5EEFF", "#C6D8FF"], hills: ["#9DB8F5", "#6E93E8", "#3E68C9"], tree: "#2B4FA3", accent: "#FFFFFF" },   // tog'lar
  { sky: ["#DFFBF4", "#B5F2E3"], hills: ["#7FE3C9", "#38CFA8", "#00A57D"], tree: "#00805F", accent: "#FFF9D6" },   // yalpiz
  { sky: ["#FFF8D6", "#FFEC99"], hills: ["#FFDD66", "#F5C400", "#D9A600"], tree: "#A57E00", accent: "#FFFFFF" },   // quyoshli
];

function Cloud({ x, y, s = 1, d = 60, flip }) {
  return (
    <svg className="sc-cloud" style={{ left: `${x}%`, top: y, width: 150 * s, animationDuration: `${d}s`, transform: flip ? "scaleX(-1)" : undefined }}
         viewBox="0 0 150 70" aria-hidden="true">
      <path d="M28 62h92a24 24 0 0 0 2-48 32 32 0 0 0-60-6 22 22 0 0 0-34 18A20 20 0 0 0 28 62z" fill="#fff" />
    </svg>
  );
}

function Tree({ x, bottom, s = 1, color }) {
  return (
    <svg className="sc-tree" style={{ left: `${x}%`, bottom, width: 46 * s }} viewBox="0 0 46 70" aria-hidden="true">
      <rect x="20" y="40" width="6" height="28" rx="3" fill="#8A5A2B" />
      <circle cx="23" cy="26" r="20" fill={color} />
      <circle cx="16" cy="20" r="7" fill="#fff" opacity=".15" />
    </svg>
  );
}

export default function Scenery({ index = 0 }) {
  const t = THEMES[index % THEMES.length];
  const flip = index % 2 === 1;
  return (
    <div className="sc" aria-hidden="true" style={{ background: `linear-gradient(180deg, ${t.sky[0]} 0%, ${t.sky[1]} 100%)` }}>
      <svg className="sc-sun" viewBox="0 0 100 100" style={{ [flip ? "left" : "right"]: "8%" }}>
        <circle cx="50" cy="50" r="44" fill={t.accent} opacity=".55" />
        <circle cx="50" cy="50" r="30" fill={t.accent} />
      </svg>
      <Cloud x={flip ? 70 : 6} y={60} s={1.1} d={80} />
      <Cloud x={flip ? 12 : 64} y={200} s={0.8} d={95} flip />
      <Cloud x={flip ? 80 : 18} y={380} s={0.65} d={110} />
      <div className="sc-sparkles">
        {[[12, 30], [88, 22], [30, 48], [72, 40], [8, 62], [93, 58]].map(([x, y], i) => (
          <span key={i} style={{ left: `${x}%`, top: `${y}%`, animationDelay: `${i * 0.7}s` }} />
        ))}
      </div>
      <svg className="sc-hills" viewBox="0 0 1200 320" preserveAspectRatio="none" style={{ transform: flip ? "scaleX(-1)" : undefined }}>
        <path d="M0 150 C180 60 330 70 470 140 S780 230 930 120 S1130 70 1200 100 V320 H0Z" fill={t.hills[0]} />
        <path d="M0 220 C140 160 300 170 430 215 S700 270 860 200 S1100 150 1200 190 V320 H0Z" fill={t.hills[1]} />
        <path d="M0 280 C200 245 360 250 560 285 S900 300 1200 260 V320 H0Z" fill={t.hills[2]} />
      </svg>
      <Tree x={flip ? 84 : 6} bottom={150} s={1.2} color={t.tree} />
      <Tree x={flip ? 90 : 11} bottom={120} s={0.85} color={t.tree} />
      <Tree x={flip ? 8 : 86} bottom={95} s={1} color={t.tree} />
      <svg className="sc-side left" viewBox="0 0 200 600" preserveAspectRatio="none"><path d="M0 0 C120 120 40 260 110 380 S60 540 0 600Z" fill={t.hills[0]} opacity=".35" /></svg>
      <svg className="sc-side right" viewBox="0 0 200 600" preserveAspectRatio="none"><path d="M200 60 C90 160 170 300 100 420 S150 560 200 600Z" fill={t.hills[0]} opacity=".35" /></svg>
    </div>
  );
}
