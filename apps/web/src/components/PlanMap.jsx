import { useId } from "react";

// Imtihon uslubidagi xarita/plan: qora-oq chiziqli chizma, yo'llar, suv, daraxtlar, kompas, harfli joylar.
// CEFR listening xaritalari, IELTS listening "map labelling" va Writing Task 1 planlari shu yerda chiziladi.
//
// spec: { w, h,
//   roads:  [{ x, y, w, h, name? }]               — ko'cha/yo'lak (to'g'ri to'rtburchak)
//   paths:  [{ pts: [[x,y],...] }]                 — so'qmoq (uzuq chiziq)
//   areas:  [{ label, x, y, w, h, kind? }]         — bino, suv, bog', avtoturargoh...
//   blanks: [{ id: "A", x, y, w?, h? }]            — javob uchun bo'sh joy (harf yoki raqam)
//   you:    [x, y]                                  — "You are here"
//   north:  true                                    — kompas }

const KINDS = [
  [/car park|parking|taxi rank|bus park/i, "parking"],
  [/park|garden|woods?|forest|orchard|green/i, "park"],
  [/lake|pond|river|sea|fountain|pool|water|canal/i, "water"],
  [/field|farmland|meadow|pitch|playing|sports ground/i, "field"],
  [/beach|sand/i, "beach"],
  [/hill|mountain/i, "hill"],
  [/square|courtyard|plaza|yard/i, "plaza"],
  [/runway|platform|track|rail/i, "runway"],
  [/entrance|gate|reception|bus stop|exit/i, "entry"],
];
export const kindOf = (label, kind) => kind || (KINDS.find(([re]) => re.test(label || "")) || [0, "building"])[1];

// deterministik "tasodifiy" — har chizishda bir xil daraxtlar
function rng(seed) {
  let s = 0; for (const ch of String(seed)) s = (s * 31 + ch.charCodeAt(0)) >>> 0;
  return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296);
}

function Trees({ a, n, r }) {
  const R = rng(a.label + a.x + a.y);
  const out = [];
  for (let i = 0; i < n; i++) {
    const cx = a.x + r + R() * (a.w - 2 * r), cy = a.y + r + R() * (a.h - 2 * r);
    out.push(<g key={i}><circle cx={cx} cy={cy} r={r * (0.75 + R() * 0.5)} className="pm-tree" /><circle cx={cx - r * 0.25} cy={cy - r * 0.25} r={r * 0.28} className="pm-tree-hl" /></g>);
  }
  return out;
}

function Label({ x, y, text, size, w }) {
  // uzun nomni ikki qatorga bo'lamiz
  const words = String(text).split(" ");
  const maxCh = Math.max(6, Math.floor((w || 200) / (size * 0.56)));
  const lines = [];
  words.forEach((wd) => { const last = lines[lines.length - 1]; if (last && (last + " " + wd).length <= maxCh) lines[lines.length - 1] = last + " " + wd; else lines.push(wd); });
  const lh = size * 1.12, y0 = y - ((lines.length - 1) * lh) / 2 + size * 0.36;
  return (
    <text className="pm-label" fontSize={size} textAnchor="middle">
      {lines.map((l, i) => <tspan key={i} x={x} y={y0 + i * lh}>{l}</tspan>)}
    </text>
  );
}

function Area({ a, fs, ids }) {
  const k = kindOf(a.label, a.kind);
  const cx = a.x + a.w / 2, cy = a.y + a.h / 2;
  const small = Math.min(a.w, a.h);
  const label = a.label && <Label x={cx} y={cy} text={a.label} size={Math.min(fs, Math.max(fs * 0.7, small / 3.2))} w={a.w - 6} />;
  if (k === "water") return (
    <g>
      <rect x={a.x} y={a.y} width={a.w} height={a.h} rx={Math.min(a.w, a.h) * 0.35} className="pm-water" fill={`url(#${ids.water})`} />
      {a.label && <g className="pm-onwater">{label}</g>}
    </g>
  );
  if (k === "park") {
    const r = Math.max(5, Math.min(11, small / 6));
    const n = Math.round((a.w * a.h) / (r * r * 14));
    return (
      <g>
        <rect x={a.x} y={a.y} width={a.w} height={a.h} rx="6" className="pm-park" />
        <Trees a={a} n={Math.min(28, Math.max(4, n))} r={r} />
        {a.label && <g className="pm-halo">{label}</g>}
      </g>
    );
  }
  if (k === "field") return (
    <g>
      <rect x={a.x} y={a.y} width={a.w} height={a.h} rx="3" className="pm-field" fill={`url(#${ids.grass})`} />
      {/pitch|sports|playing/i.test(a.label) && <>
        <line x1={cx} y1={a.y + 6} x2={cx} y2={a.y + a.h - 6} className="pm-pitch" />
        <circle cx={cx} cy={cy} r={small / 6} className="pm-pitch" />
        <rect x={a.x + 6} y={a.y + 6} width={a.w - 12} height={a.h - 12} className="pm-pitch" />
      </>}
      <g className="pm-halo">{label}</g>
    </g>
  );
  if (k === "beach") return <g><rect x={a.x} y={a.y} width={a.w} height={a.h} className="pm-beach" fill={`url(#${ids.sand})`} /><g className="pm-halo">{label}</g></g>;
  if (k === "hill") return (
    <g>
      {[1, 0.72, 0.44].map((f, i) => <ellipse key={i} cx={cx} cy={cy} rx={(a.w / 2) * f} ry={(a.h / 2) * f} className="pm-contour" />)}
      <g className="pm-halo">{label}</g>
    </g>
  );
  if (k === "plaza") return <g><rect x={a.x} y={a.y} width={a.w} height={a.h} className="pm-plaza" fill={`url(#${ids.pave})`} /><g className="pm-halo">{label}</g></g>;
  if (k === "parking") return (
    <g>
      <rect x={a.x} y={a.y} width={a.w} height={a.h} className="pm-parking" />
      {Array.from({ length: Math.max(2, Math.floor(a.w / 16)) }, (_, i) => {
        const x = a.x + 8 + i * 16; return x < a.x + a.w - 6 ? <line key={i} x1={x} y1={a.y + 2} x2={x} y2={a.y + Math.min(14, a.h / 3)} className="pm-bay" /> : null;
      })}
      <circle cx={a.x + a.w - 13} cy={a.y + a.h - 13} r="9" className="pm-pbadge" />
      <text x={a.x + a.w - 13} y={a.y + a.h - 9} textAnchor="middle" className="pm-p">P</text>
      {label}
    </g>
  );
  if (k === "runway") return (
    <g>
      <rect x={a.x} y={a.y} width={a.w} height={a.h} className="pm-runway" />
      {a.w > a.h
        ? <line x1={a.x + 8} y1={cy} x2={a.x + a.w - 8} y2={cy} className="pm-runway-dash" />
        : <line x1={cx} y1={a.y + 8} x2={cx} y2={a.y + a.h - 8} className="pm-runway-dash" />}
      <g className="pm-onrun">{label}</g>
    </g>
  );
  if (k === "entry") return (
    <g>
      <rect x={a.x} y={a.y} width={a.w} height={a.h} rx="3" className="pm-entry" />
      {label}
    </g>
  );
  return (
    <g>
      <rect x={a.x + 3} y={a.y + 3} width={a.w} height={a.h} className="pm-shadow" />
      <rect x={a.x} y={a.y} width={a.w} height={a.h} className="pm-bld" />
      {label}
    </g>
  );
}

function Compass({ x, y, s }) {
  return (
    <g className="pm-compass" transform={`translate(${x} ${y})`}>
      <circle r={s} className="pm-c-ring" />
      <path d={`M0 ${-s * 0.85} L${s * 0.32} ${s * 0.35} L0 ${s * 0.12} L${-s * 0.32} ${s * 0.35}Z`} className="pm-c-needle" />
      <text y={-s * 1.18} textAnchor="middle" className="pm-c-n" fontSize={s * 0.85}>N</text>
    </g>
  );
}

export default function PlanMap({ spec, title, className = "" }) {
  const uid = useId().replace(/:/g, "");
  const ids = { water: `w${uid}`, grass: `g${uid}`, sand: `s${uid}`, pave: `p${uid}` };
  const { w = 600, h = 420 } = spec;
  const fs = spec.fs || Math.max(12, Math.round((w / 600) * 13));
  const roads = spec.roads || [];
  return (
    <svg className={`pm ${className}`} viewBox={`-4 -4 ${w + 8} ${h + 8}`} role="img" aria-label={title || "Map"}>
      <defs>
        <pattern id={ids.water} width="22" height="12" patternUnits="userSpaceOnUse">
          <rect width="22" height="12" className="pm-water-bg" />
          <path d="M1 7 q5 -4 10 0 t10 0" className="pm-wave" />
        </pattern>
        <pattern id={ids.grass} width="10" height="10" patternUnits="userSpaceOnUse">
          <rect width="10" height="10" className="pm-grass-bg" />
          <path d="M3 6 l1 -2 l1 2" className="pm-tuft" />
        </pattern>
        <pattern id={ids.sand} width="8" height="8" patternUnits="userSpaceOnUse">
          <rect width="8" height="8" className="pm-sand-bg" />
          <circle cx="2" cy="2" r=".7" className="pm-dot" /><circle cx="6" cy="5" r=".6" className="pm-dot" />
        </pattern>
        <pattern id={ids.pave} width="14" height="14" patternUnits="userSpaceOnUse">
          <rect width="14" height="14" className="pm-pave-bg" />
          <path d="M0 0H14M0 0V14" className="pm-pave" />
        </pattern>
      </defs>
      <rect x="-4" y="-4" width={w + 8} height={h + 8} rx="10" className="pm-paper" />

      {/* yo'llar: avval chetlari, keyin ichi — chorrahalarda chiziq ko'rinmaydi */}
      {roads.map((r, i) => <rect key={`e${i}`} x={r.x} y={r.y} width={r.w} height={r.h} className="pm-road-edge" />)}
      {roads.map((r, i) => <rect key={`f${i}`} x={r.x + 1.4} y={r.y + 1.4} width={Math.max(0, r.w - 2.8)} height={Math.max(0, r.h - 2.8)} className="pm-road" />)}
      {roads.map((r, i) => r.w >= r.h
        ? <line key={`c${i}`} x1={r.x + 4} x2={r.x + r.w - 4} y1={r.y + r.h / 2} y2={r.y + r.h / 2} className="pm-road-mid" />
        : <line key={`c${i}`} y1={r.y + 4} y2={r.y + r.h - 4} x1={r.x + r.w / 2} x2={r.x + r.w / 2} className="pm-road-mid" />)}
      {(spec.paths || []).map((p, i) => <polyline key={`p${i}`} points={p.pts.map((q) => q.join(",")).join(" ")} className="pm-path" />)}

      {(spec.areas || []).map((a, i) => <Area key={i} a={a} fs={fs} ids={ids} />)}

      {roads.filter((r) => r.name).map((r, i) => {
        const horiz = r.w >= r.h;
        const x = horiz ? r.x + r.w * 0.22 : r.x + r.w / 2, y = horiz ? r.y + r.h / 2 : r.y + r.h * 0.3;
        return <text key={`n${i}`} x={x} y={y} className="pm-roadname" fontSize={fs * 0.82} textAnchor="middle" dominantBaseline="central"
                     transform={horiz ? undefined : `rotate(-90 ${x} ${y})`}>{r.name}</text>;
      })}

      {(spec.blanks || []).map((b) => {
        const bw = b.w || fs * 3.4, bh = b.h || fs * 2.6;
        return (
          <g key={b.id} className="pm-blank">
            <rect x={b.x - bw / 2} y={b.y - bh / 2} width={bw} height={bh} className="pm-blank-bld" />
            <rect x={b.x - fs * 0.95} y={b.y - fs * 0.95} width={fs * 1.9} height={fs * 1.9} rx={fs * 0.3} className="pm-blank-tag" />
            <text x={b.x} y={b.y + fs * 0.42} textAnchor="middle" className="pm-blank-id" fontSize={fs * 1.15}>{b.id}</text>
          </g>
        );
      })}

      {spec.you && (
        <g className="pm-you">
          <path transform={`translate(${spec.you[0]} ${spec.you[1]}) scale(${fs / 13})`} d="M0 -9 L2.6 -2.8 L9 -2.8 L3.8 1.2 L5.8 7.6 L0 3.8 L-5.8 7.6 L-3.8 1.2 L-9 -2.8 L-2.6 -2.8Z" />
          <text x={spec.you[0] + fs * 1.1} y={spec.you[1] - fs * 0.5} fontSize={fs * 0.9} className="pm-you-t">You are here</text>
        </g>
      )}
      {spec.north !== false && <Compass x={w - fs * 1.6} y={fs * 1.9} s={fs * 0.85} />}
    </svg>
  );
}

// CEFR listening xaritasi (eski format) → yangi spec
export function fromCefr(map) {
  return {
    w: 600, h: 420,
    roads: (map.streets || []).map(([x, y, w, h]) => ({ x, y, w, h })),
    areas: (map.fixed || []).map(([label, x, y, w, h]) => ({ label, x, y, w, h })),
    blanks: Object.entries(map.letters || {}).map(([id, [x, y]]) => ({ id, x, y })),
    you: map.you,
  };
}

// Writing Task 1 plani (foizda: 0–100) → yangi spec (400×300)
export function fromPercent(m) {
  // tepada kompas uchun joy qoldiramiz
  const X = (v) => 14 + v * 3.72, Y = (v) => 34 + v * 2.6;
  const box = (r) => ({ ...r, x: X(r.x), y: Y(r.y), w: r.w * 3.72, h: r.h * 2.6 });
  return { w: 400, h: 300, north: true, fs: 13, roads: (m.roads || []).map(box), areas: (m.items || []).map(box) };
}
