import PlanMap, { fromPercent } from "./PlanMap";

// IELTS Writing Task 1 grafiklari: bar, line, table, pie, process, map — ma'lumotdan SVG chiziladi.
const COLORS = ["#2F5BEA", "#F59E0B", "#12A150", "#E5484D", "#7C4DDB"];

function niceMax(v) {
  const p = Math.pow(10, Math.floor(Math.log10(v)));
  const n = v / p;
  return (n <= 1 ? 1 : n <= 2 ? 2 : n <= 2.5 ? 2.5 : n <= 5 ? 5 : 10) * p;
}

function Legend({ names }) {
  return (
    <div className="wc-legend">
      {names.map((n, i) => <span key={n}><i style={{ background: COLORS[i % COLORS.length] }} />{n}</span>)}
    </div>
  );
}

function Axes({ max, W, H, pad, unit }) {
  const ticks = [0, 0.25, 0.5, 0.75, 1].map((f) => f * max);
  return (
    <g className="wc-axes">
      {ticks.map((t) => {
        const y = pad.t + (H - pad.t - pad.b) * (1 - t / max);
        return (
          <g key={t}>
            <line x1={pad.l} x2={W - pad.r} y1={y} y2={y} stroke="#E4E6EB" />
            <text x={pad.l - 6} y={y + 4} textAnchor="end">{Number.isInteger(t) ? t : t.toFixed(1)}</text>
          </g>
        );
      })}
      {unit && <text x={pad.l} y={pad.t - 10} textAnchor="start" className="wc-unit">{unit}</text>}
    </g>
  );
}

function Bar({ c }) {
  const W = 640, H = 300, pad = { l: 48, r: 12, t: 26, b: 40 };
  const max = niceMax(Math.max(...c.series.flatMap((s) => s.values)));
  const groupW = (W - pad.l - pad.r) / c.categories.length;
  const barW = Math.min(28, (groupW * 0.75) / c.series.length);
  const y = (v) => pad.t + (H - pad.t - pad.b) * (1 - v / max);
  return (
    <>
      <svg viewBox={`0 0 ${W} ${H}`} className="wc-svg" role="img" aria-label={c.title}>
        <Axes max={max} W={W} H={H} pad={pad} unit={c.unit} />
        {c.categories.map((cat, ci) => {
          const gx = pad.l + ci * groupW + (groupW - barW * c.series.length) / 2;
          return (
            <g key={cat}>
              {c.series.map((s, si) => (
                <rect key={s.name} x={gx + si * barW} y={y(s.values[ci])} width={barW - 2}
                      height={H - pad.b - y(s.values[ci])} fill={COLORS[si % COLORS.length]} rx="2" />
              ))}
              <text x={pad.l + ci * groupW + groupW / 2} y={H - pad.b + 18} textAnchor="middle" className="wc-cat">{cat}</text>
            </g>
          );
        })}
      </svg>
      <Legend names={c.series.map((s) => s.name)} />
    </>
  );
}

function Line({ c }) {
  const W = 640, H = 300, pad = { l: 48, r: 20, t: 26, b: 40 };
  const max = niceMax(Math.max(...c.series.flatMap((s) => s.values)));
  const x = (i) => pad.l + ((W - pad.l - pad.r) * i) / (c.x.length - 1);
  const y = (v) => pad.t + (H - pad.t - pad.b) * (1 - v / max);
  return (
    <>
      <svg viewBox={`0 0 ${W} ${H}`} className="wc-svg" role="img" aria-label={c.title}>
        <Axes max={max} W={W} H={H} pad={pad} unit={c.unit} />
        {c.x.map((lbl, i) => <text key={lbl} x={x(i)} y={H - pad.b + 18} textAnchor="middle" className="wc-cat">{lbl}</text>)}
        {c.series.map((s, si) => (
          <g key={s.name}>
            <polyline fill="none" stroke={COLORS[si % COLORS.length]} strokeWidth="2.5" strokeLinejoin="round"
                      points={s.values.map((v, i) => `${x(i)},${y(v)}`).join(" ")} />
            {s.values.map((v, i) => <circle key={i} cx={x(i)} cy={y(v)} r="3.5" fill="#fff" stroke={COLORS[si % COLORS.length]} strokeWidth="2" />)}
          </g>
        ))}
      </svg>
      <Legend names={c.series.map((s) => s.name)} />
    </>
  );
}

function Table({ c }) {
  return (
    <div className="wc-table-wrap">
      <table className="wc-table">
        <thead><tr>{c.columns.map((h) => <th key={h}>{h}</th>)}</tr></thead>
        <tbody>{c.rows.map((r) => <tr key={r[0]}>{r.map((v, i) => <td key={i}>{v}</td>)}</tr>)}</tbody>
      </table>
    </div>
  );
}

function Pie({ c }) {
  const labels = c.pies[0].slices.map((s) => s[0]);
  return (
    <>
      <div className="wc-pies">
        {c.pies.map((p) => {
          const total = p.slices.reduce((a, s) => a + s[1], 0);
          let acc = 0;
          return (
            <figure key={p.title}>
              <svg viewBox="-110 -110 220 220" className="wc-pie" role="img" aria-label={`${c.title} ${p.title}`}>
                {p.slices.map(([lbl, v], i) => {
                  const a0 = (acc / total) * Math.PI * 2 - Math.PI / 2;
                  acc += v;
                  const a1 = (acc / total) * Math.PI * 2 - Math.PI / 2;
                  const large = a1 - a0 > Math.PI ? 1 : 0;
                  const mid = (a0 + a1) / 2;
                  return (
                    <g key={lbl}>
                      <path d={`M0,0 L${100 * Math.cos(a0)},${100 * Math.sin(a0)} A100,100 0 ${large} 1 ${100 * Math.cos(a1)},${100 * Math.sin(a1)} Z`}
                            fill={COLORS[labels.indexOf(lbl) % COLORS.length]} stroke="#fff" strokeWidth="2" />
                      {v / total > 0.05 && <text x={62 * Math.cos(mid)} y={62 * Math.sin(mid) + 5} textAnchor="middle" className="wc-pct">{v}%</text>}
                    </g>
                  );
                })}
              </svg>
              <figcaption>{p.title}</figcaption>
            </figure>
          );
        })}
      </div>
      <Legend names={labels} />
    </>
  );
}

// Jarayon bosqichlari: kalit so'zga qarab oddiy chiziqli belgi
const STEP_ICONS = [
  [/heat|boil|cook|roast|bak|burn|fire|melt|warm/i, <path d="M12 3c2 3 5 5 5 9a5 5 0 0 1-10 0c0-2 1-3.5 2-4.5 0 2 1 3 2 3 0-3-1-5 1-7.5z" />],
  [/wash|water|rinse|clean|irrigat|rain|liquid|juice|pump|pipe/i, <path d="M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11z" />],
  [/cut|slic|chop|crush|grind|squeez|press|mill/i, <><circle cx="6" cy="17" r="3" /><circle cx="6" cy="7" r="3" /><path d="M8.5 8.5 20 18M8.5 15.5 20 6" /></>],
  [/pack|box|bottl|can|wrap|seal|label|carton/i, <><path d="M3 7l9-4 9 4-9 4-9-4z" /><path d="M3 7v10l9 4 9-4V7M12 11v10" /></>],
  [/transport|deliver|truck|lorr|ship|send|distribut|shop|sold|market/i, <><path d="M2 6h11v10H2zM13 10h5l3 3v3h-8" /><circle cx="6" cy="17.5" r="1.8" /><circle cx="17" cy="17.5" r="1.8" /></>],
  [/stor|warehouse|tank|silo|keep|cool|chill|freez/i, <><path d="M3 10l9-6 9 6v10H3z" /><path d="M8 20v-6h8v6" /></>],
  [/dry|sun|solar|light/i, <><circle cx="12" cy="12" r="4" /><path d="M12 2v2M12 20v2M2 12h2M20 12h2M5 5l1.5 1.5M17.5 17.5 19 19M5 19l1.5-1.5M17.5 6.5 19 5" /></>],
  [/grow|plant|seed|harvest|pick|farm|tree|leaf|crop|grass/i, <path d="M12 21V11M12 11c0-4 3-7 8-7 0 5-3 8-8 7zM12 13c0-3-2-5-6-5 0 3.5 2 5.5 6 5z" />],
  [/mix|blend|stir|add|combin|ferment/i, <><path d="M4 11h16l-2 9H6z" /><path d="M9 11 14 3" /></>],
  [/check|test|inspect|sort|qualit|filter/i, <><circle cx="10.5" cy="10.5" r="6" /><path d="M15 15l5 5" /></>],
];
const iconFor = (s) => (STEP_ICONS.find(([re]) => re.test(s)) || [0, <><circle cx="12" cy="12" r="8" /><path d="M8 12h8M12 8v8" /></>])[1];

// Jarayon: ilon izi bo'ylab joylashgan bosqich qutilari va strelkalar (imtihondagi diagrammaga o'xshash)
function wrap(text, max) {
  const lines = [];
  String(text).split(" ").forEach((w) => { const l = lines[lines.length - 1]; if (l && (l + " " + w).length <= max) lines[lines.length - 1] = l + " " + w; else lines.push(w); });
  return lines;
}
function Process({ c }) {
  const n = c.steps.length, cols = n <= 4 ? n : n <= 6 ? 3 : 4;
  const BW = 150, BH = 104, GX = 44, GY = 46, PAD = 16;
  const rows = Math.ceil(n / cols);
  const W = PAD * 2 + cols * BW + (cols - 1) * GX, H = PAD * 2 + rows * BH + (rows - 1) * GY;
  const pos = c.steps.map((_, i) => {
    const r = Math.floor(i / cols), k = i % cols, col = r % 2 === 0 ? k : cols - 1 - k;
    return [PAD + col * (BW + GX), PAD + r * (BH + GY)];
  });
  const arrow = (i) => {
    const [x0, y0] = pos[i], [x1, y1] = pos[i + 1];
    if (y0 === y1) {
      const dir = x1 > x0 ? 1 : -1, sx = dir > 0 ? x0 + BW + 6 : x0 - 6, ex = dir > 0 ? x1 - 8 : x1 + BW + 8, y = y0 + BH / 2;
      return <path key={i} d={`M${sx} ${y}H${ex}`} className="wc-arrow" markerEnd="url(#wcArrow)" />;
    }
    const x = x0 + BW / 2;
    return <path key={i} d={`M${x} ${y0 + BH + 6}V${y1 - 8}`} className="wc-arrow" markerEnd="url(#wcArrow)" />;
  };
  return (
    <svg viewBox={`0 0 ${W} ${H}`} className="wc-svg wc-procsvg" role="img" aria-label={c.title}>
      <defs><marker id="wcArrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#1F2328" /></marker></defs>
      <rect x="1" y="1" width={W - 2} height={H - 2} rx="12" className="wc-proc-bg" />
      {c.steps.slice(0, -1).map((_, i) => arrow(i))}
      {c.cycle && n > 2 && <path d={`M${pos[n - 1][0] + BW / 2} ${pos[n - 1][1] - 6} Q ${W / 2} ${pos[n - 1][1] - GY / 2} ${pos[0][0] + BW / 2} ${pos[0][1] + BH + 6}`} className="wc-arrow dashed" markerEnd="url(#wcArrow)" />}
      {c.steps.map((s, i) => {
        const [x, y] = pos[i]; const lines = wrap(s, 19).slice(0, 3);
        return (
          <g key={i}>
            <rect x={x} y={y} width={BW} height={BH} rx="10" className="wc-proc-box" />
            <circle cx={x + 16} cy={y + 16} r="10" className="wc-proc-n" />
            <text x={x + 16} y={y + 20} textAnchor="middle" className="wc-proc-nt">{i + 1}</text>
            <g transform={`translate(${x + BW / 2 - 14} ${y + 8}) scale(1.17)`} className="wc-proc-ic">{iconFor(s)}</g>
            <text className="wc-proc-t" textAnchor="middle">
              {lines.map((l, j) => <tspan key={j} x={x + BW / 2} y={y + 56 + j * 15 - (lines.length - 1) * 4}>{l}</tspan>)}
            </text>
          </g>
        );
      })}
    </svg>
  );
}

function MapPlan({ c }) {
  return (
    <div className="wc-maps">
      {c.maps.map((m) => (
        <figure key={m.title}>
          <PlanMap spec={fromPercent(m)} title={`${c.title} ${m.title}`} className="wc-map" />
          <figcaption>{m.title}</figcaption>
        </figure>
      ))}
    </div>
  );
}

export default function WritingChart({ chart }) {
  if (!chart) return null;
  const Comp = { bar: Bar, line: Line, table: Table, pie: Pie, process: Process, map: MapPlan }[chart.type];
  return (
    <figure className="wc">
      <figcaption className="wc-title">{chart.title}</figcaption>
      {Comp ? <Comp c={chart} /> : null}
    </figure>
  );
}
