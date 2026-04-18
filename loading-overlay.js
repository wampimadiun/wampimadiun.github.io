document.addEventListener('DOMContentLoaded', function() {
    const style = document.createElement('style');
    style.innerHTML = `
        #silebah-universal-loader {
            position: fixed;
            top: 0; left: 0; width: 100vw; height: 100vh;
            background-color: #fef3c7; /* Warna krem lembut */
            z-index: 2147483647; /* Maksimal z-index */
            display: flex; flex-direction: column;
            justify-content: center; align-items: center;
            transition: opacity 0.4s cubic-bezier(0.4, 0, 0.2, 1);
            pointer-events: all;
            opacity: 1; /* Start visible */
        }
        .dark #silebah-universal-loader {
            background-color: #1e293b; /* Warna gelap */
        }
        #silebah-universal-loader.loader-hidden {
            opacity: 0;
            pointer-events: none;
        }
        #silebah-universal-loader img {
            width: 160px;
            height: auto;
            animation: loaderFloat 2s ease-in-out infinite alternate;
            filter: drop-shadow(0 10px 15px rgba(245, 158, 11, 0.4));
        }
        #silebah-universal-loader .loader-text {
            margin-top: 25px;
            font-family: 'Lexend', sans-serif;
            color: #f59e0b;
            font-size: 24px;
            font-weight: 800;
            letter-spacing: 2px;
            animation: loaderPulseText 1.5s ease-in-out infinite alternate;
        }
        @keyframes loaderFloat {
            0% { transform: translateY(0) scale(1); }
            100% { transform: translateY(-20px) scale(1.05); }
        }
        @keyframes loaderPulseText {
            0% { opacity: 0.6; }
            100% { opacity: 1; text-shadow: 0 0 10px rgba(245, 158, 11, 0.5); }
        }
    `;
    document.head.appendChild(style);

    const loaderDiv = document.createElement('div');
    loaderDiv.id = 'silebah-universal-loader';
    loaderDiv.innerHTML = `
        <img src='https://iili.io/BAvjA7V.png' alt='Loading Logo'>
        <div class='loader-text'>MEMUAT...</div>
    `;
    document.documentElement.appendChild(loaderDiv);

    // Hide overlay when page fully loads with a slight delay for aesthetics
    window.addEventListener('load', function() {
        setTimeout(() => {
            loaderDiv.classList.add('loader-hidden');
        }, 350); // Dipercepat menjadi 350ms (sebelumnya 800ms)
    });

    // Show overlay when leaving the page
    window.addEventListener('beforeunload', function() {
        loaderDiv.classList.remove('loader-hidden');
    });

    // Intercept anchor clicks and buttons that look like navigation to force transition
    document.addEventListener('click', function(e) {
        const target = e.target.closest('a, button, .mac-3d-card, .mode-btn, .mode-card');
        if (target) {
            // Ignore links that open in a new tab, as they don't replace the current tab
            if (target.getAttribute('target') === '_blank') {
                return;
            }

            // Check if it actually navigates by examining onclick or href
            const onclick = target.getAttribute('onclick');
            const href = target.getAttribute('href');
            
            // If it seems to be a navigation trigger
            if ((href && href !== '#' && !href.startsWith('javascript:')) || 
                (onclick && (onclick.includes('window.location') || onclick.includes('selectApp') || onclick.includes('goBack') || onclick.includes('history.back')))) {
                
                // We show loader instantly before the browser freezes
                loaderDiv.classList.remove('loader-hidden');
            }
        }
    });

    // Optional: Hide loader quickly if page is restored from bfcache
    window.addEventListener('pageshow', function(event) {
        if (event.persisted) {
            loaderDiv.classList.add('loader-hidden');
        }
    });
});
