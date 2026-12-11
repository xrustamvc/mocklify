# Mocklify

Til, fan va sertifikat imtihonlarini interaktiv mashqlar orqali o'rgatadigan platforma (veb + mobil).

## Stack

| Qism | Texnologiya |
|---|---|
| Baza, Auth, Storage, Edge Functions | Supabase (loyiha: `mocklify`) |
| Veb-sayt | React + Vite → Cloudflare Pages |
| Kod | GitHub (push → Cloudflare avtomatik deploy) |
| Mobil ilova | Expo (React Native), xuddi shu Supabase |

## Tuzilma

```
mocklify/
├── supabase/
│   ├── migrations/   # baza sxemasi (Supabase'ga qo'llangan)
│   └── seed.sql      # yo'nalishlar, darajalar, tariflar, namuna dars
├── apps/
│   ├── web/          # veb-sayt (keyingi bosqich)
│   └── mobile/       # mobil ilova (keyinroq)
└── packages/shared/  # umumiy tiplar
```

## Baza haqida qisqacha

- **profiles** — Supabase Auth bilan bog'langan. Rol: student / teacher (admin tasdiqlaydi) / admin.
  Ro'yxatdan o'tishda `role: "teacher"` yuborilsa — o'qituvchi (pending). Admin rolini faqat bazadan berish mumkin.
- **tracks → levels → units → lessons → exercises** — katalog.
- **exercise_answers** — to'g'ri javoblar. O'quvchi o'qiy olmaydi, tekshiruv `check_answer()` RPC orqali.
- **complete_lesson()** — progress, XP, streak. **weekly_leaderboard()** — haftalik reyting.
- **groups / group_members / assignments** — o'qituvchi kabineti, `join_group(kod)`.
- **plans / subscriptions / payments** — obuna; yozish faqat Edge Function (Click/Payme) orqali.

## Bosqichlar

1. ✅ Baza sxemasi, xavfsizlik qoidalari (RLS), boshlang'ich ma'lumotlar
2. ⬜ Veb-sayt: ro'yxatdan o'tish, rol va maqsad tanlash, katalog
3. ⬜ Dars sahifasi: interaktiv mashqlar, XP, streak
4. ⬜ GitHub + Cloudflare Pages: sayt internetda
5. ⬜ Admin panel: AI bilan mashq yaratish va tasdiqlash
6. ⬜ Imtihonlar: daraja testi, mock imtihon
7. ⬜ O'qituvchi kabineti
8. ⬜ Obuna: Click va Payme
9. ⬜ Mobil ilova
