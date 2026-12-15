import { useEffect, useState } from "react";

// Profil rasmi: rasm bo'lmasa (yoki yuklanmasa) ism bosh harfi rangli doirada
const COLORS = ["#2F5BEA", "#12A150", "#7C4DDB", "#D97706", "#E5484D", "#0E9384", "#C2410C", "#2563EB"];
export default function Avatar({ user, size = 40, className = "" }) {
  const name = user?.full_name || user?.username || "?";
  const color = COLORS[[...(user?.id || name)].reduce((s, c) => s + c.charCodeAt(0), 0) % COLORS.length];
  const [broken, setBroken] = useState(false);
  useEffect(() => setBroken(false), [user?.avatar_url]);
  return user?.avatar_url && !broken
    ? <img className={`av ${className}`} src={user.avatar_url} alt="" width={size} height={size} style={{ width: size, height: size }}
        loading="lazy" referrerPolicy="no-referrer" onError={() => setBroken(true)} />
    : <span className={`av av-letter ${className}`} style={{ width: size, height: size, background: color, fontSize: size * 0.42 }} aria-hidden="true">{name.trim()[0]?.toUpperCase()}</span>;
}
