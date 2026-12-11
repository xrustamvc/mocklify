import { createClient } from "@supabase/supabase-js";

// Publishable kalit ochiq — brauzerda ishlatish uchun mo'ljallangan (himoya RLS qoidalarida).
// Boshqa loyihaga ulash uchun .env faylida VITE_SUPABASE_URL va VITE_SUPABASE_KEY bering.
const URL = import.meta.env.VITE_SUPABASE_URL || "https://ghmwswprxetsivjnbkjb.supabase.co";
const KEY = import.meta.env.VITE_SUPABASE_KEY || "sb_publishable_FRBSH--gT_lrY-d9UmUooA_NbGwoNd8";

export const supabase = createClient(URL, KEY);
