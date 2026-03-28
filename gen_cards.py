import os

CARDS_SVG = {}

# ── HELPER FUNCTIONS ────────────────────────────────────────────────────────
def card_wrap(num_roman, title, verse_ref, num_display, body_svg):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 280 480" width="280" height="480">
  <rect width="280" height="480" fill="#FFF8EE" rx="6"/>
  <rect x="5" y="5" width="270" height="470" fill="none" stroke="#8B6914" stroke-width="2.5" rx="5"/>
  <rect x="11" y="11" width="258" height="458" fill="none" stroke="#8B6914" stroke-width="1" rx="3" opacity="0.4"/>
  <rect x="5" y="5" width="270" height="46" fill="#8B0000" rx="5"/>
  <rect x="5" y="40" width="270" height="11" fill="#8B0000"/>
  <text x="140" y="33" text-anchor="middle" font-family="Georgia,serif" font-size="15" font-weight="bold" fill="#FFD700" letter-spacing="2">{title}</text>
  <text x="18" y="70" font-family="serif" font-size="11" fill="#B8860B" opacity="0.7">✦</text>
  <text x="252" y="70" font-family="serif" font-size="11" fill="#B8860B" opacity="0.7">✦</text>
{body_svg}
  <text x="140" y="442" text-anchor="middle" font-family="Georgia,serif" font-size="9" fill="#8B0000" font-style="italic">{verse_ref}</text>
  <text x="140" y="462" text-anchor="middle" font-family="Georgia,serif" font-size="11" fill="#B8860B">✦ {num_roman} ✦</text>
  <text x="18" y="430" font-family="serif" font-size="10" fill="#B8860B" opacity="0.5">✦</text>
  <text x="250" y="430" font-family="serif" font-size="10" fill="#B8860B" opacity="0.5">✦</text>
</svg>'''

# pillars helper
def pillars():
    return '''  <rect x="28" y="140" width="24" height="155" fill="#1B3A6B" stroke="#0F2870" stroke-width="1"/>
  <rect x="22" y="132" width="36" height="14" fill="#1B3A6B" rx="2"/>
  <rect x="22" y="293" width="36" height="10" fill="#1B3A6B" rx="1"/>
  <line x1="36" y1="146" x2="36" y2="293" stroke="#2A4F8F" stroke-width="1.2"/>
  <line x1="43" y1="146" x2="43" y2="293" stroke="#2A4F8F" stroke-width="1.2"/>
  <line x1="50" y1="146" x2="50" y2="293" stroke="#2A4F8F" stroke-width="1.2"/>
  <rect x="228" y="140" width="24" height="155" fill="#1B3A6B" stroke="#0F2870" stroke-width="1"/>
  <rect x="222" y="132" width="36" height="14" fill="#1B3A6B" rx="2"/>
  <rect x="222" y="293" width="36" height="10" fill="#1B3A6B" rx="1"/>
  <line x1="232" y1="146" x2="232" y2="293" stroke="#2A4F8F" stroke-width="1.2"/>
  <line x1="239" y1="146" x2="239" y2="293" stroke="#2A4F8F" stroke-width="1.2"/>
  <line x1="246" y1="146" x2="246" y2="293" stroke="#2A4F8F" stroke-width="1.2"/>'''

def ground():
    return '''  <path d="M14 350 Q140 336 266 348 L266 418 L14 418 Z" fill="#3A7A20" stroke="#2E6318" stroke-width="1"/>'''

def figure_standing(cx, color="#1B3A6B", skin="#D4A574", hair="#6B3A00"):
    # head, hair, face, body, arms at sides
    hx, hy = cx, 0
    return f'''  <ellipse cx="{cx}" cy="230" rx="16" ry="18" fill="{skin}" stroke="#5A3010" stroke-width="1.5"/>
  <path d="M{cx-16} 222 Q{cx-12} 207 {cx} 205 Q{cx+12} 207 {cx+16} 222" fill="{hair}" stroke="{hair}" stroke-width="1"/>
  <circle cx="{cx-5}" cy="228" r="2" fill="#5A3010"/>
  <circle cx="{cx+5}" cy="228" r="2" fill="#5A3010"/>
  <path d="M{cx-4} 236 Q{cx} 240 {cx+4} 236" fill="none" stroke="#5A3010" stroke-width="1.2"/>
  <path d="M{cx-16} 248 Q{cx-18} 295 {cx-20} 340 L{cx+20} 340 Q{cx+18} 295 {cx+16} 248 Z" fill="{color}" stroke="{color}" stroke-width="1"/>'''

def hand_clear(x, y, direction=1):
    # direction: 1=right-facing, -1=left-facing
    d = direction
    return f'''  <path d="M{x} {y} Q{x+d*8} {y-5} {x+d*16} {y} Q{x+d*20} {y+5} {x+d*18} {y+12} Q{x+d*10} {y+18} {x} {y+15} Q{x-d*4} {y+8} {x} {y}Z" fill="#D4A574" stroke="#5A3010" stroke-width="1.5"/>
  <line x1="{x+d*8}" y1="{y}" x2="{x+d*9}" y2="{y+13}" stroke="#5A3010" stroke-width="0.8"/>
  <line x1="{x+d*14}" y1="{y+1}" x2="{x+d*14}" y2="{y+12}" stroke="#5A3010" stroke-width="0.8"/>'''

def stars_scattered():
    return '''  <text x="55" y="105" font-family="serif" font-size="10" fill="#B8860B" opacity="0.6">✦</text>
  <text x="210" y="105" font-family="serif" font-size="10" fill="#B8860B" opacity="0.6">✦</text>
  <text x="38" y="160" font-family="serif" font-size="8" fill="#B8860B" opacity="0.5">✦</text>
  <text x="228" y="160" font-family="serif" font-size="8" fill="#B8860B" opacity="0.5">✦</text>'''

# ── CARD 01 — LA SABIDURÍA ──────────────────────────────────────────────────
body = '''  <!-- Rays -->
  <g stroke="#B8860B" stroke-width="1.2" opacity="0.5">
    <line x1="140" y1="68" x2="140" y2="82"/><line x1="162" y1="72" x2="170" y2="82"/>
    <line x1="178" y1="82" x2="188" y2="90"/><line x1="118" y1="72" x2="110" y2="82"/>
    <line x1="102" y1="82" x2="92" y2="90"/>
  </g>
  <!-- Flame -->
  <path d="M140 90 C150 110 166 126 158 152 C153 167 140 172 140 172 C140 172 127 167 122 152 C114 126 130 110 140 90Z" fill="#CC2200" stroke="#8B0000" stroke-width="1.5"/>
  <path d="M140 108 C147 122 155 136 151 151 C148 160 140 164 140 164 C140 164 132 160 129 151 C125 136 133 122 140 108Z" fill="#FF7700" opacity="0.85"/>
  <path d="M140 125 C143 134 146 143 144 151 C143 156 140 159 140 159 C140 159 137 156 136 151 C134 143 137 134 140 125Z" fill="#FFD700" opacity="0.8"/>
  <!-- Chalice -->
  <path d="M108 172 Q106 162 120 159 L160 159 Q174 162 172 172 L165 202 Q140 210 115 202 Z" fill="#B8860B" stroke="#8B6914" stroke-width="1.5"/>
  <rect x="134" y="202" width="12" height="20" fill="#8B6914" stroke="#6B4F10" stroke-width="1"/>
  <path d="M116 222 L164 222 L166 230 L114 230 Z" fill="#8B6914" stroke="#6B4F10" stroke-width="1"/>
  <!-- Open Book -->
  <path d="M68 262 L140 248 L212 262 L212 312 L140 298 L68 312 Z" fill="#F5F0E0" stroke="#8B6914" stroke-width="1.5"/>
  <line x1="140" y1="248" x2="140" y2="298" stroke="#8B0000" stroke-width="2"/>
  <line x1="78" y1="267" x2="137" y2="254" stroke="#C0A882" stroke-width="0.9"/>
  <line x1="78" y1="274" x2="137" y2="261" stroke="#C0A882" stroke-width="0.9"/>
  <line x1="78" y1="281" x2="137" y2="268" stroke="#C0A882" stroke-width="0.9"/>
  <line x1="78" y1="288" x2="137" y2="275" stroke="#C0A882" stroke-width="0.9"/>
  <line x1="143" y1="254" x2="202" y2="267" stroke="#C0A882" stroke-width="0.9"/>
  <line x1="143" y1="261" x2="202" y2="274" stroke="#C0A882" stroke-width="0.9"/>
  <line x1="143" y1="268" x2="202" y2="281" stroke="#C0A882" stroke-width="0.9"/>
  <line x1="143" y1="275" x2="202" y2="288" stroke="#C0A882" stroke-width="0.9"/>
  <!-- Pillars -->
  <rect x="28" y="148" width="24" height="130" fill="#1B3A6B" stroke="#0F2870" stroke-width="1"/>
  <rect x="22" y="140" width="36" height="14" fill="#1B3A6B" rx="2"/>
  <rect x="22" y="276" width="36" height="10" fill="#1B3A6B" rx="1"/>
  <line x1="36" y1="154" x2="36" y2="276" stroke="#2A4F8F" stroke-width="1.2"/>
  <line x1="43" y1="154" x2="43" y2="276" stroke="#2A4F8F" stroke-width="1.2"/>
  <line x1="50" y1="154" x2="50" y2="276" stroke="#2A4F8F" stroke-width="1.2"/>
  <rect x="228" y="148" width="24" height="130" fill="#1B3A6B" stroke="#0F2870" stroke-width="1"/>
  <rect x="222" y="140" width="36" height="14" fill="#1B3A6B" rx="2"/>
  <rect x="222" y="276" width="36" height="10" fill="#1B3A6B" rx="1"/>
  <line x1="232" y1="154" x2="232" y2="276" stroke="#2A4F8F" stroke-width="1.2"/>
  <line x1="239" y1="154" x2="239" y2="276" stroke="#2A4F8F" stroke-width="1.2"/>
  <line x1="246" y1="154" x2="246" y2="276" stroke="#2A4F8F" stroke-width="1.2"/>
  <!-- Hands holding book - very clear -->
  <path d="M68 320 Q64 308 72 302 Q82 296 92 302 Q100 296 108 302 Q116 296 122 304 Q126 298 130 307 Q133 315 129 322 Q120 330 98 328 Q76 326 68 320Z" fill="#D4A574" stroke="#5A3010" stroke-width="1.5"/>
  <line x1="92" y1="302" x2="94" y2="320" stroke="#5A3010" stroke-width="1"/>
  <line x1="108" y1="302" x2="109" y2="318" stroke="#5A3010" stroke-width="1"/>
  <line x1="122" y1="304" x2="122" y2="318" stroke="#5A3010" stroke-width="1"/>
  <path d="M212 320 Q216 308 208 302 Q198 296 188 302 Q180 296 172 302 Q164 296 158 304 Q154 298 150 307 Q147 315 151 322 Q160 330 182 328 Q204 326 212 320Z" fill="#D4A574" stroke="#5A3010" stroke-width="1.5"/>
  <line x1="188" y1="302" x2="186" y2="320" stroke="#5A3010" stroke-width="1"/>
  <line x1="172" y1="302" x2="171" y2="318" stroke="#5A3010" stroke-width="1"/>
  <line x1="158" y1="304" x2="158" y2="318" stroke="#5A3010" stroke-width="1"/>
  <path d="M14 345 Q140 330 266 342 L266 418 L14 418 Z" fill="#3A7A20" stroke="#2E6318" stroke-width="1"/>
  <text x="55" y="108" font-family="serif" font-size="10" fill="#B8860B" opacity="0.6">✦</text>
  <text x="210" y="108" font-family="serif" font-size="10" fill="#B8860B" opacity="0.6">✦</text>'''

CARDS_SVG["01_sabiduria"] = card_wrap("I","LA SABIDURÍA","Santiago 1:5","I", body)

# ── CARD 02 — LA GRATITUD ───────────────────────────────────────────────────
body = '''  <!-- Sun -->
  <circle cx="200" cy="108" r="30" fill="#FFD700" stroke="#FFA500" stroke-width="1.5"/>
  <circle cx="200" cy="108" r="22" fill="#FFE44D"/>
  <circle cx="195" cy="105" r="2.5" fill="#8B6914"/><circle cx="205" cy="105" r="2.5" fill="#8B6914"/>
  <path d="M193 113 Q200 118 207 113" fill="none" stroke="#8B6914" stroke-width="1.5"/>
  <g stroke="#FFA500" stroke-width="2" opacity="0.8">
    <line x1="200" y1="70" x2="200" y2="60"/><line x1="222" y1="79" x2="230" y2="72"/>
    <line x1="234" y1="100" x2="244" y2="98"/><line x1="225" y1="125" x2="233" y2="131"/>
    <line x1="178" y1="79" x2="170" y2="72"/><line x1="166" y1="100" x2="156" y2="98"/>
  </g>
  <!-- Stars -->
  <text x="38" y="108" font-family="serif" font-size="10" fill="#B8860B" opacity="0.6">✦</text>
  <text x="38" y="170" font-family="serif" font-size="8" fill="#B8860B" opacity="0.5">✦</text>
  <text x="228" y="155" font-family="serif" font-size="8" fill="#B8860B" opacity="0.5">✦</text>
  <!-- Figure with nimbus -->
  <circle cx="108" cy="148" r="20" fill="none" stroke="#FFD700" stroke-width="2"/>
  <ellipse cx="108" cy="148" rx="15" ry="17" fill="#D4A574" stroke="#5A3010" stroke-width="1.5"/>
  <path d="M93 141 Q97 125 108 123 Q119 125 123 141" fill="#6B3A00"/>
  <circle cx="103" cy="146" r="2" fill="#5A3010"/><circle cx="113" cy="146" r="2" fill="#5A3010"/>
  <path d="M102 154 Q108 158 114 154" fill="none" stroke="#5A3010" stroke-width="1.2"/>
  <!-- Body blue robe -->
  <path d="M93 165 Q90 220 88 295 L128 295 Q126 220 123 165 Z" fill="#1B3A6B" stroke="#0F2870" stroke-width="1"/>
  <!-- Right arm raised holding grapes -->
  <path d="M123 185 Q148 172 162 160" fill="none" stroke="#1B3A6B" stroke-width="10" stroke-linecap="round"/>
  <ellipse cx="164" cy="158" rx="9" ry="6" fill="#D4A574" stroke="#5A3010" stroke-width="1.2"/>
  <!-- Grape bunch - clear -->
  <g fill="#6B1FA0" stroke="#4A1070" stroke-width="0.8">
    <circle cx="164" cy="135" r="6"/><circle cx="156" cy="142" r="6"/><circle cx="172" cy="142" r="6"/>
    <circle cx="160" cy="151" r="6"/><circle cx="168" cy="151" r="6"/><circle cx="164" cy="160" r="5.5"/>
  </g>
  <line x1="164" y1="129" x2="164" y2="118" stroke="#3A7A20" stroke-width="2"/>
  <path d="M164 122 Q174 114 178 105 Q172 112 164 118" fill="#3A7A20"/>
  <path d="M164 122 Q154 114 150 105 Q156 112 164 118" fill="#3A7A20"/>
  <!-- Left hand open blessing -->
  <path d="M93 195 Q72 188 60 178" fill="none" stroke="#1B3A6B" stroke-width="10" stroke-linecap="round"/>
  <path d="M50 170 Q46 176 48 186 Q52 196 62 197 Q72 198 76 190 Q80 182 76 172 Z" fill="#D4A574" stroke="#5A3010" stroke-width="1.5"/>
  <line x1="52" y1="174" x2="60" y2="194" stroke="#5A3010" stroke-width="0.8"/>
  <line x1="62" y1="172" x2="66" y2="193" stroke="#5A3010" stroke-width="0.8"/>
  <line x1="70" y1="172" x2="72" y2="190" stroke="#5A3010" stroke-width="0.8"/>
  <!-- Basket of fruits -->
  <path d="M85 262 Q82 250 140 246 Q198 250 195 262 L188 298 Q140 306 92 298 Z" fill="#8B6914" stroke="#6B4F10" stroke-width="1.5"/>
  <ellipse cx="140" cy="262" rx="55" ry="8" fill="#B8860B" stroke="#8B6914" stroke-width="1"/>
  <rect x="133" y="298" width="14" height="16" fill="#6B4F10"/>
  <ellipse cx="140" cy="314" rx="20" ry="5" fill="#6B4F10"/>
  <!-- Fruits -->
  <circle cx="120" cy="256" r="14" fill="#CC2200" stroke="#8B0000" stroke-width="1"/>
  <circle cx="142" cy="251" r="13" fill="#FF8800" stroke="#CC5500" stroke-width="1"/>
  <circle cx="162" cy="255" r="12" fill="#8B0000" stroke="#6B0000" stroke-width="1"/>
  <circle cx="131" cy="244" r="10" fill="#3A7A20" stroke="#2E6318" stroke-width="1"/>
  <line x1="120" y1="242" x2="120" y2="234" stroke="#3A7A20" stroke-width="1.5"/>
  <!-- Ground -->
  <path d="M14 330 Q140 315 266 328 L266 418 L14 418 Z" fill="#3A7A20" stroke="#2E6318" stroke-width="1"/>'''
CARDS_SVG["02_gratitud"] = card_wrap("II","LA GRATITUD","1 Tesalonicenses 5:18","II", body)

# ── CARD 03 — EL AMOR ──────────────────────────────────────────────────────
body = '''  <!-- Stars top -->
  <text x="50" y="88" font-family="serif" font-size="12" fill="#B8860B" opacity="0.7">✦</text>
  <text x="215" y="88" font-family="serif" font-size="12" fill="#B8860B" opacity="0.7">✦</text>
  <text x="92" y="78" font-family="serif" font-size="8" fill="#B8860B" opacity="0.5">✦</text>
  <text x="178" y="78" font-family="serif" font-size="8" fill="#B8860B" opacity="0.5">✦</text>
  <!-- Angel -->
  <path d="M140 100 Q115 88 94 97 Q108 106 124 105 Q132 103 138 104Z" fill="#D4A017" stroke="#B8860B" stroke-width="1"/>
  <path d="M140 100 Q165 88 186 97 Q172 106 156 105 Q148 103 142 104Z" fill="#D4A017" stroke="#B8860B" stroke-width="1"/>
  <path d="M140 100 Q112 85 88 95 Q103 104 120 104" fill="#FFE89A" opacity="0.6"/>
  <path d="M140 100 Q168 85 192 95 Q177 104 160 104" fill="#FFE89A" opacity="0.6"/>
  <!-- Wing feathers -->
  <path d="M108 102 Q96 96 88 99" fill="none" stroke="#B8860B" stroke-width="1.2"/>
  <path d="M120 104 Q110 99 102 101" fill="none" stroke="#B8860B" stroke-width="1.2"/>
  <path d="M172 102 Q184 96 192 99" fill="none" stroke="#B8860B" stroke-width="1.2"/>
  <path d="M160 104 Q170 99 178 101" fill="none" stroke="#B8860B" stroke-width="1.2"/>
  <circle cx="140" cy="88" r="20" fill="none" stroke="#FFD700" stroke-width="1.5"/>
  <ellipse cx="140" cy="88" rx="14" ry="15" fill="#D4A574" stroke="#5A3010" stroke-width="1.5"/>
  <path d="M126 81 Q130 68 140 66 Q150 68 154 81" fill="#C8A050"/>
  <circle cx="136" cy="86" r="2" fill="#5A3010"/><circle cx="144" cy="86" r="2" fill="#5A3010"/>
  <path d="M135 94 Q140 98 145 94" fill="none" stroke="#5A3010" stroke-width="1.2"/>
  <!-- Angel body -->
  <path d="M126 103 Q122 122 120 138 L160 138 Q158 122 154 103 Z" fill="#F5F0E0" stroke="#C8A050" stroke-width="1"/>
  <!-- Large red heart -->
  <path d="M140 235 C140 235 82 200 82 167 C82 148 100 138 118 144 C128 148 140 160 140 160 C140 160 152 148 162 144 C180 138 198 148 198 167 C198 200 140 235 140 235Z" fill="#CC2200" stroke="#8B0000" stroke-width="2"/>
  <path d="M140 226 C140 226 96 198 96 171 C96 155 110 148 124 152 C132 155 140 164 140 164 C140 164 148 155 156 152 C170 148 184 155 184 171 C184 198 140 226 140 226Z" fill="#FF3333" opacity="0.5"/>
  <!-- Open book under heart -->
  <path d="M78 252 L140 240 L202 252 L202 292 L140 280 L78 292 Z" fill="#F5F0E0" stroke="#8B6914" stroke-width="1.5"/>
  <line x1="140" y1="240" x2="140" y2="280" stroke="#8B0000" stroke-width="1.5"/>
  <line x1="88" y1="257" x2="137" y2="246" stroke="#C0A882" stroke-width="0.9"/>
  <line x1="88" y1="264" x2="137" y2="253" stroke="#C0A882" stroke-width="0.9"/>
  <line x1="88" y1="271" x2="137" y2="260" stroke="#C0A882" stroke-width="0.9"/>
  <line x1="143" y1="246" x2="192" y2="257" stroke="#C0A882" stroke-width="0.9"/>
  <line x1="143" y1="253" x2="192" y2="264" stroke="#C0A882" stroke-width="0.9"/>
  <line x1="143" y1="260" x2="192" y2="271" stroke="#C0A882" stroke-width="0.9"/>
  <!-- Left figure (woman) -->
  <ellipse cx="72" cy="310" rx="14" ry="16" fill="#D4A574" stroke="#5A3010" stroke-width="1.5"/>
  <path d="M58 302 Q62 288 72 286 Q82 288 86 302" fill="#8B4513"/>
  <circle cx="68" cy="308" r="1.8" fill="#5A3010"/><circle cx="76" cy="308" r="1.8" fill="#5A3010"/>
  <path d="M58 326 Q56 358 54 400 L90 400 Q88 358 86 326 Z" fill="#1B3A6B" stroke="#0F2870" stroke-width="1"/>
  <path d="M86 345 Q104 336 116 328" fill="none" stroke="#1B3A6B" stroke-width="9" stroke-linecap="round"/>
  <ellipse cx="118" cy="326" rx="8" ry="5" fill="#D4A574" stroke="#5A3010" stroke-width="1.2"/>
  <!-- Right figure (man) -->
  <ellipse cx="208" cy="310" rx="14" ry="16" fill="#C8956A" stroke="#5A3010" stroke-width="1.5"/>
  <path d="M194 302 Q198 288 208 286 Q218 288 222 302" fill="#5A3010"/>
  <circle cx="204" cy="308" r="1.8" fill="#5A3010"/><circle cx="212" cy="308" r="1.8" fill="#5A3010"/>
  <path d="M194 326 Q192 358 190 400 L226 400 Q224 358 222 326 Z" fill="#8B6914" stroke="#6B4F10" stroke-width="1"/>
  <path d="M194 345 Q176 336 164 328" fill="none" stroke="#8B6914" stroke-width="9" stroke-linecap="round"/>
  <ellipse cx="162" cy="326" rx="8" ry="5" fill="#C8956A" stroke="#5A3010" stroke-width="1.2"/>
  <!-- Flowers -->
  <circle cx="40" cy="382" r="9" fill="#CC2200" stroke="#8B0000" stroke-width="1"/>
  <circle cx="40" cy="382" r="4" fill="#FFD700"/>
  <line x1="40" y1="391" x2="40" y2="406" stroke="#3A7A20" stroke-width="2"/>
  <circle cx="240" cy="380" r="9" fill="#CC2200" stroke="#8B0000" stroke-width="1"/>
  <circle cx="240" cy="380" r="4" fill="#FFD700"/>
  <line x1="240" y1="389" x2="240" y2="406" stroke="#3A7A20" stroke-width="2"/>
  <path d="M14 338 Q140 323 266 336 L266 418 L14 418 Z" fill="#3A7A20" stroke="#2E6318" stroke-width="1"/>'''
CARDS_SVG["03_amor"] = card_wrap("III","EL AMOR","Juan 13:34","III", body)

# ── CARD 04 — LA JUSTICIA ──────────────────────────────────────────────────
body = '''  <!-- Throne -->
  <rect x="80" y="248" width="120" height="120" fill="#8B6914" stroke="#6B4F10" stroke-width="1.5" rx="3"/>
  <rect x="68" y="238" width="144" height="18" fill="#B8860B" stroke="#8B6914" stroke-width="1" rx="2"/>
  <rect x="73" y="366" width="134" height="12" fill="#B8860B" rx="1"/>
  <rect x="70" y="255" width="18" height="75" fill="#B8860B" rx="2"/>
  <rect x="192" y="255" width="18" height="75" fill="#B8860B" rx="2"/>
  <!-- Pillars -->
  <rect x="28" y="128" width="24" height="180" fill="#1B3A6B" stroke="#0F2870" stroke-width="1"/>
  <rect x="22" y="120" width="36" height="14" fill="#1B3A6B" rx="2"/>
  <rect x="22" y="306" width="36" height="10" fill="#1B3A6B" rx="1"/>
  <line x1="36" y1="134" x2="36" y2="306" stroke="#2A4F8F" stroke-width="1.2"/>
  <line x1="43" y1="134" x2="43" y2="306" stroke="#2A4F8F" stroke-width="1.2"/>
  <line x1="50" y1="134" x2="50" y2="306" stroke="#2A4F8F" stroke-width="1.2"/>
  <rect x="228" y="128" width="24" height="180" fill="#1B3A6B" stroke="#0F2870" stroke-width="1"/>
  <rect x="222" y="120" width="36" height="14" fill="#1B3A6B" rx="2"/>
  <rect x="222" y="306" width="36" height="10" fill="#1B3A6B" rx="1"/>
  <line x1="232" y1="134" x2="232" y2="306" stroke="#2A4F8F" stroke-width="1.2"/>
  <line x1="239" y1="134" x2="239" y2="306" stroke="#2A4F8F" stroke-width="1.2"/>
  <line x1="246" y1="134" x2="246" y2="306" stroke="#2A4F8F" stroke-width="1.2"/>
  <!-- Crimson robe body -->
  <path d="M98 222 Q94 270 90 378 L190 378 Q186 270 182 222 Z" fill="#CC2200" stroke="#8B0000" stroke-width="1.5"/>
  <path d="M112 222 Q110 270 109 378 L140 378 Q139 270 137 222Z" fill="#AA1800" opacity="0.4"/>
  <!-- Head + crown -->
  <ellipse cx="140" cy="180" rx="28" ry="32" fill="#D4A574" stroke="#5A3010" stroke-width="1.5"/>
  <path d="M112 164 L117 147 L124 161 L131 143 L137 158 L140 138 L143 158 L149 143 L156 161 L163 147 L168 164 Z" fill="#FFD700" stroke="#B8860B" stroke-width="1"/>
  <rect x="112" y="161" width="56" height="8" fill="#B8860B" stroke="#8B6914" stroke-width="0.5" rx="1"/>
  <!-- Crown gems -->
  <circle cx="124" cy="158" r="3" fill="#CC2200"/><circle cx="140" cy="155" r="3" fill="#1B3A6B"/>
  <circle cx="156" cy="158" r="3" fill="#CC2200"/>
  <!-- Nimbus -->
  <circle cx="140" cy="178" r="35" fill="none" stroke="#FFD700" stroke-width="1.5" opacity="0.6"/>
  <!-- Blindfold - clear white band -->
  <rect x="112" y="176" width="56" height="13" fill="#F5F0E0" stroke="#C8C0A0" stroke-width="1" rx="2"/>
  <path d="M112 176 Q140 181 168 176" fill="none" stroke="#E0D8C0" stroke-width="0.8"/>
  <!-- Mouth -->
  <path d="M130 198 Q140 203 150 198" fill="none" stroke="#8B4513" stroke-width="1.5"/>
  <!-- Left arm - scales -->
  <path d="M98 235 Q72 228 58 218" fill="none" stroke="#CC2200" stroke-width="12" stroke-linecap="round"/>
  <!-- Scale arm - very clear balanced scale -->
  <line x1="58" y1="218" x2="58" y2="196" stroke="#B8860B" stroke-width="2.5"/>
  <line x1="32" y1="196" x2="84" y2="196" stroke="#B8860B" stroke-width="2.5"/>
  <!-- Left pan -->
  <path d="M22 196 Q32 196 42 196 Q40 212 32 218 Q24 212 22 196Z" fill="#FFD700" stroke="#B8860B" stroke-width="1.5"/>
  <line x1="32" y1="196" x2="28" y2="216" stroke="#B8860B" stroke-width="1"/>
  <line x1="42" y1="196" x2="40" y2="216" stroke="#B8860B" stroke-width="1"/>
  <!-- Right pan (balanced) -->
  <path d="M74 196 Q84 196 94 196 Q90 210 84 216 Q76 210 74 196Z" fill="#FFD700" stroke="#B8860B" stroke-width="1.5"/>
  <line x1="74" y1="196" x2="76" y2="214" stroke="#B8860B" stroke-width="1"/>
  <line x1="84" y1="196" x2="84" y2="214" stroke="#B8860B" stroke-width="1"/>
  <!-- Right arm - sword -->
  <path d="M182 235 Q208 228 222 218" fill="none" stroke="#CC2200" stroke-width="12" stroke-linecap="round"/>
  <!-- Sword - very clear -->
  <rect x="219" y="118" width="6" height="98" fill="#C8C8C8" stroke="#888" stroke-width="1"/>
  <path d="M217 118 L222 102 L227 118Z" fill="#C8C8C8" stroke="#888" stroke-width="1"/>
  <rect x="210" y="208" width="24" height="6" fill="#B8860B" stroke="#8B6914" stroke-width="1" rx="1"/>
  <rect x="219" y="214" width="6" height="16" fill="#8B6914" rx="1"/>
  <!-- Moon -->
  <path d="M42" fill="none"/>
  <path d="M238 148 Q248 156 248 168 Q238 180 228 174 Q240 170 240 160 Q240 154 238 148Z" fill="#FFD700" opacity="0.7"/>
  <!-- Ground -->
  <path d="M14 378 Q140 365 266 376 L266 418 L14 418 Z" fill="#3A7A20" stroke="#2E6318" stroke-width="1"/>'''
CARDS_SVG["04_justicia"] = card_wrap("IV","LA JUSTICIA","Mateo 5:6","IV", body)

# ── CARD 05 — LA HUMILDAD ──────────────────────────────────────────────────
body = '''  <!-- Large radiant sun -->
  <circle cx="140" cy="160" r="50" fill="#FFE44D" stroke="#FFA500" stroke-width="1.5"/>
  <circle cx="140" cy="160" r="38" fill="#FFD700" stroke="#FFB800" stroke-width="1"/>
  <circle cx="140" cy="160" r="28" fill="#FFEE88"/>
  <g stroke="#FFA500" stroke-width="2.5" opacity="0.8">
    <line x1="140" y1="100" x2="140" y2="82"/><line x1="176" y1="114" x2="190" y2="100"/>
    <line x1="192" y1="148" x2="210" y2="146"/><line x1="176" y1="184" x2="190" y2="198"/>
    <line x1="140" y1="198" x2="140" y2="216"/><line x1="104" y1="184" x2="90" y2="198"/>
    <line x1="88" y1="148" x2="70" y2="146"/><line x1="104" y1="114" x2="90" y2="100"/>
    <line x1="162" y1="104" x2="170" y2="90"/><line x1="118" y1="104" x2="110" y2="90"/>
  </g>
  <!-- Stars -->
  <text x="38" y="96" font-family="serif" font-size="11" fill="#B8860B" opacity="0.7">✦</text>
  <text x="222" y="96" font-family="serif" font-size="11" fill="#B8860B" opacity="0.7">✦</text>
  <text x="30" y="150" font-family="serif" font-size="9" fill="#B8860B" opacity="0.6">✦</text>
  <text x="232" y="150" font-family="serif" font-size="9" fill="#B8860B" opacity="0.6">✦</text>
  <!-- Pillars -->
  <rect x="28" y="200" width="22" height="140" fill="#1B3A6B" stroke="#0F2870" stroke-width="1"/>
  <rect x="22" y="192" width="34" height="14" fill="#1B3A6B" rx="2"/>
  <rect x="22" y="338" width="34" height="10" fill="#1B3A6B" rx="1"/>
  <line x1="35" y1="206" x2="35" y2="338" stroke="#2A4F8F" stroke-width="1.2"/>
  <line x1="41" y1="206" x2="41" y2="338" stroke="#2A4F8F" stroke-width="1.2"/>
  <line x1="47" y1="206" x2="47" y2="338" stroke="#2A4F8F" stroke-width="1.2"/>
  <rect x="230" y="200" width="22" height="140" fill="#1B3A6B" stroke="#0F2870" stroke-width="1"/>
  <rect x="224" y="192" width="34" height="14" fill="#1B3A6B" rx="2"/>
  <rect x="224" y="338" width="34" height="10" fill="#1B3A6B" rx="1"/>
  <line x1="235" y1="206" x2="235" y2="338" stroke="#2A4F8F" stroke-width="1.2"/>
  <line x1="241" y1="206" x2="241" y2="338" stroke="#2A4F8F" stroke-width="1.2"/>
  <line x1="247" y1="206" x2="247" y2="338" stroke="#2A4F8F" stroke-width="1.2"/>
  <!-- LARGE praying hands in foreground - very clear -->
  <!-- Left hand -->
  <path d="M82 232 Q76 244 74 262 Q72 282 78 298 Q84 312 94 316 Q104 320 112 316 Q120 312 122 300 L124 272 Q126 252 124 236 Q122 222 114 218 Q104 214 82 232Z" fill="#D4A574" stroke="#5A3010" stroke-width="2"/>
  <path d="M82 232 Q80 215 83 200 Q85 188 91 185 Q98 185 100 200 Q102 215 102 232" fill="#C89060" stroke="#5A3010" stroke-width="1.5"/>
  <path d="M100 230 Q99 214 100 200 Q101 189 107 186 Q113 186 114 200 Q115 213 113 228" fill="#C89060" stroke="#5A3010" stroke-width="1.5"/>
  <path d="M112 232 Q112 218 113 205 Q114 195 119 192 Q124 192 125 205 Q126 217 124 230" fill="#C89060" stroke="#5A3010" stroke-width="1.5"/>
  <path d="M78 248 Q98 242 124 248" fill="none" stroke="#5A3010" stroke-width="1.2" opacity="0.6"/>
  <!-- Right hand -->
  <path d="M198 232 Q204 244 206 262 Q208 282 202 298 Q196 312 186 316 Q176 320 168 316 Q160 312 158 300 L156 272 Q154 252 156 236 Q158 222 166 218 Q176 214 198 232Z" fill="#D4A574" stroke="#5A3010" stroke-width="2"/>
  <path d="M198 232 Q200 215 197 200 Q195 188 189 185 Q182 185 180 200 Q178 215 178 232" fill="#C89060" stroke="#5A3010" stroke-width="1.5"/>
  <path d="M180 230 Q181 214 180 200 Q179 189 173 186 Q167 186 166 200 Q165 213 167 228" fill="#C89060" stroke="#5A3010" stroke-width="1.5"/>
  <path d="M168 232 Q168 218 167 205 Q166 195 161 192 Q156 192 155 205 Q154 217 156 230" fill="#C89060" stroke="#5A3010" stroke-width="1.5"/>
  <path d="M202 248 Q182 242 156 248" fill="none" stroke="#5A3010" stroke-width="1.2" opacity="0.6"/>
  <!-- Small kneeling figure behind hands -->
  <ellipse cx="140" cy="326" rx="11" ry="12" fill="#D4A574" stroke="#5A3010" stroke-width="1.2"/>
  <path d="M129 320 Q132 312 140 310 Q148 312 151 320" fill="#6B3A00"/>
  <path d="M129 338 Q127 355 125 376 L155 376 Q153 355 151 338 Z" fill="#CC2200" stroke="#8B0000" stroke-width="1"/>
  <!-- Kneeling legs -->
  <path d="M125 370 Q114 374 108 380 L126 380 Z" fill="#CC2200"/>
  <path d="M155 370 Q166 374 172 380 L154 380 Z" fill="#CC2200"/>
  <!-- Small shoot from ground -->
  <line x1="140" y1="378" x2="140" y2="392" stroke="#3A7A20" stroke-width="2.5"/>
  <path d="M140 386 Q148 380 154 383" fill="#3A7A20" stroke="#2E6318" stroke-width="1"/>
  <path d="M140 386 Q132 380 126 383" fill="#3A7A20" stroke="#2E6318" stroke-width="1"/>
  <path d="M14 382 Q140 368 266 380 L266 418 L14 418 Z" fill="#3A7A20" stroke="#2E6318" stroke-width="1"/>'''
CARDS_SVG["05_humildad"] = card_wrap("V","LA HUMILDAD","Filipenses 2:3","V", body)

# Save first 5
for name, svg in CARDS_SVG.items():
    with open(f"/home/claude/verbum24/imagenes/{name}.svg", "w") as f:
        f.write(svg)
print("Cards 1-5 saved:", list(CARDS_SVG.keys()))
