import { useEffect, useRef, useState } from "react";
import { useLocation, useNavigate } from "react-router-dom";
import { useAuth } from "../lib/auth";
import { useI18n } from "../lib/i18n";
import Examiner from "./Examiner";
import { useWorkspace } from "../lib/workspace";

// Yuqori menyudagi Buddy: Dashboardga kirganda salomlashadi (har seansda bir marta), bosilsa AI Talk ochiladi.
// SAT va Milliy sertifikat'da AI Talk yo'q: Buddy faqat bezak sifatida turadi va bosilmaydi.
export function greetingKey(streak) {
  const h = new Date().getHours();
  if (streak > 1) return "streak";
  return h < 12 ? "morning" : h < 18 ? "afternoon" : "evening";
}

export default function BuddyGreeter() {
  const { t } = useI18n();
  const { profile } = useAuth();
  const loc = useLocation();
  const nav = useNavigate();
  const [bubble, setBubble] = useState(null);
  const [state, setState] = useState("idle");
  const [level, setLevel] = useState(0);
  const audio = useRef(null);
  const ws = useWorkspace();
  const sat = ws === "sat" || ws === "msmath";
  const quiet = ws === "msmath";

  useEffect(() => {
    if (quiet || loc.pathname !== "/dashboard" || !profile) return;
    let seen = false;
    try { seen = sessionStorage.getItem("mocklify.greeted") === "1"; sessionStorage.setItem("mocklify.greeted", "1"); } catch { /* yopiq */ }
    if (seen) return;
    const key = greetingKey(profile.streak_days);
    const name = profile.first_name || (profile.full_name || "").split(" ")[0] || "";
    setBubble(t(`buddy.${key}`, { name }));
    const a = new Audio(`/audio/buddy/${key}.mp3`);
    audio.current = a;
    let raf;
    a.onplay = () => {
      setState("speaking");
      const tick = () => { const k = performance.now() / 1000; setLevel(0.45 + 0.35 * Math.sin(k * 12) * Math.sin(k * 3.3)); raf = requestAnimationFrame(tick); };
      tick();
    };
    a.onended = () => { cancelAnimationFrame(raf); setState("idle"); setLevel(0); };
    a.play().catch(() => { /* brauzer ovozni bloklasa, faqat yozuv chiqadi */ });
    const hide = setTimeout(() => setBubble(null), 9000);
    return () => { clearTimeout(hide); cancelAnimationFrame(raf); a.pause(); };
  }, [loc.pathname, profile?.id]); // eslint-disable-line react-hooks/exhaustive-deps

  const open = () => { audio.current?.pause(); setBubble(null); nav("/explore/ai-talk"); };

  if (sat) return (
    <div className="buddy">
      <span className="buddy-btn static" aria-hidden="true"><Examiner state={state} level={level} size={44} /></span>
      {bubble && <div className="buddy-bubble static" role="status"><span>{bubble}</span></div>}
    </div>
  );

  return (
    <div className="buddy">
      <button className="buddy-btn" onClick={open} aria-label={t("buddy.open")} title={t("buddy.open")}>
        <Examiner state={state} level={level} size={44} />
      </button>
      {bubble && (
        <button className="buddy-bubble" onClick={open}>
          <span>{bubble}</span>
          <small>{t("buddy.tapToTalk")}</small>
        </button>
      )}
    </div>
  );
}
