document.addEventListener('DOMContentLoaded', () => {

    // ==================== ELEMENTS ====================

    const header = document.querySelector('.site-header');
    const menuToggle = document.querySelector('.mobile-menu-toggle');
    const navigation = document.querySelector('.site-navigation');
    const modal = document.querySelector('#projectImageModal');
    const modalImage = document.querySelector('#projectModalImage');

    // ==================== MOBILE MENU ====================

    const closeMenu = () => {
        if (!menuToggle || !navigation) return;

        navigation.classList.remove('is-open');
        menuToggle.setAttribute('aria-expanded', 'false');
        menuToggle.innerHTML = '<i class="bi bi-list"></i>';
    };

    if (menuToggle && navigation) {

        menuToggle.addEventListener('click', () => {
            const isOpen = navigation.classList.toggle('is-open');

            menuToggle.setAttribute('aria-expanded', String(isOpen));
            menuToggle.innerHTML = isOpen ? '<i class="bi bi-x-lg"></i>' : '<i class="bi bi-list"></i>';

            header?.classList.remove('is-hidden');
        });

        navigation.querySelectorAll('a').forEach(link => {
            link.addEventListener('click', closeMenu);
        });

        document.addEventListener('click', event => {
            if (!navigation.contains(event.target) && !menuToggle.contains(event.target)) {
                closeMenu();
            }
        });

        document.addEventListener('keydown', event => {
            if (event.key === 'Escape' && navigation.classList.contains('is-open')) {
                closeMenu();
                menuToggle.focus();
            }
        });

        window.matchMedia('(min-width: 992px)').addEventListener('change', event => {
            if (event.matches) closeMenu();
        });

    }

    // ==================== HEADER SCROLL ====================

    if (header) {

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

    }

    // ==================== PROJECT GALLERY ====================

    if (modal && modalImage) {

        modal.addEventListener('show.bs.modal', event => {

            const button = event.relatedTarget;

            if (!button?.dataset.image) return;

            modalImage.src = button.dataset.image;
            modalImage.alt = button.dataset.alt || '';

        });

        modal.addEventListener('hidden.bs.modal', () => {

            modalImage.removeAttribute('src');
            modalImage.alt = '';

        });

    }

});