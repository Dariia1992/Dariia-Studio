document.addEventListener('DOMContentLoaded', () => {

    // ==================== MOBILE MENU ====================

    const menuToggle = document.querySelector('.mobile-menu-toggle');
    const navigation = document.querySelector('.site-navigation');

    if (menuToggle && navigation) {
        menuToggle.addEventListener('click', () => {
            const isOpen = navigation.classList.toggle('is-open');

            menuToggle.setAttribute('aria-expanded', String(isOpen));

            menuToggle.innerHTML = isOpen
                ? '<i class="bi bi-x-lg"></i>'
                : '<i class="bi bi-list"></i>';
        });
    }

    // ==================== HEADER ANIMATION ====================

    const header = document.querySelector('.site-header');

    if (!header) return;

    let lastScrollY = Math.max(0, window.scrollY);

    window.addEventListener('scroll', () => {

        const currentScrollY = Math.max(0, window.scrollY);
        const difference = currentScrollY - lastScrollY;

        if (currentScrollY <= 50 || navigation?.classList.contains('is-open')) {
            header.classList.remove('is-hidden');
            lastScrollY = currentScrollY;
            return;
        }

        if (Math.abs(difference) < 8) return;

        if (difference > 0 && !header.contains(document.activeElement)) {
            header.classList.add('is-hidden');
        } else {
            header.classList.remove('is-hidden');
        }

        lastScrollY = currentScrollY;

    }, { passive: true });

    header.addEventListener('focusin', () => {
        header.classList.remove('is-hidden');
    });

});