// Qurilmadagi shaxsiy sozlamalar (brauzerda saqlanadi): ovoz effektlari va animatsiyalarni kamaytirish.
import { useState } from "react";

const KEY = "mocklify.prefs";
const DEF = { sound: true, reduceMotion: false };
export function getPrefs() {
  try { return { ...DEF, ...JSON.parse(localStorage.getItem(KEY) || "{}") }; } catch { return { ...DEF }; }
}
export function applyPrefs(p = getPrefs()) {
  if (p.reduceMotion) document.documentElement.dataset.motion = "reduce";
  else delete document.documentElement.dataset.motion;
}
export function setPref(k, v) {
  const p = { ...getPrefs(), [k]: v };
  try { localStorage.setItem(KEY, JSON.stringify(p)); } catch { /* */ }
  applyPrefs(p);
  return p;
}
export const soundOn = () => getPrefs().sound;
export function usePrefs() {
  const [p, setP] = useState(getPrefs);
  return [p, (k, v) => setP(setPref(k, v))];
}
