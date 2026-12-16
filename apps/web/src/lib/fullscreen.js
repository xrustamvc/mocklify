// Imtihon uchun to'liq ekran rejimi (Fullscreen API). iPhone Safari'da yo'q — u yerda .rt baribir butun oynani egallaydi.
import { useEffect, useState } from "react";

const root = () => document.documentElement;
export const fsSupported = () => !!(root().requestFullscreen || root().webkitRequestFullscreen);
export const isFs = () => !!(document.fullscreenElement || document.webkitFullscreenElement);

// Faqat foydalanuvchi bosgan paytda chaqiriladi (brauzer talabi)
export function enterFs() {
  if (!fsSupported() || isFs()) return;
  try {
    const el = root();
    const p = (el.requestFullscreen || el.webkitRequestFullscreen).call(el, { navigationUI: "hide" });
    p?.catch?.(() => {});
  } catch { /* brauzer ruxsat bermadi */ }
}

export function exitFs() {
  if (!isFs()) return;
  try { (document.exitFullscreen || document.webkitExitFullscreen).call(document)?.catch?.(() => {}); } catch { /* chiqib bo'lmadi */ }
}

// Test ekrani ochiq turganda: to'liq ekrandan chiqib ketilsa `lost` true bo'ladi; test yopilganda to'liq ekrandan chiqamiz
export function useExamFullscreen() {
  const [lost, setLost] = useState(false);
  useEffect(() => {
    const on = () => setLost(fsSupported() && !isFs());
    document.addEventListener("fullscreenchange", on);
    document.addEventListener("webkitfullscreenchange", on);
    return () => {
      document.removeEventListener("fullscreenchange", on);
      document.removeEventListener("webkitfullscreenchange", on);
      exitFs();
    };
  }, []);
  return { lost, resume: () => { enterFs(); setLost(false); } };
}
