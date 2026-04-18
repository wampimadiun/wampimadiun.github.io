import re
import os

css_block = '''/* =============================================
           EFEK HOVER ANIMASI NEON KELILING
           ============================================= */
        @property --animate-angle {
            syntax: "<angle>";
            inherits: false;
            initial-value: 0deg;
        }

        .app-card {
            border: 4px solid transparent !important;
        }
        
        .app-card:hover {
            animation: rotateNeon 3s linear infinite, glowPulse 1.5s ease-in-out infinite alternate;
            z-index: 20;
        }
        
        @keyframes rotateNeon {
            to { --animate-angle: 360deg; }
        }
        
        @keyframes glowPulse {
            0% { box-shadow: 0 0 10px var(--neon-glow); }
            100% { box-shadow: 0 0 25px var(--neon-glow), 0 0 45px var(--neon-glow); }
        }

        /* Warna tema per kartu (Unik dan Profesional) */
        
        .app-card.theme-green  { 
            --theme-color-1: #00b894; --theme-color-2: #00cec9; --neon-glow: #00ffcc;
            background: linear-gradient(135deg, var(--theme-color-1), var(--theme-color-2)) padding-box,
                        conic-gradient(from var(--animate-angle), var(--theme-color-1) 0%, transparent 20%, transparent 80%, var(--neon-glow) 100%) border-box;
        }
        .app-card.theme-green  .app-card-left { background: rgba(255,255,255,0.15); }

        .app-card.theme-red    { 
            --theme-color-1: #e74c3c; --theme-color-2: #c0392b; --neon-glow: #ff7675;
            background: linear-gradient(135deg, var(--theme-color-1), var(--theme-color-2)) padding-box,
                        conic-gradient(from var(--animate-angle), var(--theme-color-1) 0%, transparent 20%, transparent 80%, var(--neon-glow) 100%) border-box;
        }
        .app-card.theme-red    .app-card-left { background: rgba(255,255,255,0.15); }

        .app-card.theme-blue   { 
            --theme-color-1: #0984e3; --theme-color-2: #74b9ff; --neon-glow: #81ecec;
            background: linear-gradient(135deg, var(--theme-color-1), var(--theme-color-2)) padding-box,
                        conic-gradient(from var(--animate-angle), var(--theme-color-1) 0%, transparent 20%, transparent 80%, var(--neon-glow) 100%) border-box;
        }
        .app-card.theme-blue   .app-card-left { background: rgba(255,255,255,0.15); }

        .app-card.theme-yellow   { 
            --theme-color-1: #f39c12; --theme-color-2: #f1c40f; --neon-glow: #ffeaa7;
            background: linear-gradient(135deg, var(--theme-color-1), var(--theme-color-2)) padding-box,
                        conic-gradient(from var(--animate-angle), var(--theme-color-1) 0%, transparent 20%, transparent 80%, var(--neon-glow) 100%) border-box;
        }
        .app-card.theme-yellow   .app-card-left { background: rgba(255,255,255,0.15); }

        .app-card.theme-purple   { 
            --theme-color-1: #8e44ad; --theme-color-2: #9b59b6; --neon-glow: #e056fd;
            background: linear-gradient(135deg, var(--theme-color-1), var(--theme-color-2)) padding-box,
                        conic-gradient(from var(--animate-angle), var(--theme-color-1) 0%, transparent 20%, transparent 80%, var(--neon-glow) 100%) border-box;
        }
        .app-card.theme-purple   .app-card-left { background: rgba(255,255,255,0.15); }

        .app-card.theme-pink   { 
            --theme-color-1: #fd79a8; --theme-color-2: #e84393; --neon-glow: #ff9ff3;
            background: linear-gradient(135deg, var(--theme-color-1), var(--theme-color-2)) padding-box,
                        conic-gradient(from var(--animate-angle), var(--theme-color-1) 0%, transparent 20%, transparent 80%, var(--neon-glow) 100%) border-box;
        }
        .app-card.theme-pink   .app-card-left { background: rgba(255,255,255,0.15); }

        .app-card.theme-orange { 
            --theme-color-1: #e67e22; --theme-color-2: #d35400; --neon-glow: #ffbe76;
            background: linear-gradient(135deg, var(--theme-color-1), var(--theme-color-2)) padding-box,
                        conic-gradient(from var(--animate-angle), var(--theme-color-1) 0%, transparent 20%, transparent 80%, var(--neon-glow) 100%) border-box;
        }
        .app-card.theme-orange .app-card-left { background: rgba(255,255,255,0.15); }

        .app-card.theme-cyan { 
            --theme-color-1: #0abde3; --theme-color-2: #48dbfb; --neon-glow: #c8d6e5;
            background: linear-gradient(135deg, var(--theme-color-1), var(--theme-color-2)) padding-box,
                        conic-gradient(from var(--animate-angle), var(--theme-color-1) 0%, transparent 20%, transparent 80%, var(--neon-glow) 100%) border-box;
        }
        .app-card.theme-cyan .app-card-left { background: rgba(255,255,255,0.15); }

        .app-card.theme-teal { 
            --theme-color-1: #16a085; --theme-color-2: #1abc9c; --neon-glow: #55efc4;
            background: linear-gradient(135deg, var(--theme-color-1), var(--theme-color-2)) padding-box,
                        conic-gradient(from var(--animate-angle), var(--theme-color-1) 0%, transparent 20%, transparent 80%, var(--neon-glow) 100%) border-box;
        }
        .app-card.theme-teal .app-card-left { background: rgba(255,255,255,0.15); }
'''

files_to_update = [
    ('rumahkelas1.html', ['theme-blue', 'theme-red', 'theme-yellow']),
    ('rumahkelas4.html', ['theme-green', 'theme-orange']),
    ('rumahkelas5.html', ['theme-teal', 'theme-pink']),
    ('rumahkelas6.html', ['theme-purple', 'theme-cyan']),
    ('rumahbahasa.html', ['theme-blue', 'theme-yellow']),
    ('Karturobotnenek.html', ['theme-orange', 'theme-teal']),
]

for filename, themes in files_to_update:
    filepath = os.path.join('c:/Users/User/Desktop/GAME IFP', filename)
    with open(filepath, 'r', encoding='utf-8') as f:
        html = f.read()
    
    # Replace CSS
    html = re.sub(r'/\* Warna tema per kartu \*/.*?(?=/\* =*[\r\n]+ *RESPONSIF)', css_block + '\n        ', html, flags=re.DOTALL)
    
    # Generate unique class updates
    matches = re.findall(r'class="app-card theme-[a-z]+[^\"]*"', html)
    for i, match in enumerate(matches):
        if i < len(themes):
            new_class = 'class="app-card ' + themes[i] + ' h-full"'
            if "h-full" not in match and "rumahkelas1" in filename:
                new_class = 'class="app-card ' + themes[i] + '"'
            html = html.replace(match, new_class, 1)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f'Updated {filename}')
