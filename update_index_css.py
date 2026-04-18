import re
import os

css_block = '''/* Warna Tema Google & EFEK NEON KELILING */
        @property --animate-angle-mac {
            syntax: "<angle>";
            inherits: false;
            initial-value: 0deg;
        }

        .mac-3d-card {
            border: 4px solid transparent !important;
        }
        
        .mac-3d-card:hover {
            animation: rotateNeonMac 3s linear infinite, glowPulseMac 1.5s ease-in-out infinite alternate;
            z-index: 25 !important;
        }
        
        @keyframes rotateNeonMac {
            to { --animate-angle-mac: 360deg; }
        }
        
        @keyframes glowPulseMac {
            0% { box-shadow: 0 8px 0 #1b1829, 0 0 10px var(--neon-glow); }
            100% { box-shadow: 0 8px 0 #1b1829, 0 0 25px var(--neon-glow), 0 0 45px var(--neon-glow); }
        }

        /* Tema Vibrant */
        .mac-3d-card.theme-green  { 
            --theme-color-1: #00b894; --neon-glow: #00ffcc;
            background: linear-gradient(135deg, var(--theme-color-1), #009376) padding-box,
                        conic-gradient(from var(--animate-angle-mac), var(--theme-color-1) 0%, transparent 20%, transparent 80%, var(--neon-glow) 100%) border-box;
            box-shadow: 0 8px 0 #009376, 0 15px 25px rgba(0,0,0,0.2); 
        }
        .mac-3d-card.theme-green  .mac-inner { background-color: rgba(0, 147, 118, 0.8); border-color: rgba(255,255,255,0.2); }

        .mac-3d-card.theme-red    { 
            --theme-color-1: #e74c3c; --neon-glow: #ff7675;
            background: linear-gradient(135deg, var(--theme-color-1), #c0392b) padding-box,
                        conic-gradient(from var(--animate-angle-mac), var(--theme-color-1) 0%, transparent 20%, transparent 80%, var(--neon-glow) 100%) border-box;
            box-shadow: 0 8px 0 #c0392b, 0 15px 25px rgba(0,0,0,0.2); 
        }
        .mac-3d-card.theme-red    .mac-inner { background-color: rgba(192, 57, 43, 0.8); border-color: rgba(255,255,255,0.2); }

        .mac-3d-card.theme-yellow { 
            --theme-color-1: #f39c12; --neon-glow: #ffeaa7;
            background: linear-gradient(135deg, var(--theme-color-1), #e67e22) padding-box,
                        conic-gradient(from var(--animate-angle-mac), var(--theme-color-1) 0%, transparent 20%, transparent 80%, var(--neon-glow) 100%) border-box;
            box-shadow: 0 8px 0 #d35400, 0 15px 25px rgba(0,0,0,0.2); 
        }
        .mac-3d-card.theme-yellow .mac-inner { background-color: rgba(230, 126, 34, 0.8); border-color: rgba(255,255,255,0.2); }

        .mac-3d-card.theme-blue   { 
            --theme-color-1: #0984e3; --neon-glow: #81ecec;
            background: linear-gradient(135deg, var(--theme-color-1), #086bb5) padding-box,
                        conic-gradient(from var(--animate-angle-mac), var(--theme-color-1) 0%, transparent 20%, transparent 80%, var(--neon-glow) 100%) border-box;
            box-shadow: 0 8px 0 #086bb5, 0 15px 25px rgba(0,0,0,0.2); 
        }
        .mac-3d-card.theme-blue   .mac-inner { background-color: rgba(8, 107, 181, 0.8); border-color: rgba(255,255,255,0.2); }

        .mac-3d-card.theme-purple { 
            --theme-color-1: #8e44ad; --neon-glow: #e056fd;
            background: linear-gradient(135deg, var(--theme-color-1), #732d91) padding-box,
                        conic-gradient(from var(--animate-angle-mac), var(--theme-color-1) 0%, transparent 20%, transparent 80%, var(--neon-glow) 100%) border-box;
            box-shadow: 0 8px 0 #4834d4, 0 15px 25px rgba(0,0,0,0.2); 
        }
        .mac-3d-card.theme-purple .mac-inner { background-color: rgba(72, 52, 212, 0.8); border-color: rgba(255,255,255,0.2); }
'''

filepath = 'c:/Users/User/Desktop/GAME IFP/index.html'
with open(filepath, 'r', encoding='utf-8') as f:
    html = f.read()

# Replace CSS
html = re.sub(r'/\* Warna Tema Google \*/.*?(?=/\* =*[\r\n]+ *APP CARD)', css_block + '\n        ', html, flags=re.DOTALL)

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(html)
print(f'Updated index.html')
