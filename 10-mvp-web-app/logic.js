// Lógica del tablero, sin DOM: testeable con node.
function agregarPedido(clientes, nombre, monto) {
  const c = clientes.find(x => x.nombre === nombre) || { nombre, pedidos: [] };
  if (!clientes.includes(c)) clientes.push(c);
  c.pedidos.push(monto);
  return c;
}
function totalCliente(c) { return c.pedidos.reduce((a,b)=>a+b,0); }
function buscar(clientes, q) { return clientes.filter(c => c.nombre.toLowerCase().includes(q.toLowerCase())); }
function exportCSV(clientes) {
  const lines = ["nombre,total"];
  clientes.forEach(c => lines.push(`${c.nombre},${totalCliente(c)}`));
  return lines.join("\n");
}
if (typeof module !== "undefined") module.exports = { agregarPedido, totalCliente, buscar, exportCSV };
