
/*
    Obtiene TODAS las tarjetas
    con clase "animal-card"
*/
const cards = document.querySelectorAll(".animal-card");

const modal = document.getElementById("modal");

const modalImg = document.getElementById("modal-img");

const modalTitle = document.getElementById("modal-title");

const modalDescription =
    document.getElementById("modal-description");

const cerrar = document.getElementById("cerrar");

// EVENTOS PARA CADA TARJETA

/*
    Recorre todas las tarjetas
*/
cards.forEach(card => {

    /*
        Detecta click sobre tarjeta
    */
    card.addEventListener("click", () => {

        /*
            Lee los atributos data-*
            del HTML
        */

        const nombre =
            card.dataset.nombre;

        const descripcion =
            card.dataset.descripcion;

        const imagen =
            card.dataset.imagen;

        /*
            Agrega clase "active"

            Esto activa:
            .modal.active
        */
        modal.classList.add("active");

        /*
            Cambia imagen
        */
        modalImg.src = imagen;

        /*
            Cambia título
        */
        modalTitle.textContent = nombre;

        /*
            Cambia descripción
        */
        modalDescription.textContent =
            descripcion;
    });
});

/*
    Evento click en botón cerrar
*/
cerrar.addEventListener("click", () => {

    /*
        Elimina clase active
    */
    modal.classList.remove("active");
});


// CERRAR AL HACER CLICK AFUERA

window.addEventListener("click", (e) => {

    /*
        Si el usuario hace click
        exactamente sobre el fondo
        del modal
    */
    if (e.target === modal) {

        /*
            Cierra modal
        */
        modal.classList.remove("active");
    }
});