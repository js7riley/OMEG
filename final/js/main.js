// OMEGAMON on z/OS - Main JavaScript

// Wait for DOM to be fully loaded
document.addEventListener('DOMContentLoaded', function() {
    
    // Mobile Menu Toggle
    const mobileMenuButton = document.getElementById('mobile-menu-button');
    const mobileMenu = document.getElementById('mobile-menu');
    
    if (mobileMenuButton && mobileMenu) {
        mobileMenuButton.addEventListener('click', function() {
            mobileMenu.classList.toggle('hidden');
        });
    }
    
    // Smooth Scrolling for Navigation Links
    const navLinks = document.querySelectorAll('a[href^="#"]');
    navLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            e.preventDefault();
            const targetId = this.getAttribute('href');
            if (targetId === '#') return;
            
            const targetElement = document.querySelector(targetId);
            if (targetElement) {
                const navHeight = document.getElementById('main-nav').offsetHeight;
                const targetPosition = targetElement.offsetTop - navHeight - 20;
                
                window.scrollTo({
                    top: targetPosition,
                    behavior: 'smooth'
                });
                
                // Close mobile menu if open
                if (mobileMenu && !mobileMenu.classList.contains('hidden')) {
                    mobileMenu.classList.add('hidden');
                }
            }
        });
    });
    
    // Active Section Highlighting
    const sections = document.querySelectorAll('.section, .hero-section');
    const navLinksAll = document.querySelectorAll('.nav-link');
    
    function highlightActiveSection() {
        const scrollPosition = window.scrollY + 100;
        
        sections.forEach(section => {
            const sectionTop = section.offsetTop;
            const sectionHeight = section.offsetHeight;
            const sectionId = section.getAttribute('id');
            
            if (scrollPosition >= sectionTop && scrollPosition < sectionTop + sectionHeight) {
                navLinksAll.forEach(link => {
                    link.classList.remove('active');
                    if (link.getAttribute('href') === `#${sectionId}`) {
                        link.classList.add('active');
                    }
                });
            }
        });
    }
    
    window.addEventListener('scroll', highlightActiveSection);
    highlightActiveSection(); // Initial call
    
    // Sticky Navigation
    const nav = document.getElementById('main-nav');
    
    window.addEventListener('scroll', function() {
        const scrollTop = window.pageYOffset || document.documentElement.scrollTop;
        
        if (scrollTop > 100) {
            nav.classList.add('scrolled');
        } else {
            nav.classList.remove('scrolled');
        }
    });
    
    // Tab Functionality
    const tabButtons = document.querySelectorAll('.tab-button');
    const tabContents = document.querySelectorAll('.tab-content');
    
    tabButtons.forEach(button => {
        button.addEventListener('click', function() {
            const tabName = this.getAttribute('data-tab');
            
            // Remove active class from all buttons
            tabButtons.forEach(btn => btn.classList.remove('active'));
            
            // Add active class to clicked button
            this.classList.add('active');
            
            // Hide all tab contents
            tabContents.forEach(content => {
                content.classList.add('hidden');
            });
            
            // Show selected tab content
            const selectedTab = document.getElementById(`${tabName}-tab`);
            if (selectedTab) {
                selectedTab.classList.remove('hidden');
            }
        });
    });
    
    // Collapsible Sections
    const collapsibleHeaders = document.querySelectorAll('.collapsible-header');
    
    collapsibleHeaders.forEach(header => {
        header.addEventListener('click', function() {
            const card = this.closest('.collapsible-card');
            const content = card.querySelector('.collapsible-content');
            const icon = this.querySelector('.toggle-icon');
            
            // Toggle content visibility
            content.classList.toggle('hidden');
            content.classList.toggle('show');
            
            // Rotate icon
            if (icon) {
                icon.classList.toggle('rotate');
                icon.textContent = content.classList.contains('hidden') ? '+' : '−';
            }
        });
    });
    
    // Back to Top Button
    const backToTopButton = document.getElementById('back-to-top');
    
    if (backToTopButton) {
        window.addEventListener('scroll', function() {
            if (window.pageYOffset > 300) {
                backToTopButton.classList.remove('hidden');
                backToTopButton.classList.add('show');
            } else {
                backToTopButton.classList.add('hidden');
                backToTopButton.classList.remove('show');
            }
        });
        
        backToTopButton.addEventListener('click', function() {
            window.scrollTo({
                top: 0,
                behavior: 'smooth'
            });
        });
    }
    
    // Search Functionality
    const searchInput = document.getElementById('resource-search');
    
    if (searchInput) {
        searchInput.addEventListener('input', function() {
            const searchTerm = this.value.toLowerCase().trim();
            const resourceItems = document.querySelectorAll('.resource-item');
            
            resourceItems.forEach(item => {
                const title = item.getAttribute('data-title') || '';
                const description = item.getAttribute('data-description') || '';
                const text = item.textContent.toLowerCase();
                
                if (searchTerm === '' || 
                    title.includes(searchTerm) || 
                    description.includes(searchTerm) || 
                    text.includes(searchTerm)) {
                    item.classList.remove('hidden');
                } else {
                    item.classList.add('hidden');
                }
            });
        });
    }
    
    // Show More Documentation
    const showMoreDocsButton = document.getElementById('show-more-docs');
    const documentationGrid = document.getElementById('documentation-grid');
    let docsExpanded = false;
    
    if (showMoreDocsButton && documentationGrid) {
        showMoreDocsButton.addEventListener('click', function() {
            docsExpanded = !docsExpanded;
            
            if (docsExpanded) {
                // Show all documentation items
                const hiddenDocs = documentationGrid.querySelectorAll('.doc-link.hidden');
                hiddenDocs.forEach(doc => doc.classList.remove('hidden'));
                this.textContent = 'Show Less Documentation';
            } else {
                // Hide extra documentation items
                const allDocs = documentationGrid.querySelectorAll('.doc-link');
                allDocs.forEach((doc, index) => {
                    if (index >= 10) {
                        doc.classList.add('hidden');
                    }
                });
                this.textContent = 'Show More Documentation';
            }
        });
    }
    
    // Show More Videos
    const showMoreVideosButton = document.getElementById('show-more-videos');
    const videoGrid = document.getElementById('video-grid');
    let videosExpanded = false;
    
    if (showMoreVideosButton && videoGrid) {
        showMoreVideosButton.addEventListener('click', function() {
            videosExpanded = !videosExpanded;
            
            if (videosExpanded) {
                // Show all video items
                const hiddenVideos = videoGrid.querySelectorAll('.video-card.hidden');
                hiddenVideos.forEach(video => video.classList.remove('hidden'));
                this.textContent = 'Show Less Videos';
            } else {
                // Hide extra video items
                const allVideos = videoGrid.querySelectorAll('.video-card');
                allVideos.forEach((video, index) => {
                    if (index >= 9) {
                        video.classList.add('hidden');
                    }
                });
                this.textContent = 'Show More Videos';
            }
        });
    }
    
    // Lazy Loading for Images
    if ('IntersectionObserver' in window) {
        const imageObserver = new IntersectionObserver((entries, observer) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    const img = entry.target;
                    if (img.dataset.src) {
                        img.src = img.dataset.src;
                        img.removeAttribute('data-src');
                    }
                    observer.unobserve(img);
                }
            });
        });
        
        const lazyImages = document.querySelectorAll('img[data-src]');
        lazyImages.forEach(img => imageObserver.observe(img));
    }
    
    // External Link Handling
    const externalLinks = document.querySelectorAll('a[target="_blank"]');
    externalLinks.forEach(link => {
        link.addEventListener('click', function() {
            // Add analytics or tracking here if needed
            console.log('External link clicked:', this.href);
        });
    });
    
    // Keyboard Navigation
    document.addEventListener('keydown', function(e) {
        // Press 'Escape' to close mobile menu
        if (e.key === 'Escape' && mobileMenu && !mobileMenu.classList.contains('hidden')) {
            mobileMenu.classList.add('hidden');
        }
        
        // Press 'Home' to scroll to top
        if (e.key === 'Home' && e.ctrlKey) {
            e.preventDefault();
            window.scrollTo({
                top: 0,
                behavior: 'smooth'
            });
        }
    });
    
    // Performance Monitoring
    if ('performance' in window) {
        window.addEventListener('load', function() {
            const perfData = window.performance.timing;
            const pageLoadTime = perfData.loadEventEnd - perfData.navigationStart;
            console.log('Page load time:', pageLoadTime + 'ms');
        });
    }
    
    // Console Welcome Message
    console.log('%c OMEGAMON on z/OS - Systems Programming Guide ', 
                'background: #0062FF; color: white; font-size: 16px; padding: 10px;');
    console.log('%c Created by zSYSPROG ', 
                'background: #2D2D2D; color: white; font-size: 12px; padding: 5px;');
    
});
