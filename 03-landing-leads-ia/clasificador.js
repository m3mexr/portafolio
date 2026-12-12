// Clasificador de leads por reglas — sin clave de API (Demo 3)
// Uso: node test-clasificador.js  |  en el navegador: window.clasificarLead(tipo, mensaje)
(function (root) {
  function clasificarLead(tipo, mensaje) {
    var texto = ((tipo || "") + " " + (mensaje || "")).toUpperCase();
    // SPAM: frases típicas de publicidad no solicitada
    if (texto.includes("GANA DINERO") || texto.includes("CLICK AQUÍ") ||
        texto.includes("CLICK AQUI") || texto.includes("OFERTA EXCLUSIVA")) {
      return "SPAM";
    }
    // URGENTE: reservación/evento para grupos grandes (>=10 personas)
    var m = texto.match(/(\d+)\s*(PERSONAS|GENTE|INVITADOS)/);
    var personas = m ? parseInt(m[1], 10) : 0;
    if (personas >= 10) return "URGENTE";
    if (texto.includes("RESERV") && texto.includes("PERSONAS")) return "URGENTE";
    if (texto.includes("EVENTO") || texto.includes("CUMPLEAÑOS") || texto.includes("CUMPLEANOS")) return "URGENTE";
    return "NORMAL";
  }
  if (typeof module !== "undefined" && module.exports) module.exports = { clasificarLead: clasificarLead };
  else root.clasificarLead = clasificarLead;
})(typeof self !== "undefined" ? self : this);
