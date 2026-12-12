// UI mínima: usa logic.js (cargado antes) y localStorage.
let clientes = JSON.parse(localStorage.getItem("clientes") || "[]");
function render(filtro="") {
  const lista = buscar(clientes, filtro);
  document.getElementById("lista").innerHTML = lista.map(c =>
    `<li>${c.nombre} — total $${totalCliente(c)} MXN (${c.pedidos.length} pedidos)</li>`).join("");
}
document.getElementById("form").addEventListener("submit", e => {
  e.preventDefault();
  agregarPedido(clientes, document.getElementById("nombre").value, Number(document.getElementById("monto").value));
  localStorage.setItem("clientes", JSON.stringify(clientes)); render();
});
document.getElementById("buscar").addEventListener("input", e => render(e.target.value));
document.getElementById("export").addEventListener("click", () => {
  const blob = new Blob([exportCSV(clientes)], {type:"text/csv"});
  const a = document.createElement("a"); a.href = URL.createObjectURL(blob); a.download="clientes.csv"; a.click();
});
render();
