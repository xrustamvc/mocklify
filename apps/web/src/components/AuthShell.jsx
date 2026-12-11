// Kirish, ro'yxatdan o'tish va onboarding sahifalari uchun umumiy karkas.
// Noutbukda: chapda forma, o'ngda dars ekranining namunasi. Telefonda: faqat forma.

export function Logo({ size = 40 }) {
  return <img src="/logo.svg" alt="" width={size} height={size} className="logo-mark" />;
}

function LessonPreview() {
  const options = ["Goodbye", "Hello", "Thanks", "Sorry"];
  return (
    <div className="preview" aria-hidden="true">
      <div className="pv-card">
        <div className="pv-top">
          <span className="pv-bar"><i style={{ width: "40%" }} /></span>
          <span className="pv-count">4 / 10</span>
        </div>
        <p className="pv-q">"Salom" ingliz tilida qanday bo'ladi?</p>
        <div className="pv-opts">
          {options.map((o) => (
            <span key={o} className={`pv-opt ${o === "Hello" ? "right" : ""}`}>{o}</span>
          ))}
        </div>
        <div className="pv-feedback">To'g'ri. "Hello" salomlashganda aytiladi.</div>
      </div>
      <div className="pv-stats">
        <span><b>12 kun</b> ketma-ket</span>
        <span><b>IELTS 6.5</b> maqsad</span>
      </div>
    </div>
  );
}

export default function AuthShell({ children }) {
  return (
    <div className="auth">
      <main className="auth-main">
        <a href="/" className="auth-brand">
          <Logo size={34} />
          <span className="wordmark">Mocklify</span>
        </a>
        <div className="auth-panel">{children}</div>
        <p className="auth-legal">Davom etish orqali foydalanish shartlariga rozilik bildirasiz.</p>
      </main>
      <aside className="auth-side">
        <div className="side-inner">
          <h1>Har kuni 10 daqiqa. Imtihonda yuqori natija.</h1>
          <p>IELTS, CEFR, Milliy sertifikat va DTM'ga tayyorlaning, tillar va fanlarni o'rganing.</p>
          <LessonPreview />
        </div>
      </aside>
    </div>
  );
}
