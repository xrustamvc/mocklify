// O'yinlarning "mahsulot" ko'rinishi: har bir o'yin haqiqiy buyumdek chizilgan
// (kartochkalar to'plami, jismoniy tugmalar, yog'och harf toshlari, qog'oz va lupa, medal, o'yinchi kartalari).
// Rang faqat urg'u sifatida ishlatiladi — fon tekis qoladi.

function Ring({ s = 30 }) {
  return (
    <svg className="go-ring" viewBox="0 0 36 36" width={s} height={s} aria-hidden="true">
      <circle cx="18" cy="18" r="15" className="bg" />
      <circle cx="18" cy="18" r="15" className="fg" />
    </svg>
  );
}

function Rush() {
  return (
    <div className="go go-rush">
      <div className="go-card back b2"><span>swift</span></div>
      <div className="go-card back b1"><span>calm</span></div>
      <div className="go-card front">
        <div className="go-card-top"><small>adjective</small><span className="go-timer"><Ring /><b>60</b></span></div>
        <strong>brave</strong>
        <em>/breɪv/</em>
        <div className="go-opts"><span className="ok">jasur</span><span>tez</span><span>sokin</span></div>
      </div>
    </div>
  );
}

function TrueFalse() {
  return (
    <div className="go go-tf">
      <div className="go-card front">
        <small>Translation</small>
        <div className="go-tf-row"><strong>apple</strong><svg viewBox="0 0 40 12" width="34" height="12"><path d="M0 6h36M30 1l6 5-6 5" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" /></svg><strong className="tr">olma</strong></div>
      </div>
      <div className="go-keys">
        <span className="go-key yes"><svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" strokeWidth="3" strokeLinecap="round" strokeLinejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5" /></svg></span>
        <span className="go-key no"><svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" strokeWidth="3" strokeLinecap="round"><path d="M6 6l12 12M18 6L6 18" /></svg></span>
      </div>
    </div>
  );
}

function Sentence() {
  const tiles = [["I", 1], ["love", 4], ["my", 2], ["city", 3]];
  return (
    <div className="go go-sent">
      <div className="go-tiles">
        {tiles.map(([w, p], i) => <span key={w} className={`go-tile${i === 1 ? " lift" : ""}`} style={{ "--i": i }}>{w}<sub>{p}</sub></span>)}
      </div>
      <div className="go-rack" />
    </div>
  );
}

function Paraphrase() {
  return (
    <div className="go go-para">
      <div className="go-paper">
        <small>Passage 2</small>
        <p>Over the last decade the city has <mark>grown rapidly</mark>, and new districts now surround the old centre.</p>
        <i /><i /><i className="s" />
      </div>
      <div className="go-lens"><span>expanded<br />quickly</span></div>
    </div>
  );
}

function Streak() {
  return (
    <div className="go go-streak">
      <div className="go-stack">
        {[0, 1, 2, 3].map((i) => <span key={i} className="go-mini" style={{ "--i": i }}><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" strokeWidth="3" strokeLinecap="round" strokeLinejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5" /></svg><i /></span>)}
      </div>
      <div className="go-medal">
        <svg className="go-fl" viewBox="0 0 40 52" aria-hidden="true">
          <defs><linearGradient id="goFl" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stopColor="#FFF3C4" /><stop offset=".5" stopColor="#FFD166" /><stop offset="1" stopColor="#FFFFFF" /></linearGradient></defs>
          <path d="M20 52C7 52 1 42 3 31c2-9 9-12 8-24 7 5 8 11 7 16 3-5 4-9 3-16 9 7 13 17 11 28-2 10-6 17-12 17z" fill="url(#goFl)" />
        </svg>
        <b><span className="go-roll"><i>9</i><i>10</i><i>11</i><i>12</i></span></b>
        <small>in a row</small>
      </div>
    </div>
  );
}

function Duel() {
  return (
    <div className="go go-duel">
      <div className="go-player me"><span className="go-av">A</span><small>You</small><b className="go-score"><span className="go-roll"><i>6</i><i>7</i><i>8</i></span></b></div>
      <div className="go-vs">VS</div>
      <div className="go-player op"><span className="go-av">M</span><small>Malika</small><b className="go-score">6</b></div>
    </div>
  );
}

const MAP = { word_rush: Rush, true_false: TrueFalse, sentence: Sentence, paraphrase: Paraphrase, streak: Streak, duel: Duel };

export default function GameObject({ id }) {
  const C = MAP[id] || Rush;
  return <div className="go-wrap" aria-hidden="true"><C /></div>;
}
