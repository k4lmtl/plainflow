const pt = navigator.language.toLowerCase().startsWith("pt");
const TEXT = pt
  ? { title: "Conta da viagem", intro: "Quanto cada pessoa pagou?", add: "+ Pessoa", who: "Quem paga quem",
      copy: "Copiar o acerto", copied: "Copiado", name: "Nome", paid: "Pagou", remove: "Tirar", even: "Tudo certo: ninguém deve nada.",
      total: (t, s) => `Total ${t}, ${s} para cada um`, move: (m) => `${m.from} envia para ${m.to}` }
  : { title: "Trip split", intro: "How much did each person pay?", add: "+ Person", who: "Who pays whom",
      copy: "Copy the summary", copied: "Copied", name: "Name", paid: "Paid", remove: "Remove", even: "All set: nobody owes anything.",
      total: (t, s) => `Total ${t}, ${s} each`, move: (m) => `${m.from} sends ${m.to}` };

const money = (cents) => (cents / 100).toLocaleString(pt ? "pt-BR" : "en-US", { minimumFractionDigits: cents % 100 ? 2 : 0, maximumFractionDigits: 2 });
const people = [{ name: "", paid: "" }, { name: "", paid: "" }, { name: "", paid: "" }];
const form = document.getElementById("people");

function moves() {
  const paid = people.map((p, i) => ({ name: p.name.trim() || `${TEXT.name} ${i + 1}`, cents: toCents(p.paid) }));
  return { total: paid.reduce((sum, p) => sum + p.cents, 0), list: settle(paid) };
}

function summary() {
  const { list } = moves();
  return list.length ? list.map((m) => `${TEXT.move(m)}: ${money(m.cents)}`).join("\n") : TEXT.even;
}

function field(person, key, label) {
  const input = document.createElement("input");
  input.value = person[key];
  input.placeholder = label;
  input.setAttribute("aria-label", label);
  input.className = key;
  if (key === "paid") input.inputMode = "decimal";
  input.oninput = () => { person[key] = input.value; showResult(); };
  return input;
}

function showPeople() {
  form.replaceChildren(...people.map((person, i) => {
    const row = document.createElement("div");
    row.className = "person";
    const remove = document.createElement("button");
    remove.type = "button";
    remove.className = "remove";
    remove.textContent = "×";
    remove.setAttribute("aria-label", `${TEXT.remove} ${person.name || i + 1}`);
    remove.disabled = people.length <= 2;
    remove.onclick = () => { people.splice(i, 1); showPeople(); };
    row.append(field(person, "name", TEXT.name), field(person, "paid", TEXT.paid), remove);
    return row;
  }));
  showResult();
}

function showResult() {
  const { total, list } = moves();
  document.getElementById("total").textContent = TEXT.total(money(total), money(Math.floor(total / people.length)));
  const cards = list.map((m) => {
    const card = document.createElement("div");
    card.className = "move";
    const who = document.createElement("span");
    who.textContent = TEXT.move(m);
    const value = document.createElement("b");
    value.textContent = money(m.cents);
    card.append(who, value);
    return card;
  });
  if (!cards.length) {
    const even = document.createElement("p");
    even.className = "even";
    even.textContent = TEXT.even;
    cards.push(even);
  }
  document.getElementById("moves").replaceChildren(...cards);
}

document.documentElement.lang = pt ? "pt-BR" : "en";
document.title = TEXT.title;
document.querySelectorAll("[data-text]").forEach((el) => { el.textContent = TEXT[el.dataset.text]; });
document.getElementById("add").onclick = () => { people.push({ name: "", paid: "" }); showPeople(); };
document.getElementById("copy").onclick = async (event) => {
  const button = event.currentTarget;
  await navigator.clipboard.writeText(summary());
  button.textContent = TEXT.copied;
  setTimeout(() => { button.textContent = TEXT.copy; }, 2000);
};
showPeople();
