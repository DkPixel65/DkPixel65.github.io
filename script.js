document.addEventListener("DOMContentLoaded", function () {
    // Mostrar las secciones cuando entran en pantalla.
    const secciones = document.querySelectorAll("main section");

    if ("IntersectionObserver" in window) {
        const observador = new IntersectionObserver(function (entradas) {
            entradas.forEach(function (entrada) {
                if (entrada.isIntersecting) {
                    entrada.target.classList.add("visible");
                    observador.unobserve(entrada.target);
                }
            });
        }, { threshold: 0.12 });

        secciones.forEach(function (seccion) {
            observador.observe(seccion);
        });
    } else {
        secciones.forEach(function (seccion) {
            seccion.classList.add("visible");
        });
    }

    // Actualizar el año del pie de página.
    const anio = document.getElementById("current-year");
    if (anio) {
        anio.textContent = new Date().getFullYear();
    }

    // Marcar el enlace del menú que se ha seleccionado.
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
