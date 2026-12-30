document.addEventListener('DOMContentLoaded', () => {

    // ==================== ELEMENTS ====================

    const header = document.querySelector('.site-header');
    const menuToggle = document.querySelector('.mobile-menu-toggle');
    const navigation = document.querySelector('.site-navigation');
    const modal = document.querySelector('#projectImageModal');
    const modalImage = document.querySelector('#projectModalImage');

    const developerModal = document.querySelector('#developerModal');
    const developerClose = document.querySelector('#developerClose');
    const developerTriggers = document.querySelectorAll('[data-developer-trigger]');
    const footerSignature = document.querySelector('.footer-signature');
    const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');

    // ==================== MOBILE MENU ====================

    const setMenuOpen = isOpen => {

        if (!menuToggle || !navigation) return;

        navigation.classList.toggle('is-open', isOpen);
        menuToggle.setAttribute('aria-expanded', String(isOpen));

        const icon = menuToggle.querySelector('i');

        if (icon) {

            icon.classList.toggle('bi-list', !isOpen);
            icon.classList.toggle('bi-x-lg', isOpen);
            icon.setAttribute('aria-hidden', 'true');

        }

        if (isOpen) {
            header?.classList.remove('is-hidden');
        }

    };

    const closeMenu = () => setMenuOpen(false);

    if (menuToggle && navigation) {

        menuToggle.addEventListener('click', () => {

            setMenuOpen(!navigation.classList.contains('is-open'));

        });

        navigation.querySelectorAll('a').forEach(link => {

            link.addEventListener('click', closeMenu);

        });

        document.addEventListener('click', event => {

            if (!navigation.classList.contains('is-open')) return;

            const path = event.composedPath();

            if (!path.includes(navigation) && !path.includes(menuToggle)) {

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

        closeMenu();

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

    // ==================== PROJECT SHOWCASE ====================

    const showcase = document.querySelector('#projectShowcase');

    if (showcase) {

        const links = Array.from(showcase.querySelectorAll('.project-showcase-link'));
        const preview = showcase.querySelector('#projectShowcasePreview');
        const previewLink = showcase.querySelector('#projectPreviewLink');
        const previewImage = showcase.querySelector('#projectPreviewImage');
        const previewPlaceholder = showcase.querySelector('#projectPreviewPlaceholder');
        const previewTitle = showcase.querySelector('#projectPreviewTitle');
        const previewCategory = showcase.querySelector('#projectPreviewCategory');
        const desktop = window.matchMedia('(min-width: 992px)');

        if (links.length && preview && previewLink && previewImage &&
            previewPlaceholder && previewTitle && previewCategory) {

            let activeLink = null;

            const showPlaceholder = () => {

                previewImage.hidden = true;
                previewPlaceholder.hidden = false;

            };

            previewImage.addEventListener('error', showPlaceholder);

            const selectProject = (link, animate = true) => {

                if (activeLink === link) return;

                activeLink = link;

                links.forEach(item => {

                    item.classList.toggle('is-active', item === link);

                });

                const {
                    projectTitle = '',
                    projectCategory = '',
                    projectImage = ''
                } = link.dataset;

                previewLink.href = link.href;
                previewTitle.textContent = projectTitle;
                previewCategory.textContent = projectCategory;
                previewImage.alt = projectTitle;

                if (projectImage) {

                    previewPlaceholder.hidden = true;
                    previewImage.hidden = false;
                    previewImage.src = projectImage;

                    if (previewImage.complete && !previewImage.naturalWidth) {

                        showPlaceholder();

                    }

                } else {

                    previewImage.removeAttribute('src');
                    showPlaceholder();

                }

                previewLink.classList.remove('is-changing');

                if (animate && !reducedMotion.matches) {

                    void previewLink.offsetWidth;

                    previewLink.classList.add('is-changing');

                }

            };

            previewLink.addEventListener('animationend', event => {

                if (event.animationName === 'projectPreviewReveal') {

                    previewLink.classList.remove('is-changing');

                }

            });

            links.forEach(link => {

                link.addEventListener('pointerenter', event => {

                    if (desktop.matches && event.pointerType !== 'touch') {

                        selectProject(link);

                    }

                });

                link.addEventListener('focus', () => {

                    if (desktop.matches) selectProject(link);

                });

            });

            selectProject(links[0], false);

            preview.hidden = false;

            showcase.classList.add('is-enhanced');

        }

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

    // ==================== SIGNATURE ANIMATION ====================

    if (footerSignature) {

        if (reducedMotion.matches || !('IntersectionObserver' in window)) {

            footerSignature.classList.add('is-visible');

        } else {

            const signatureObserver = new IntersectionObserver(entries => {

                entries.forEach(entry => {

                    if (!entry.isIntersecting) return;

                    entry.target.classList.add('is-visible');

                    signatureObserver.unobserve(entry.target);

                });

            }, { threshold: 0.3 });

            signatureObserver.observe(footerSignature);

        }

    }

    // ==================== SECRET DEVELOPER MODE ====================

    if (developerModal && typeof developerModal.showModal === 'function') {

        let clickCount = 0;
        let clickTimer = null;
        let activeTrigger = null;
        let lastDeveloperTrigger = null;
        let typingTimer = null;
        let revealTimers = [];

        const terminalLines = Array.from(developerModal.querySelectorAll('.terminal-line'));
        const terminalPrinciple = developerModal.querySelector('.terminal-principle');
        const terminalCode = developerModal.querySelector('.terminal-code');
        const terminalStack = developerModal.querySelector('.terminal-stack');
        const terminalResult = developerModal.querySelector('.terminal-result');
        const terminalEasterEgg = developerModal.querySelector('#terminalEasterEgg');

        const originalLines = terminalLines.map(line => line.textContent);

        const terminalSections = [
            terminalPrinciple,
            terminalCode,
            terminalStack,
            terminalResult,
            terminalEasterEgg
        ].filter(Boolean);

        // ==================== EASTER EGG ELEMENTS ====================

        const secretButton = developerModal.querySelector('#terminalSecretButton');
        const secretLabel = developerModal.querySelector('#terminalSecretLabel');
        const secretContent = developerModal.querySelector('#terminalSecretContent');
        const secretImage = developerModal.querySelector('#terminalSecretImage');
        const secretCaption = developerModal.querySelector('#terminalSecretCaption');
        const secretFigure = developerModal.querySelector('.terminal-secret-figure');

        const secretItems = Array.from(
            developerModal.querySelectorAll('#terminalSecretData [data-image]')
        ).map(item => ({
            image: item.dataset.image,
            caption: item.dataset.caption,
            alt: item.dataset.alt
        }));

        let lastSecretIndex = -1;
        let secretRequestId = 0;

        // ==================== RESET EASTER EGG ====================

        const resetSecret = () => {

            secretRequestId++;

            lastSecretIndex = -1;

            if (secretButton) {

                secretButton.disabled = false;
                secretButton.setAttribute('aria-expanded', 'false');

            }

            if (secretLabel) secretLabel.textContent = '> Do not click here.';
            if (secretContent) secretContent.hidden = true;
            if (secretCaption) secretCaption.textContent = '';

            if (secretImage) {

                secretImage.removeAttribute('src');
                secretImage.alt = '';

            }

            secretFigure?.classList.remove('is-revealing');

        };

        // ==================== RANDOM SECRET IMAGE ====================

        const showSecretImage = async () => {

            if (!developerModal.open || !secretItems.length) return;

            if (!secretButton || !secretLabel || !secretContent ||
                !secretImage || !secretCaption || !secretFigure) return;

            const availableIndexes = secretItems
                .map((item, index) => index)
                .filter(index => index !== lastSecretIndex || secretItems.length === 1);

            const randomIndex = availableIndexes[
                Math.floor(Math.random() * availableIndexes.length)
            ];

            const item = secretItems[randomIndex];
            const requestId = ++secretRequestId;

            secretButton.disabled = true;

            secretLabel.textContent = '> Loading unexpected feature...';

            try {

                const preloadedImage = new Image();

                preloadedImage.src = item.image;

                await preloadedImage.decode();

                if (!developerModal.open || requestId !== secretRequestId) return;

                lastSecretIndex = randomIndex;

                secretImage.src = item.image;
                secretImage.alt = item.alt || '';

                secretCaption.textContent = item.caption;
                secretContent.hidden = false;

                secretButton.setAttribute('aria-expanded', 'true');

                secretLabel.textContent = '> One more bug?';

                secretFigure.classList.remove('is-revealing');

                if (!reducedMotion.matches) {

                    void secretFigure.offsetWidth;

                    secretFigure.classList.add('is-revealing');

                }

                secretContent.scrollIntoView({

                    behavior: reducedMotion.matches ? 'auto' : 'smooth',

                    block: 'nearest'

                });

            } catch (error) {

                if (requestId !== secretRequestId || !developerModal.open) return;

                console.error('Easter egg image loading failed:', error);

                secretLabel.textContent = '> Error 404. Try again?';

            } finally {

                if (requestId === secretRequestId) {

                    secretButton.disabled = false;

                }

            }

        };

        secretButton?.addEventListener('click', showSecretImage);

        // ==================== RESET TERMINAL ====================

        const resetTerminal = () => {

            window.clearTimeout(typingTimer);

            typingTimer = null;

            revealTimers.forEach(timer => window.clearTimeout(timer));

            revealTimers = [];

            terminalLines.forEach((line, index) => {

                line.textContent = originalLines[index];

            });

            terminalSections.forEach(section => {

                section.style.visibility = '';
                section.style.opacity = '';
                section.style.transform = '';
                section.style.transition = '';

            });

            resetSecret();

        };

        // ==================== TYPEWRITER EFFECT ====================

        const typeLine = (element, text, callback) => {

            let characterIndex = 0;

            element.textContent = '';

            const typeCharacter = () => {

                if (!developerModal.open) return;

                if (characterIndex < text.length) {

                    element.textContent += text.charAt(characterIndex);

                    characterIndex++;

                    typingTimer = window.setTimeout(typeCharacter, 28);

                } else {

                    typingTimer = window.setTimeout(callback, 150);

                }

            };

            typeCharacter();

        };

        // ==================== REVEAL TERMINAL SECTIONS ====================

        const revealSections = () => {

            terminalSections.forEach((section, index) => {

                const timer = window.setTimeout(() => {

                    if (!developerModal.open) return;

                    section.style.visibility = 'visible';
                    section.style.opacity = '1';
                    section.style.transform = 'translateY(0)';

                }, index * 180);

                revealTimers.push(timer);

            });

        };

        // ==================== TERMINAL ANIMATION ====================

        const animateTerminal = () => {

            resetTerminal();

            if (reducedMotion.matches) return;

            terminalLines.forEach(line => {

                line.textContent = '';

            });

            terminalSections.forEach(section => {

                section.style.visibility = 'hidden';
                section.style.opacity = '0';
                section.style.transform = 'translateY(8px)';
                section.style.transition = 'opacity .4s ease, transform .4s ease';

            });

            let lineIndex = 0;

            const typeNextLine = () => {

                if (!developerModal.open) return;

                if (lineIndex >= terminalLines.length) {

                    revealSections();

                    return;

                }

                const currentIndex = lineIndex;

                lineIndex++;

                typeLine(
                    terminalLines[currentIndex],
                    originalLines[currentIndex],
                    typeNextLine
                );

            };

            typeNextLine();

        };

        // ==================== OPEN DEVELOPER MODE ====================

        const openDeveloperMode = trigger => {

            if (developerModal.open) return;

            closeMenu();

            lastDeveloperTrigger = trigger;

            developerModal.showModal();

            developerModal.scrollTop = 0;

            animateTerminal();

            developerClose?.focus();

        };

        // ==================== TRIPLE CLICK ====================

        const resetClicks = () => {

            window.clearTimeout(clickTimer);

            clickTimer = null;
            clickCount = 0;
            activeTrigger = null;

        };

        developerTriggers.forEach(trigger => {

            trigger.addEventListener('click', event => {

                const isLink = trigger.tagName === 'A';

                if (
                    event.button !== 0 ||
                    event.ctrlKey ||
                    event.metaKey ||
                    event.shiftKey ||
                    event.altKey
                ) return;

                if (event.detail === 0) {

                    if (!isLink) openDeveloperMode(trigger);

                    return;

                }

                event.preventDefault();

                if (activeTrigger !== trigger) {

                    resetClicks();

                    activeTrigger = trigger;

                }

                clickCount++;

                window.clearTimeout(clickTimer);

                if (clickCount >= 3) {

                    resetClicks();

                    openDeveloperMode(trigger);

                    return;

                }

                clickTimer = window.setTimeout(() => {

                    resetClicks();

                    if (isLink) {

                        window.location.assign(trigger.href);

                    }

                }, 400);

            });

        });

        // ==================== CLOSE BUTTON ====================

        developerClose?.addEventListener('click', () => {

            if (developerModal.open) developerModal.close();

        });

        // ==================== BACKDROP CLICK ====================

        developerModal.addEventListener('click', event => {

            if (event.target !== developerModal) return;

            const rect = developerModal.getBoundingClientRect();

            const clickedOutside =
                event.clientX < rect.left ||
                event.clientX > rect.right ||
                event.clientY < rect.top ||
                event.clientY > rect.bottom;

            if (clickedOutside) developerModal.close();

        });

        // ==================== MODAL CLEANUP ====================

        developerModal.addEventListener('close', () => {

            resetTerminal();

            resetClicks();

            lastDeveloperTrigger?.focus({ preventScroll: true });

            lastDeveloperTrigger = null;

        });

    }

});