// Ochiq javob uchun kichik ifoda tahlilchisi: sonlar (vergul yoki nuqta bilan), + − × · / ÷, ^, sqrt yoki √, pi yoki π,
// qavslar, yonma-yon ko'paytirish (4√3, 7pi/3, 2(3+1)), aralash son ("170 2/3") va oxiridagi ° belgisi.
// parseAnswer(text) → { value, tex } yoki null. eval ishlatilmaydi.

const OPS = { "×": "*", "·": "*", "⋅": "*", "÷": "/", "−": "-", "–": "-", ":": "/" };

function tokenize(src) {
  const s = src.replace(/[×·⋅÷−–:]/g, (c) => OPS[c]).replace(/π/g, " pi ").replace(/√/g, " sqrt ").toLowerCase();
  const out = []; let i = 0;
  while (i < s.length) {
    const c = s[i];
    if (/\s/.test(c)) { i++; continue; }
    const num = /^(\d+([.,]\d+)?|[.,]\d+)/.exec(s.slice(i));
    if (num) { out.push({ k: "num", v: parseFloat(num[0].replace(",", ".")), s: num[0].replace(/[.,]/, "{,}") }); i += num[0].length; continue; }
    const w = /^[a-z]+/.exec(s.slice(i));
    if (w) {
      if (w[0] === "pi") out.push({ k: "pi" });
      else if (w[0] === "sqrt" || w[0] === "root" || w[0] === "ildiz") out.push({ k: "sqrt" });
      else throw new Error("word");
      i += w[0].length; continue;
    }
    if ("+-*/^()".includes(c)) { out.push({ k: c }); i++; continue; }
    throw new Error("char");
  }
  return out;
}

function parse(tokens) {
  let i = 0;
  const peek = () => tokens[i];
  const eat = (k) => { if (peek()?.k !== k) throw new Error("expect " + k); i++; };
  const startsFactor = (t) => t && (t.k === "num" || t.k === "pi" || t.k === "sqrt" || t.k === "(");
  function atom() {
    const t = peek();
    if (!t) throw new Error("end");
    if (t.k === "num") { i++; return { t: "num", v: t.v, s: t.s }; }
    if (t.k === "pi") { i++; return { t: "pi" }; }
    if (t.k === "(") { i++; const e = expr(); eat(")"); return { t: "par", e }; }
    if (t.k === "sqrt") { i++; return { t: "sqrt", e: power() }; }
    throw new Error("atom");
  }
  function power() {
    const b = atom();
    if (peek()?.k === "^") { i++; return { t: "pow", a: b, b: unary() }; }
    return b;
  }
  function unary() {
    if (peek()?.k === "-") { i++; return { t: "neg", e: unary() }; }
    if (peek()?.k === "+") { i++; return unary(); }
    return power();
  }
  function term() {
    let v = unary();
    for (;;) {
      const t = peek();
      if (t?.k === "*") { i++; v = { t: "mul", a: v, b: unary() }; }
      else if (t?.k === "/") { i++; v = { t: "div", a: v, b: unary() }; }
      else if (startsFactor(t)) v = { t: "mul", a: v, b: power(), imp: true };
      else return v;
    }
  }
  function expr() {
    let v = term();
    for (;;) {
      if (peek()?.k === "+") { i++; v = { t: "add", a: v, b: term() }; }
      else if (peek()?.k === "-") { i++; v = { t: "sub", a: v, b: term() }; }
      else return v;
    }
  }
  const e = expr();
  if (i !== tokens.length) throw new Error("rest");
  return e;
}

function val(n) {
  switch (n.t) {
    case "num": return n.v;
    case "pi": return Math.PI;
    case "par": return val(n.e);
    case "neg": return -val(n.e);
    case "sqrt": return Math.sqrt(val(n.e));
    case "pow": return Math.pow(val(n.a), val(n.b));
    case "mul": return val(n.a) * val(n.b);
    case "div": return val(n.a) / val(n.b);
    case "add": return val(n.a) + val(n.b);
    case "sub": return val(n.a) - val(n.b);
    case "mixed": return n.w + n.p / n.q;
    default: throw new Error("node");
  }
}

const bare = (n) => (n.t === "par" ? n.e : n);
function tex(n) {
  switch (n.t) {
    case "num": return n.s;
    case "pi": return "\\pi";
    case "par": return `\\left(${tex(n.e)}\\right)`;
    case "neg": return `-${tex(n.e)}`;
    case "sqrt": return `\\sqrt{${tex(bare(n.e))}}`;
    case "pow": return `{${tex(n.a)}}^{${tex(bare(n.b))}}`;
    case "mul": return n.imp ? `${tex(n.a)}${tex(n.b)}` : `${tex(n.a)} \\cdot ${tex(n.b)}`;
    case "div": return `\\dfrac{${tex(bare(n.a))}}{${tex(bare(n.b))}}`;
    case "add": return `${tex(n.a)} + ${tex(n.b)}`;
    case "sub": return `${tex(n.a)} - ${tex(n.b)}`;
    case "mixed": return `${n.w}\\dfrac{${n.p}}{${n.q}}`;
    default: return "";
  }
}

export function parseAnswer(text) {
  let src = String(text ?? "").trim();
  // Burchak javobi "60°" ko'rinishida yozilsa: qiymati 60, ko'rinishi 60^\circ.
  const deg = /°$/.test(src) && !/°./.test(src);
  if (deg) src = src.slice(0, -1).trim();
  if (!src || src.length > 60) return null;
  try {
    const mixed = /^(-?)(\d+)\s+(\d+)\s*\/\s*(\d+)$/.exec(src);
    const node = mixed
      ? { t: "mixed", w: +mixed[2], p: +mixed[3], q: +mixed[4], neg: !!mixed[1] }
      : parse(tokenize(src));
    let value = val(node);
    if (mixed && node.neg) value = -value;
    if (!Number.isFinite(value)) return null;
    return { value, tex: (mixed && node.neg ? "-" : "") + tex(node) + (deg ? "^\\circ" : "") };
  } catch {
    return null;
  }
}
