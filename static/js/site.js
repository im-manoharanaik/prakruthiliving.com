
"use strict";

document.addEventListener("DOMContentLoaded", function () {

    /* =========================================
       1. MOBILE NAVIGATION
    ========================================= */

    const menuButton = document.getElementById("mobileMenuToggle")
        || document.querySelector(".mobile-menu-toggle");

    const mobileNav = document.getElementById("mobileNav")
        || document.querySelector(".mobile-nav");

    function closeMobileMenu() {

        if (!menuButton || !mobileNav) return;

        mobileNav.classList.remove("open");

        menuButton.setAttribute("aria-expanded", "false");
        menuButton.setAttribute("aria-label", "Open navigation menu");

        const icon = menuButton.querySelector(".menu-icon");

        if (icon) {
            icon.textContent = "☰";
        } else {
            menuButton.textContent = "☰";
        }
    }

    if (menuButton && mobileNav) {

        menuButton.addEventListener("click", function () {

            const isOpen = mobileNav.classList.toggle("open");

            menuButton.setAttribute("aria-expanded", String(isOpen));

            menuButton.setAttribute(
                "aria-label",
                isOpen ? "Close navigation menu" : "Open navigation menu"
            );

            const icon = menuButton.querySelector(".menu-icon");

            if (icon) {
                icon.textContent = isOpen ? "✕" : "☰";
            } else {
                menuButton.textContent = isOpen ? "✕" : "☰";
            }

        });

        // Close menu after selecting a link
        mobileNav.querySelectorAll("a").forEach(function (link) {

            link.addEventListener("click", closeMobileMenu);

        });

        // Close menu when clicking outside
        document.addEventListener("click", function (event) {

            if (
                mobileNav.classList.contains("open") &&
                !mobileNav.contains(event.target) &&
                !menuButton.contains(event.target)
            ) {
                closeMobileMenu();
            }

        });

        // Close menu with Escape key
        document.addEventListener("keydown", function (event) {

            if (event.key === "Escape") {
                closeMobileMenu();
            }

        });

        // Close menu when returning to desktop width
        window.addEventListener("resize", function () {

            if (window.innerWidth > 991) {
                closeMobileMenu();
            }

        });

    }


    /* =========================================
       2. HORIZONTAL PRODUCT/CATEGORY SLIDERS
    ========================================= */

    document.querySelectorAll("[data-scroll]").forEach(function (button) {

        button.addEventListener("click", function () {

            const trackId = button.dataset.scroll;
            const direction = Number(button.dataset.dir || 1);

            const track = document.getElementById(trackId);

            if (!track) return;

            const scrollAmount = track.clientWidth * 0.85;

            track.scrollBy({
                left: direction * scrollAmount,
                behavior: "smooth"
            });

        });

    });


    /* =========================================
       3. DYNAMIC HERO SLIDER
    ========================================= */

    const slider = document.getElementById("heroSlider");

    if (slider) {

        const slides = Array.from(
            slider.querySelectorAll(".hero-slide")
        );

        const dots = Array.from(
            slider.querySelectorAll(".hero-dot")
        );

        if (slides.length > 0) {

            let currentSlide = Math.max(
                0,
                slides.findIndex(function (slide) {
                    return slide.classList.contains("active");
                })
            );

            let sliderTimer = null;

            const slideInterval = 5000;

            const prefersReducedMotion = window.matchMedia(
                "(prefers-reduced-motion: reduce)"
            ).matches;

            function showSlide(index) {

                if (index < 0 || index >= slides.length) return;

                currentSlide = index;

                slides.forEach(function (slide, i) {

                    const isActive = i === currentSlide;

                    slide.classList.toggle("active", isActive);

                    slide.setAttribute(
                        "aria-hidden",
                        String(!isActive)
                    );

                });

                dots.forEach(function (dot, i) {

                    const isActive = i === currentSlide;

                    dot.classList.toggle("active", isActive);

                    dot.setAttribute(
                        "aria-current",
                        isActive ? "true" : "false"
                    );

                });

            }

            function nextSlide() {

                const nextIndex = (currentSlide + 1) % slides.length;

                showSlide(nextIndex);

            }

            function stopSlider() {

                if (sliderTimer !== null) {

                    clearInterval(sliderTimer);

                    sliderTimer = null;

                }

            }

            function startSlider() {

                stopSlider();

                if (
                    slides.length <= 1 ||
                    prefersReducedMotion ||
                    document.hidden
                ) {
                    return;
                }

                sliderTimer = setInterval(
                    nextSlide,
                    slideInterval
                );

            }

            // Initialize hero slider
            showSlide(currentSlide);

            // Dot navigation
            dots.forEach(function (dot, index) {

                dot.addEventListener("click", function () {

                    showSlide(index);

                    startSlider();

                });

            });

            // Pause while the user interacts with the banner
            slider.addEventListener("mouseenter", stopSlider);

            slider.addEventListener("mouseleave", startSlider);

            slider.addEventListener("focusin", stopSlider);

            slider.addEventListener("focusout", function (event) {

                if (!slider.contains(event.relatedTarget)) {
                    startSlider();
                }

            });

            // Stop animation when browser tab is hidden
            document.addEventListener("visibilitychange", function () {

                if (document.hidden) {
                    stopSlider();
                } else {
                    startSlider();
                }

            });

            // Start automatic rotation
            startSlider();

        }

    }


    /* =========================================
       4. PREVENT EMPTY SEARCH SUBMISSION
    ========================================= */

    document.querySelectorAll(".header-search, .mobile-search form")
        .forEach(function (form) {

            form.addEventListener("submit", function (event) {

                const searchInput = form.querySelector(
                    'input[name="q"]'
                );

                if (
                    searchInput &&
                    searchInput.value.trim() === ""
                ) {
                    event.preventDefault();
                    searchInput.focus();
                }

            });

        });


    /* =========================================
       5. IMAGE LOADING FALLBACK
    ========================================= */

    document.querySelectorAll("img").forEach(function (img) {

        img.addEventListener("error", function () {

            this.classList.add("image-load-error");

        });

    });

});
