// Turns "who paid what" into "who sends how much to whom". Works in cents, so nothing is lost.
function toCents(text) {
  let t = String(text).replace(/[^\d.,]/g, "");
  const last = Math.max(t.lastIndexOf(","), t.lastIndexOf("."));
  if (last === -1) return Number(t || 0) * 100;
  const tail = t.slice(last + 1);
  if (tail.length === 3) return Number(t.replace(/[.,]/g, "")) * 100; // 1.200 is a thousand
  return Number(t.slice(0, last).replace(/[.,]/g, "") || 0) * 100 + Number((tail + "00").slice(0, 2));
}

function shares(total, people) {
  const base = Math.floor(total / people);
  return Array.from({ length: people }, (_, i) => base + (i < total - base * people ? 1 : 0));
}

function settle(paid) {
  if (!paid.length) return [];
  const parts = shares(paid.reduce((sum, p) => sum + p.cents, 0), paid.length);
  const left = paid.map((p, i) => ({ name: p.name, cents: p.cents - parts[i] }));
  const moves = [];
  for (;;) {
    const to = left.reduce((a, b) => (b.cents > a.cents ? b : a));
    const from = left.reduce((a, b) => (b.cents < a.cents ? b : a));
    if (to.cents <= 0 || from.cents >= 0) return moves;
    const cents = Math.min(to.cents, -from.cents);
    moves.push({ from: from.name, to: to.name, cents });
    to.cents -= cents;
    from.cents += cents;
  }
}

if (typeof module !== "undefined") module.exports = { toCents, shares, settle };
