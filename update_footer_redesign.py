import os
import re

NEW_FOOTER = '''<footer class="bg-surface-container-high dark:bg-[#0c0502] w-full pt-16 pb-12 border-t border-outline-variant/20 dark:border-white/10 relative overflow-hidden">
    <!-- Decorative background elements -->
    <div class="absolute top-0 left-0 w-full h-1 bg-gradient-to-r from-transparent via-primary-container dark:via-primary-fixed to-transparent opacity-50"></div>
    <div class="absolute -bottom-32 -right-32 w-96 h-96 bg-primary-container/10 dark:bg-primary-fixed/5 rounded-full blur-3xl pointer-events-none"></div>
    <div class="absolute top-10 -left-20 w-72 h-72 bg-secondary-container/10 dark:bg-secondary-fixed/5 rounded-full blur-3xl pointer-events-none"></div>

    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-12 gap-8 px-margin-safe max-w-[1200px] mx-auto relative z-10">
        <!-- Brand & Tagline & Social (Col span 4) -->
        <div class="lg:col-span-4 flex flex-col items-start space-y-4">
            <a href="index.html" class="flex items-center gap-3 origin-left rtl:origin-right hover:scale-105 transition-transform duration-300">
                <span class="material-symbols-outlined text-3xl text-primary dark:text-primary-fixed">menu_book</span>
                <span class="font-bold tracking-tight text-on-surface dark:text-white text-[22px]" style="font-family:'Playfair Display',serif">Book Haven</span>
            </a>
            <p class="font-body-md text-on-surface-variant dark:text-surface-variant/80 max-w-sm">
                A sanctuary for slow reading, curated literature, and meaningful community discussions.
            </p>
            <div class="flex gap-3 pt-2">
                <!-- Social Icons -->
                <a href="#" class="w-10 h-10 rounded-full bg-surface-container dark:bg-transparent border border-outline-variant/30 dark:border-white/20 flex items-center justify-center text-on-surface-variant dark:text-[#fdfdf9] hover:bg-primary-container hover:text-on-primary-container dark:hover:bg-primary-fixed dark:hover:text-on-primary-fixed transition-all duration-300 shadow-sm hover:shadow-md hover:-translate-y-1" aria-label="Facebook">
                    <svg class="w-[18px] h-[18px] fill-current" viewBox="0 0 24 24"><path d="M24 12.073c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.99 4.388 10.954 10.125 11.854v-8.385H7.078v-3.469h3.047V9.43c0-3.007 1.792-4.669 4.533-4.669 1.312 0 2.686.235 2.686.235v2.953H15.83c-1.491 0-1.956.925-1.956 1.874v2.25h3.328l-.532 3.469h-2.796v8.385C19.612 23.027 24 18.062 24 12.073z"/></svg>
                </a>
                <a href="#" class="w-10 h-10 rounded-full bg-surface-container dark:bg-transparent border border-outline-variant/30 dark:border-white/20 flex items-center justify-center text-on-surface-variant dark:text-[#fdfdf9] hover:bg-primary-container hover:text-on-primary-container dark:hover:bg-primary-fixed dark:hover:text-on-primary-fixed transition-all duration-300 shadow-sm hover:shadow-md hover:-translate-y-1" aria-label="X (Twitter)">
                    <svg class="w-[18px] h-[18px] fill-current" viewBox="0 0 24 24"><path d="M18.901 1.153h3.68l-8.04 9.19L24 22.846h-7.406l-5.8-7.584-6.638 7.584H.474l8.6-9.83L0 1.154h7.594l5.243 6.932ZM17.61 20.644h2.039L6.486 3.24H4.298Z"/></svg>
                </a>
                <a href="#" class="w-10 h-10 rounded-full bg-surface-container dark:bg-transparent border border-outline-variant/30 dark:border-white/20 flex items-center justify-center text-on-surface-variant dark:text-[#fdfdf9] hover:bg-primary-container hover:text-on-primary-container dark:hover:bg-primary-fixed dark:hover:text-on-primary-fixed transition-all duration-300 shadow-sm hover:shadow-md hover:-translate-y-1" aria-label="Instagram">
                    <svg class="w-[18px] h-[18px] fill-current" viewBox="0 0 24 24"><path d="M12 2.163c3.204 0 3.584.012 4.85.07 3.252.148 4.771 1.691 4.919 4.919.058 1.265.069 1.645.069 4.849 0 3.205-.012 3.584-.069 4.849-.149 3.225-1.664 4.771-4.919 4.919-1.266.058-1.644.07-4.85.07-3.204 0-3.584-.012-4.849-.07-3.26-.149-4.771-1.699-4.919-4.92-.058-1.265-.07-1.644-.07-4.849 0-3.204.013-3.583.07-4.849.149-3.227 1.664-4.771 4.919-4.919 1.266-.057 1.645-.069 4.849-.069zM12 0C8.741 0 8.333.014 7.053.072 2.695.272.273 2.69.073 7.052.014 8.333 0 8.741 0 12c0 3.259.014 3.668.072 4.948.2 4.358 2.618 6.78 6.98 6.98C8.333 23.986 8.741 24 12 24c3.259 0 3.668-.014 4.948-.072 4.354-.2 6.782-2.618 6.979-6.98.059-1.28.073-1.689.073-4.948 0-3.259-.014-3.667-.072-4.947-.196-4.354-2.617-6.78-6.979-6.98C15.668.014 15.259 0 12 0zm0 5.838a6.162 6.162 0 100 12.324 6.162 6.162 0 000-12.324zM12 16a4 4 0 110-8 4 4 0 010 8zm6.406-11.845a1.44 1.44 0 100 2.881 1.44 1.44 0 000-2.881z"/></svg>
                </a>
                <a href="#" class="w-10 h-10 rounded-full bg-surface-container dark:bg-transparent border border-outline-variant/30 dark:border-white/20 flex items-center justify-center text-on-surface-variant dark:text-[#fdfdf9] hover:bg-primary-container hover:text-on-primary-container dark:hover:bg-primary-fixed dark:hover:text-on-primary-fixed transition-all duration-300 shadow-sm hover:shadow-md hover:-translate-y-1" aria-label="LinkedIn">
                    <svg class="w-[18px] h-[18px] fill-current" viewBox="0 0 24 24"><path d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"/></svg>
                </a>
            </div>
        </div>

        <!-- Navigation (Col span 2) -->
        <div class="lg:col-span-2">
            <h4 class="font-headline-sm text-title-md font-semibold text-on-surface dark:text-white mb-4 border-b border-outline-variant/30 dark:border-white/10 pb-2 inline-block">Explore</h4>
            <ul class="flex flex-col space-y-3">
                <li><a href="index.html" class="font-label-sm text-body-md text-on-surface-variant dark:text-surface-variant/80 hover:text-primary dark:hover:text-primary-fixed transition-colors duration-300 flex items-center gap-2 group"><span class="w-0 h-[2px] bg-primary dark:bg-primary-fixed transition-all duration-300 group-hover:w-3"></span> Home</a></li>
                <li><a href="home2.html" class="font-label-sm text-body-md text-on-surface-variant dark:text-surface-variant/80 hover:text-primary dark:hover:text-primary-fixed transition-colors duration-300 flex items-center gap-2 group"><span class="w-0 h-[2px] bg-primary dark:bg-primary-fixed transition-all duration-300 group-hover:w-3"></span> Home 2</a></li>
                <li><a href="about.html" class="font-label-sm text-body-md text-on-surface-variant dark:text-surface-variant/80 hover:text-primary dark:hover:text-primary-fixed transition-colors duration-300 flex items-center gap-2 group"><span class="w-0 h-[2px] bg-primary dark:bg-primary-fixed transition-all duration-300 group-hover:w-3"></span> About Us</a></li>
                <li><a href="books.html" class="font-label-sm text-body-md text-on-surface-variant dark:text-surface-variant/80 hover:text-primary dark:hover:text-primary-fixed transition-colors duration-300 flex items-center gap-2 group"><span class="w-0 h-[2px] bg-primary dark:bg-primary-fixed transition-all duration-300 group-hover:w-3"></span> Our Library</a></li>
            </ul>
        </div>

        <!-- Community (Col span 2) -->
        <div class="lg:col-span-2">
            <h4 class="font-headline-sm text-title-md font-semibold text-on-surface dark:text-white mb-4 border-b border-outline-variant/30 dark:border-white/10 pb-2 inline-block">Community</h4>
            <ul class="flex flex-col space-y-3">
                <li><a href="discussions.html" class="font-label-sm text-body-md text-on-surface-variant dark:text-surface-variant/80 hover:text-primary dark:hover:text-primary-fixed transition-colors duration-300 flex items-center gap-2 group"><span class="w-0 h-[2px] bg-primary dark:bg-primary-fixed transition-all duration-300 group-hover:w-3"></span> Discussions</a></li>
                <li><a href="blog.html" class="font-label-sm text-body-md text-on-surface-variant dark:text-surface-variant/80 hover:text-primary dark:hover:text-primary-fixed transition-colors duration-300 flex items-center gap-2 group"><span class="w-0 h-[2px] bg-primary dark:bg-primary-fixed transition-all duration-300 group-hover:w-3"></span> Blog & News</a></li>
                <li><a href="dashboard.html" class="font-label-sm text-body-md text-on-surface-variant dark:text-surface-variant/80 hover:text-primary dark:hover:text-primary-fixed transition-colors duration-300 flex items-center gap-2 group"><span class="w-0 h-[2px] bg-primary dark:bg-primary-fixed transition-all duration-300 group-hover:w-3"></span> Dashboard</a></li>
                <li><a href="register.html" class="font-label-sm text-body-md text-on-surface-variant dark:text-surface-variant/80 hover:text-primary dark:hover:text-primary-fixed transition-colors duration-300 flex items-center gap-2 group"><span class="w-0 h-[2px] bg-primary dark:bg-primary-fixed transition-all duration-300 group-hover:w-3"></span> Join Club</a></li>
            </ul>
        </div>

        <!-- Newsletter (Col span 4) -->
        <div class="lg:col-span-4">
            <h4 class="font-headline-sm text-title-md font-semibold text-on-surface dark:text-white mb-4 border-b border-outline-variant/30 dark:border-white/10 pb-2 inline-block">Stay Updated</h4>
            <p class="font-body-md text-on-surface-variant dark:text-surface-variant/80 mb-4">Subscribe to our newsletter for curated reading lists and event updates.</p>
            <div class="flex flex-col gap-2 mb-6">
                <div class="relative group">
                    <input type="email" placeholder="Enter your email" class="w-full bg-surface-container dark:bg-dark-surface border border-outline-variant/50 dark:border-white/20 rounded-lg px-4 py-3 font-body-md text-on-surface dark:text-white focus:outline-none focus:border-primary dark:focus:border-primary-fixed transition-colors" />
                    <button class="absolute right-1 top-1 bottom-1 px-3 bg-primary-container dark:bg-primary-fixed text-on-primary-container dark:text-on-primary-fixed rounded-md hover:opacity-90 transition-opacity" aria-label="Subscribe">
                        <span class="material-symbols-outlined text-sm pt-1">arrow_forward</span>
                    </button>
                </div>
            </div>
            
            <div class="flex flex-wrap gap-x-6 gap-y-2">
                <a class="font-label-sm text-label-sm text-on-surface-variant dark:text-surface-variant/60 hover:text-primary dark:hover:text-primary-fixed transition-colors duration-300" href="#">Privacy Policy</a>
                <a class="font-label-sm text-label-sm text-on-surface-variant dark:text-surface-variant/60 hover:text-primary dark:hover:text-primary-fixed transition-colors duration-300" href="#">Terms of Service</a>
                <a class="font-label-sm text-label-sm text-on-surface-variant dark:text-surface-variant/60 hover:text-primary dark:hover:text-primary-fixed transition-colors duration-300" href="#">Cookie Policy</a>
            </div>
        </div>
    </div>

    <!-- Copyright Bar -->
    <div class="mt-12 pt-6 border-t border-outline-variant/20 dark:border-white/10 text-center relative z-10 px-margin-safe max-w-[1200px] mx-auto flex flex-col md:flex-row justify-between items-center gap-4">
        <p class="font-body-sm text-label-md text-on-surface-variant dark:text-surface-variant/60">
            &copy; 2026 Book Haven. All rights reserved.
        </p>
        <p class="font-body-sm text-label-md text-on-surface-variant dark:text-surface-variant/60 flex items-center gap-1">
            Made with <span class="material-symbols-outlined text-xs text-error">favorite</span> by fellow readers
        </p>
    </div>
</footer>'''

footer_pattern = re.compile(r'<footer[\s\S]*?</footer>', re.MULTILINE)

target_files = ['index.html', 'home2.html', 'about.html', 'books.html', 'discussions.html', 'blog.html']

for filename in target_files:
    if os.path.exists(filename):
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()
        
        if footer_pattern.search(content):
            updated_content = footer_pattern.sub(NEW_FOOTER, content)
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(updated_content)
            print(f"Updated footer in {filename}")
