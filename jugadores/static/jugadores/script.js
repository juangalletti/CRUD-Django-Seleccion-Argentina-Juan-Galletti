// Título
let titulo = document.querySelector("h1");

titulo.onclick = function() {
    titulo.innerHTML = "¡Vamos Argentina!";
    titulo.style.color = "skyblue";
};

window.addEventListener("load", function() {
    document.querySelector(".fade-in").classList.add("visible");
});