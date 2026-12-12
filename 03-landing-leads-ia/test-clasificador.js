const assert = require("assert");
const fs = require("fs");
const { clasificarLead } = require("./clasificador.js");
const casos = JSON.parse(fs.readFileSync(__dirname + "/ejemplos-prueba.json", "utf8"));
for (const c of casos) {
  const r = clasificarLead(c.tipo, c.mensaje);
  assert.strictEqual(r, c.esperado, `${c.nombre}: esperado ${c.esperado}, obtuvo ${r}`);
  console.log(`OK  ${c.nombre} (${c.tipo}) -> ${r}`);
}
console.log("Todos los casos pasan.");
