
// ===================================
// BLUEPEAK SERVICES PAGE
// ===================================

document.addEventListener("DOMContentLoaded", function () {

    const serviceImages = document.querySelectorAll(
        ".services-page .service-detail-image"
    );

    const reducedMotion = window.matchMedia(
        "(prefers-reduced-motion: reduce)"
    );

    const hoverSupported = window.matchMedia(
        "(hover: hover)"
    );

    serviceImages.forEach(function (image) {

        let exitTimer = null;

        const animationDuration = 650;


        // ===================================
        // MOUSE ENTER
        // ===================================

        image.addEventListener("mouseenter", function () {

            if (!hoverSupported.matches) {
                return;
            }

            clearTimeout(exitTimer);

            image.classList.remove("is-leaving");

            image.classList.add("is-hovered");

        });


        // ===================================
        // MOUSE LEAVE
        // ===================================

        image.addEventListener("mouseleave", function () {

            clearTimeout(exitTimer);

            if (!image.classList.contains("is-hovered")) {
                return;
            }

            image.classList.remove("is-hovered");

            if (reducedMotion.matches) {

                image.classList.remove("is-leaving");
                return;

            }

            image.classList.add("is-leaving");

            exitTimer = setTimeout(function () {

                image.classList.remove("is-leaving");

            }, animationDuration);

        });

    });

});
