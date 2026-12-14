
// ESPERAR A QUE CARGUE EL HTML
document.addEventListener("DOMContentLoaded", function () {

    // ANIMACION DE APARICION DE LAS SECCIONES

    const secciones = document.querySelectorAll("section");

    const observador = new IntersectionObserver(function (entradas) {

        entradas.forEach(function (entrada) {

            if (entrada.isIntersecting) {
                entrada.target.classList.add("visible");
            }

        });

    }, {
        threshold: 0.15
    });

    secciones.forEach(function (seccion) {
        observador.observe(seccion);
    });


    // AÑO AUTOMATICO EN EL FOOTER

    const footer = document.querySelector("footer p");

    if (footer) {
        footer.textContent = "© " + new Date().getFullYear() +
            " DkPixel65 - Portfolio personal";
    }


    // EFECTO EN LOS ENLACES DEL MENU

    const enlaces = document.querySelectorAll("nav a");

    enlaces.forEach(function (enlace) {

        enlace.addEventListener("click", function () {

            enlaces.forEach(function (otroEnlace) {
                otroEnlace.classList.remove("activo");
            });

            enlace.classList.add("activo");

        });

    });

});
