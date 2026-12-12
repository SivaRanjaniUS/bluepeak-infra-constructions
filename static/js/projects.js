// ===================================
// BLUEPEAK PROJECTS PAGE
// ===================================

document.addEventListener("DOMContentLoaded", function () {

    const filters = document.querySelectorAll(
        ".project-filter"
    );

    const cards = document.querySelectorAll(
        ".project-card"
    );

    const emptyState = document.getElementById(
        "projectsEmpty"
    );

    const emptyMessage = document.getElementById(
        "projectsEmptyMessage"
    );


    // Filter Projects

    function filterProjects(category) {

        let visibleCount = 0;

        cards.forEach(function (card) {

            const cardCategory = card.dataset.category;

            const isVisible =
                category === "all" ||
                cardCategory === category;

            card.hidden = !isVisible;

            if (isVisible) {
                visibleCount++;
            }

        });


        // Update Empty State

        emptyState.hidden = visibleCount !== 0;

        if (visibleCount === 0) {

            emptyMessage.textContent =
                `No ${category} projects available.`;

        }


        // Update Active Filter

        filters.forEach(function (filter) {

            const isActive =
                filter.dataset.category === category;

            filter.classList.toggle(
                "active",
                isActive
            );

            filter.setAttribute(
                "aria-pressed",
                String(isActive)
            );

        });

    }


    // Filter Button Events

    filters.forEach(function (filter) {

        filter.addEventListener("click", function () {

            const category = filter.dataset.category;

            filterProjects(category);

        });

    });


    // Default Category

    filterProjects("all");

});