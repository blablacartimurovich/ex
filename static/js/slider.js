document.addEventListener('DOMContentLoaded', function () {
    const slides = document.querySelectorAll('.slide');
    const nextBtn = document.getElementById('nextSlide');
    const prevBtn = document.getElementById('prevSlide');

    if (!slides.length) return;

    let currentSlide = 0;
    let sliderInterval = null;

    function showSlide(index) {
        slides.forEach((slide, i) => {
            slide.classList.remove('active');
            if (i === index) {
                slide.classList.add('active');
            }
        });
    }

    function nextSlide() {
        currentSlide++;
        if (currentSlide >= slides.length) {
            currentSlide = 0;
        }
        showSlide(currentSlide);
    }

    function prevSlide() {
        currentSlide--;
        if (currentSlide < 0) {
            currentSlide = slides.length - 1;
        }
        showSlide(currentSlide);
    }

    function startAutoSlider() {
        sliderInterval = setInterval(nextSlide, 3000);
    }

    function restartAutoSlider() {
        clearInterval(sliderInterval);
        startAutoSlider();
    }

    if (nextBtn) {
        nextBtn.addEventListener('click', function () {
            nextSlide();
            restartAutoSlider();
        });
    }

    if (prevBtn) {
        prevBtn.addEventListener('click', function () {
            prevSlide();
            restartAutoSlider();
        });
    }

    showSlide(currentSlide);
    startAutoSlider();
});