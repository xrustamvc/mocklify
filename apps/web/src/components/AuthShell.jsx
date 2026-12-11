// Kirish, ro'yxatdan o'tish va onboarding sahifalari uchun umumiy karkas.
// Noutbukda: chapda javoblar varag'i paneli, o'ngda forma. Telefonda: faqat forma.

const ROWS = [
  { n: 1, pick: 1 },
  { n: 2, pick: 3 },
  { n: 3, pick: 0 },
  { n: 4, pick: 2 },
  { n: 5, pick: 1 },
  { n: 6, pick: 3 },
  { n: 7, pick: 2 },
];

export function Logo({ size = 40 }) {
  return <img src="/logo.svg" alt="Mocklify" width={size} height={size} className="logo-mark" />;
}

function AnswerSheet() {
  return (
    <div className="sheet" aria-hidden="true">
      <div className="sheet-head">
        <span>Javoblar varag'i</span>
        <span>IELTS Reading</span>
      </div>
      <div className="sheet-cols">
        <span />
        {["A", "B", "C", "D"].map((l) => <span key={l}>{l}</span>)}
      </div>
      {ROWS.map((r, i) => (
        <div className="sheet-row" key={r.n}>
          <span className="q">{r.n}</span>
          {[0, 1, 2, 3].map((c) => (
            <span key={c} className={`bubble ${c === r.pick ? "filled" : ""}`}
                  style={c === r.pick ? { animationDelay: `${0.35 + i * 0.22}s` } : undefined} />
          ))}
        </div>
      ))}
    </div>
  );
}

export default function AuthShell({ children }) {
  return (
    <div className="auth">
      <aside className="auth-art">
        <div className="art-top">
          <Logo size={36} />
          <span className="wordmark">Mocklify</span>
        </div>
        <div className="art-body">
          <h1>Imtihonga har kuni bir qadam yaqinroq</h1>
          <p>IELTS, CEFR, Milliy sertifikat va DTM'ga tayyorlaning, tillar va fanlarni o'rganing. Real formatdagi mock testlar va har kuni 10 daqiqalik darslar.</p>
          <AnswerSheet />
        </div>
      </aside>

      <main className="auth-main">
        <div className="auth-mobile-brand">
          <Logo size={44} />
          <span className="wordmark">Mocklify</span>
        </div>
        <div className="auth-panel">{children}</div>
      </main>
    </div>
  );
}
