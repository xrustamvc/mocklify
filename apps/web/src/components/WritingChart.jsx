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

function Process({ c }) {
  return (
    <ol className="wc-process">
      {c.steps.map((s, i) => (
        <li key={i}><span className="wc-step">{i + 1}</span><span>{s}</span></li>
      ))}
    </ol>
  );
}

function MapPlan({ c }) {
  return (
    <div className="wc-maps">
      {c.maps.map((m) => (
        <figure key={m.title}>
          <svg viewBox="0 0 100 100" className="wc-map" role="img" aria-label={`${c.title} ${m.title}`}>
            <rect x="0" y="0" width="100" height="100" fill="#FAFBFC" stroke="#C9CDD6" strokeWidth="0.6" />
            {m.items.map((it) => (
              <g key={it.label}>
                <rect x={it.x} y={it.y} width={it.w} height={it.h} rx="1.2"
                      fill={it.kind === "water" ? "#DCEBFF" : "#fff"} stroke={it.kind === "water" ? "#9CC3F5" : "#9AA0AC"} strokeWidth="0.5" />
                <text x={it.x + it.w / 2} y={it.y + it.h / 2 + 1.4} textAnchor="middle" className="wc-map-label">{it.label}</text>
              </g>
            ))}
          </svg>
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
