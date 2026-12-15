// Inglizcha interfeys matnlarini ui_en.json ga yozadi (ui-translate funksiyasi uchun manba).
import { writeFileSync } from "node:fs";
const { DICT } = await import("../../apps/web/src/lib/i18n-dict.js");
writeFileSync(new URL("./ui_en.json", import.meta.url), JSON.stringify(DICT.en, null, 1));
console.log(Object.keys(DICT.en).length, "keys");
