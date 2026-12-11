// ===================================
// BLUEPEAK HOME PAGE
// ===================================

document.addEventListener("DOMContentLoaded", function () {

    // ===================================
    // TESTIMONIAL CAROUSEL
    // ===================================

    const carousel = document.getElementById(
        "testimonialCarousel"
    );

    if (carousel) {

        const track = carousel.querySelector(
            ".testimonial-track"
        );

        const slides = carousel.querySelectorAll(
            ".testimonial-slide"
        );

        const dots = carousel.querySelectorAll(
            ".testimonial-dot"
        );

        const prevButton = document.getElementById(
            "testimonialPrev"
        );

        const nextButton = document.getElementById(
            "testimonialNext"
        );

        const totalSlides = slides.length;
        const totalDots = dots.length;

        let currentIndex = 0;
        let autoPlayTimer = null;

        const interval = 5000;


        // Display Current Testimonial

        function showSlide(index) {

            if (totalSlides === 0) {
                return;
            }

            currentIndex =
                ((index % totalSlides) + totalSlides)
                % totalSlides;

            track.style.transform =
                `translateX(-${currentIndex * 100}%)`;


            // Update Pagination Indicators

            const activeDot = currentIndex % totalDots;

            const groupStart =
                Math.floor(currentIndex / totalDots)
                * totalDots;

            dots.forEach(function (dot, i) {

                const active = i === activeDot;

                dot.classList.toggle("active", active);

                dot.setAttribute(
                    "aria-current",
                    active ? "true" : "false"
                );

                dot.disabled =
                    groupStart + i >= totalSlides;

            });


            // Update Slide Accessibility

            slides.forEach(function (slide, i) {

                slide.setAttribute(
                    "aria-hidden",
                    i === currentIndex ? "false" : "true"
                );

            });

        }


        // Stop Automatic Sliding

        function stopAutoPlay() {

            clearInterval(autoPlayTimer);

            autoPlayTimer = null;

        }


        // Start Automatic Sliding

        function startAutoPlay() {

            stopAutoPlay();

            if (totalSlides < 2 || document.hidden) {
                return;
            }

            autoPlayTimer = setInterval(function () {

                showSlide(currentIndex + 1);

            }, interval);

        }


        // Initialize Carousel

        if (track && totalSlides > 0 && totalDots > 0) {


            // Previous Arrow

            if (prevButton) {

                prevButton.addEventListener(
                    "click",
                    function () {

                        showSlide(currentIndex - 1);
                        startAutoPlay();

                    }
                );

            }


            // Next Arrow

            if (nextButton) {

                nextButton.addEventListener(
                    "click",
                    function () {

                        showSlide(currentIndex + 1);
                        startAutoPlay();

                    }
                );

            }


            // Pagination Indicators

            dots.forEach(function (dot) {

                dot.addEventListener("click", function () {

                    const dotIndex =
                        Number(dot.dataset.index);

                    const groupStart =
                        Math.floor(currentIndex / totalDots)
                        * totalDots;

                    const targetIndex =
                        groupStart + dotIndex;

                    if (targetIndex < totalSlides) {

                        showSlide(targetIndex);
                        startAutoPlay();

                    }

                });

            });


            // Stop When Browser Tab Is Hidden

            document.addEventListener(
                "visibilitychange",
                function () {

                    if (document.hidden) {

                        stopAutoPlay();

                    } else {

                        startAutoPlay();

                    }

                }
            );


            // Start Carousel

            showSlide(0);

            startAutoPlay();

        }

    }


    // ===================================
    // CHATBOT PANEL
    // ===================================

    const chatbotLauncher = document.querySelector(
        ".chatbot-launcher"
    );

    const chatbotPanel = document.getElementById(
        "chatbotPanel"
    );

    const closeChatbot = document.getElementById(
        "closeChatbot"
    );

    const chatConsultation = document.getElementById(
        "chatConsultation"
    );


    if (chatbotLauncher && chatbotPanel) {


        // Open Chatbot

        function openChat() {

            chatbotPanel.hidden = false;

            chatbotLauncher.setAttribute(
                "aria-expanded",
                "true"
            );

            if (closeChatbot) {
                closeChatbot.focus();
            }

        }


        // Close Chatbot

        function closeChat(restoreFocus = true) {

            chatbotPanel.hidden = true;

            chatbotLauncher.setAttribute(
                "aria-expanded",
                "false"
            );

            if (restoreFocus) {

                chatbotLauncher.focus();

            }

        }


        // Toggle Chatbot

        chatbotLauncher.addEventListener(
            "click",
            function () {

                if (chatbotPanel.hidden) {

                    openChat();

                } else {

                    closeChat();

                }

            }
        );


        // Close Button

        if (closeChatbot) {

            closeChatbot.addEventListener(
                "click",
                function () {

                    closeChat();

                }
            );

        }


        // Book Consultation

        if (chatConsultation) {

            chatConsultation.addEventListener(
                "click",
                function () {

                    closeChat(false);

                    const nameInput =
                        document.querySelector(
                            "#consultationForm input[name='name']"
                        );

                    if (nameInput) {

                        nameInput.focus();

                    }

                }
            );

        }


        // Escape Key

        document.addEventListener(
            "keydown",
            function (event) {

                if (
                    event.key === "Escape" &&
                    !chatbotPanel.hidden
                ) {

                    closeChat();

                }

            }
        );

    }

});