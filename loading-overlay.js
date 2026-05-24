// Silesbah Universal Loader - Optimized for Instant Loading
(function() {
    const style = document.createElement('style');
    style.innerHTML = `
        #silebah-universal-loader {
            position: fixed;
            top: 0; left: 0; width: 100vw; height: 100vh;
            background-color: #fef3c7; /* Warna krem lembut */
            z-index: 2147483647; /* Maksimal z-index */
            display: flex; flex-direction: column;
            justify-content: center; align-items: center;
            transition: opacity 0.3s cubic-bezier(0.4, 0, 0.2, 1);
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
        #silebah-universal-loader .loader-text {
            margin-top: 25px;
            font-family: 'Lexend', sans-serif;
            color: #f59e0b;
            font-size: 24px;
            font-weight: 800;
            letter-spacing: 2px;
            animation: loaderPulseText 1.5s ease-in-out infinite alternate;
        }
        @keyframes beeFly {
            0% { transform: translateY(0) rotate(0deg); }
            50% { transform: translateY(-15px) rotate(3deg); }
            100% { transform: translateY(0) rotate(0deg); }
        }
        @keyframes wingFlapLeft {
            0% { transform: rotate(-30deg) scaleY(1); }
            50% { transform: rotate(-10deg) scaleY(0.4); }
            100% { transform: rotate(-30deg) scaleY(1); }
        }
        @keyframes wingFlapRight {
            0% { transform: rotate(30deg) scaleY(1); }
            50% { transform: rotate(10deg) scaleY(0.4); }
            100% { transform: rotate(30deg) scaleY(1); }
        }
        @keyframes loaderPulseText {
            0% { opacity: 0.6; }
            100% { opacity: 1; text-shadow: 0 0 10px rgba(245, 158, 11, 0.5); }
        }
    `;
    
    // Inject style immediately to avoid flash of loader
    if (document.head) {
        document.head.appendChild(style);
    } else {
        document.addEventListener('DOMContentLoaded', () => document.head.appendChild(style));
    }

    const loaderDiv = document.createElement('div');
    loaderDiv.id = 'silebah-universal-loader';
    loaderDiv.innerHTML = `
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" style="width: 140px; height: 140px; animation: beeFly 2s ease-in-out infinite;">
          <!-- Sayap (di belakang tubuh) -->
          <ellipse cx="38" cy="38" rx="14" ry="8" fill="#e0f2fe" stroke="#38bdf8" stroke-width="2" style="transform-origin: 38px 38px; animation: wingFlapLeft 0.15s linear infinite;"/>
          <ellipse cx="62" cy="38" rx="14" ry="8" fill="#e0f2fe" stroke="#38bdf8" stroke-width="2" style="transform-origin: 62px 38px; animation: wingFlapRight 0.15s linear infinite;"/>
          
          <!-- Tubuh Lebah (Garis Kuning-Navy) -->
          <ellipse cx="50" cy="55" rx="18" ry="22" fill="#fbbf24" stroke="#ca8a04" stroke-width="2.5"/>
          <path d="M34.5 48.5 Q50 53.5 65.5 48.5" stroke="#1e293b" stroke-width="4.5" fill="none"/>
          <path d="M32 58 Q50 63 68 58" stroke="#1e293b" stroke-width="4.5" fill="none"/>
          <path d="M34.5 67.5 Q50 72.5 65.5 67.5" stroke="#1e293b" stroke-width="4.5" fill="none"/>
          
          <!-- Antena -->
          <path d="M43 35 Q38 25 32 27" stroke="#1e293b" stroke-width="2" fill="none" stroke-linecap="round"/>
          <circle cx="32" cy="27" r="2.5" fill="#1e293b"/>
          <path d="M57 35 Q62 25 68 27" stroke="#1e293b" stroke-width="2" fill="none" stroke-linecap="round"/>
          <circle cx="68" cy="27" r="2.5" fill="#1e293b"/>
          
          <!-- Mata Ceria -->
          <circle cx="43" cy="46" r="3.5" fill="#1e293b"/>
          <circle cx="44.5" cy="44.5" r="1" fill="#fff"/>
          <circle cx="57" cy="46" r="3.5" fill="#1e293b"/>
          <circle cx="58.5" cy="44.5" r="1" fill="#fff"/>
          
          <!-- Pipi Merona -->
          <circle cx="38" cy="51" r="3" fill="#f43f5e" opacity="0.6"/>
          <circle cx="62" cy="51" r="3" fill="#f43f5e" opacity="0.6"/>
          
          <!-- Senyuman Manis -->
          <path d="M47 51.5 Q50 54.5 53 51.5" stroke="#1e293b" stroke-width="2" fill="none" stroke-linecap="round"/>
          
          <!-- Sengat Lebah Kecil -->
          <polygon points="50,77 46,84 54,84" fill="#1e293b"/>
        </svg>
        <div class='loader-text'>MEMUAT...</div>
    `;
    
    // Inject loader immediately to documentElement
    document.documentElement.appendChild(loaderDiv);

    // Hide loader overlay as soon as DOM becomes interactive to make page load ultra fast!
    const hideLoader = () => {
        setTimeout(() => {
            loaderDiv.classList.add('loader-hidden');
        }, 100); // 100ms delay to allow final visual render
    };

    if (document.readyState === 'complete' || document.readyState === 'interactive') {
        hideLoader();
    } else {
        document.addEventListener('DOMContentLoaded', hideLoader);
        // Backup
        window.addEventListener('load', hideLoader);
    }

    // Show overlay when leaving the page
    window.addEventListener('beforeunload', function() {
        loaderDiv.classList.remove('loader-hidden');
    });

    // Intercept anchor clicks and buttons that look like navigation to force transition
    document.addEventListener('click', function(e) {
        const target = e.target.closest('a, button, .app-card, .mac-3d-card, .mode-btn, .mode-card');
        if (target) {
            // Ignore links that open in a new tab
            if (target.getAttribute('target') === '_blank') {
                return;
            }

            const onclick = target.getAttribute('onclick');
            const href = target.getAttribute('href');
            
            if ((href && href !== '#' && !href.startsWith('javascript:')) || 
                (onclick && (onclick.includes('window.location') || onclick.includes('selectApp') || onclick.includes('goBack') || onclick.includes('history.back')))) {
                
                // Show loader instantly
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
})();

