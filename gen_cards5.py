import os

def card_wrap(num_roman, title, verse_ref, body_svg):
    fs = "14" if len(title) <= 12 else "12"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 280 480" width="280" height="480">
  <rect width="280" height="480" fill="#FFF8EE" rx="6"/>
  <rect x="5" y="5" width="270" height="470" fill="none" stroke="#8B6914" stroke-width="2.5" rx="5"/>
  <rect x="11" y="11" width="258" height="458" fill="none" stroke="#8B6914" stroke-width="1" rx="3" opacity="0.4"/>
  <rect x="5" y="5" width="270" height="46" fill="#8B0000" rx="5"/>
  <rect x="5" y="40" width="270" height="11" fill="#8B0000"/>
  <text x="140" y="33" text-anchor="middle" font-family="Georgia,serif" font-size="{fs}" font-weight="bold" fill="#FFD700" letter-spacing="2">{title}</text>
  <text x="18" y="70" font-family="serif" font-size="11" fill="#B8860B" opacity="0.7">✦</text>
  <text x="252" y="70" font-family="serif" font-size="11" fill="#B8860B" opacity="0.7">✦</text>
{body_svg}
  <text x="140" y="442" text-anchor="middle" font-family="Georgia,serif" font-size="9" fill="#8B0000" font-style="italic">{verse_ref}</text>
  <text x="140" y="462" text-anchor="middle" font-family="Georgia,serif" font-size="11" fill="#B8860B">✦ {num_roman} ✦</text>
  <text x="18" y="430" font-family="serif" font-size="10" fill="#B8860B" opacity="0.5">✦</text>
  <text x="250" y="430" font-family="serif" font-size="10" fill="#B8860B" opacity="0.5">✦</text>
</svg>'''

cards = {}

# ── 21 EL SERVICIO ─────────────────────────────────────────────────────────
cards["21_servicio"] = card_wrap("XXI","EL SERVICIO","Juan 13:14-15", '''
  <rect x="14" y="58" width="252" height="195" fill="#FFF0E0" opacity="0.5" rx="3"/>
  <text x="38" y="90" font-family="serif" font-size="10" fill="#B8860B" opacity="0.6">✦</text>
  <text x="224" y="90" font-family="serif" font-size="10" fill="#B8860B" opacity="0.6">✦</text>
  <!-- SEATED FIGURE with feet extended - clear -->
  <!-- Chair/seat -->
  <rect x="155" y="235" width="75" height="10" fill="#8B6914" stroke="#6B4F10" stroke-width="1" rx="2"/>
  <rect x="155" y="245" width="8" height="60" fill="#8B6914" stroke="#6B4F10" stroke-width="1"/>
  <rect x="222" y="245" width="8" height="60" fill="#8B6914" stroke="#6B4F10" stroke-width="1"/>
  <!-- Seated person body -->
  <ellipse cx="192" cy="215" rx="16" ry="18" fill="#D4A574" stroke="#5A3010" stroke-width="1.5"/>
  <path d="M176 207 Q180 192 192 190 Q204 192 208 207" fill="#8B4513"/>
  <circle cx="188" cy="213" r="2" fill="#5A3010"/><circle cx="196" cy="213" r="2" fill="#5A3010"/>
  <path d="M186 222 Q192 226 198 222" fill="none" stroke="#5A3010" stroke-width="1.2"/>
  <!-- Body seated -->
  <path d="M176 233 Q174 245 174 260 L210 260 Q210 245 208 233Z" fill="#1B3A6B" stroke="#0F2870" stroke-width="1.5"/>
  <!-- Legs extended forward (feet to be washed) -->
  <path d="M174 258 Q162 262 148 268 Q136 272 122 275" fill="none" stroke="#1B3A6B" stroke-width="14" stroke-linecap="round"/>
  <!-- Feet clearly visible at end of legs -->
  <path d="M116 270 Q106 270 100 278 Q98 286 106 290 Q118 292 126 284 Q132 276 120 270Z" fill="#D4A574" stroke="#5A3010" stroke-width="1.5"/>
  <!-- Toes on foot -->
  <circle cx="102" cy="284" r="3.5" fill="#C8906A" stroke="#5A3010" stroke-width="1"/>
  <circle cx="108" cy="288" r="3.5" fill="#C8906A" stroke="#5A3010" stroke-width="1"/>
  <circle cx="115" cy="290" r="3.5" fill="#C8906A" stroke="#5A3010" stroke-width="1"/>
  <circle cx="122" cy="288" r="3" fill="#C8906A" stroke="#5A3010" stroke-width="1"/>
  <!-- SERVING FIGURE kneeling washing feet - very clear inclined posture -->
  <!-- Head -->
  <ellipse cx="75" cy="255" rx="14" ry="16" fill="#D4A574" stroke="#5A3010" stroke-width="1.5"/>
  <!-- Nimbus on servant (greatness) -->
  <circle cx="75" cy="253" r="21" fill="none" stroke="#FFD700" stroke-width="1.5" opacity="0.6"/>
  <path d="M61 248 Q65 234 75 232 Q85 234 89 248" fill="#C8A050"/>
  <circle cx="71" cy="253" r="2" fill="#5A3010"/><circle cx="79" cy="253" r="2" fill="#5A3010"/>
  <!-- Body strongly bent/kneeling -->
  <path d="M61 271 Q56 295 54 325 L94 325 Q94 295 89 271Z" fill="#CC2200" stroke="#8B0000" stroke-width="1.5"/>
  <!-- Kneeling legs on ground -->
  <path d="M54 322 Q40 328 34 340 L58 340Z" fill="#CC2200"/>
  <path d="M94 322 Q108 328 114 340 L90 340Z" fill="#CC2200"/>
  <!-- Arms strongly reaching down to wash feet -->
  <path d="M61 285 Q52 305 48 320" fill="none" stroke="#CC2200" stroke-width="9" stroke-linecap="round"/>
  <path d="M89 285 Q98 298 105 308" fill="none" stroke="#CC2200" stroke-width="9" stroke-linecap="round"/>
  <!-- BASIN with water - clear blue basin -->
  <path d="M38 320 Q38 310 55 308 Q92 305 118 310 Q132 312 132 320 L128 345 Q92 352 50 345Z" fill="#1B6BB0" stroke="#0F4F8B" stroke-width="2"/>
  <ellipse cx="85" cy="320" rx="47" ry="10" fill="#87CEEB" stroke="#1B6BB0" stroke-width="1.5"/>
  <!-- Water ripples in basin -->
  <ellipse cx="85" cy="320" rx="30" ry="6" fill="none" stroke="#FFFFFF" stroke-width="1" opacity="0.5"/>
  <ellipse cx="85" cy="320" rx="16" ry="3" fill="none" stroke="#FFFFFF" stroke-width="1" opacity="0.5"/>
  <!-- Towel on servant's belt -->
  <rect x="62" y="278" width="30" height="10" fill="#F5F0E0" stroke="#C8A050" stroke-width="1" rx="2"/>
  <!-- Jug of water nearby -->
  <path d="M135" fill="none"/>
  <path d="M236 290 L236 330 Q236 340 244 340 L256 340 Q264 340 264 330 L264 290Z" fill="#87CEEB" stroke="#1B6BB0" stroke-width="1.5"/>
  <ellipse cx="250" cy="290" rx="14" ry="5" fill="#1B6BB0" stroke="#0F4F8B" stroke-width="1"/>
  <path d="M236 305 Q224 302 222 310 Q224 318 236 318" fill="none" stroke="#1B6BB0" stroke-width="2"/>
  <path d="M14 352 Q140 338 266 350 L266 418 L14 418 Z" fill="#3A7A20" stroke="#2E6318" stroke-width="1"/>''')

# ── 22 LA INTEGRIDAD ───────────────────────────────────────────────────────
cards["22_integridad"] = card_wrap("XXII","LA INTEGRIDAD","Mateo 5:37", '''
  <rect x="14" y="58" width="252" height="185" fill="#EEF4FF" opacity="0.5" rx="3"/>
  <!-- Sun rays - truth light -->
  <circle cx="140" cy="110" r="40" fill="#FFE44D" opacity="0.4"/>
  <circle cx="140" cy="110" r="28" fill="#FFD700" stroke="#FFA500" stroke-width="1.5"/>
  <circle cx="140" cy="110" r="20" fill="#FFE88A"/>
  <g stroke="#FFA500" stroke-width="2" opacity="0.8">
    <line x1="140" y1="72" x2="140" y2="58"/><line x1="162" y1="80" x2="172" y2="67"/>
    <line x1="176" y1="100" x2="190" y2="96"/><line x1="118" y1="80" x2="108" y2="67"/>
    <line x1="104" y1="100" x2="90" y2="96"/>
  </g>
  <text x="38" y="85" font-family="serif" font-size="9" fill="#B8860B" opacity="0.6">✦</text>
  <text x="224" y="85" font-family="serif" font-size="9" fill="#B8860B" opacity="0.6">✦</text>
  <!-- BALANCED SCALE - large and clear, perfectly balanced -->
  <!-- Scale pole -->
  <line x1="140" y1="155" x2="140" y2="245" stroke="#8B6914" stroke-width="6" stroke-linecap="round"/>
  <!-- Scale base -->
  <rect x="120" y="243" width="40" height="10" fill="#8B6914" stroke="#6B4F10" stroke-width="1" rx="3"/>
  <rect x="112" y="252" width="56" height="8" fill="#B8860B" stroke="#8B6914" stroke-width="1" rx="2"/>
  <!-- Scale crossbeam - perfectly horizontal -->
  <rect x="62" y="183" width="156" height="7" fill="#B8860B" stroke="#8B6914" stroke-width="1" rx="3"/>
  <!-- Scale pivot -->
  <circle cx="140" cy="186" r="8" fill="#FFD700" stroke="#B8860B" stroke-width="2"/>
  <!-- Left pan strings -->
  <line x1="80" y1="190" x2="68" y2="225" stroke="#B8860B" stroke-width="1.5"/>
  <line x1="100" y1="190" x2="108" y2="225" stroke="#B8860B" stroke-width="1.5"/>
  <!-- Left pan -->
  <path d="M58 225 Q68 220 80 222 Q94 224 108 220 Q106 238 84 242 Q62 240 58 225Z" fill="#FFD700" stroke="#B8860B" stroke-width="1.5"/>
  <!-- On left pan: an open book (Word of God) -->
  <path d="M66 228 L84 224 L102 228 L102 238 L84 234 L66 238Z" fill="#F5F0E0" stroke="#8B6914" stroke-width="1"/>
  <line x1="84" y1="224" x2="84" y2="234" stroke="#8B0000" stroke-width="1"/>
  <line x1="70" y1="229" x2="83" y2="226" stroke="#C0A882" stroke-width="0.8"/>
  <line x1="85" y1="226" x2="100" y2="229" stroke="#C0A882" stroke-width="0.8"/>
  <!-- Right pan strings -->
  <line x1="180" y1="190" x2="172" y2="225" stroke="#B8860B" stroke-width="1.5"/>
  <line x1="200" y1="190" x2="212" y2="225" stroke="#B8860B" stroke-width="1.5"/>
  <!-- Right pan (at exact same height = balanced!) -->
  <path d="M172 225 Q182 220 194 222 Q208 224 222 220 Q220 238 198 242 Q176 240 172 225Z" fill="#FFD700" stroke="#B8860B" stroke-width="1.5"/>
  <!-- On right pan: a heart (actions/deeds) -->
  <path d="M192 228 C192 228 178 222 178 216 C178 212 182 210 186 212 C188 213 192 217 192 217 C192 217 196 213 198 212 C202 210 206 212 206 216 C206 222 192 228 192 228Z" fill="#CC2200" stroke="#8B0000" stroke-width="1"/>
  <!-- Label YES/NO - the "sea sí, sí" reference -->
  <!-- Mouth saying YES clearly -->
  <ellipse cx="70" cy="325" rx="14" ry="16" fill="#D4A574" stroke="#5A3010" stroke-width="1.5"/>
  <path d="M56 318 Q60 304 70 302 Q80 304 84 318" fill="#6B3A00"/>
  <circle cx="66" cy="323" r="2" fill="#5A3010"/>
  <circle cx="74" cy="323" r="2" fill="#5A3010"/>
  <!-- Open mouth saying YES -->
  <path d="M62 330 Q70 340 78 330" fill="#8B0000" stroke="#5A3010" stroke-width="1.5"/>
  <text x="60" y="358" text-anchor="middle" font-family="Georgia,serif" font-size="12" fill="#3A7A20" font-weight="bold">SÍ</text>
  <!-- Mouth saying NO -->
  <ellipse cx="210" cy="325" rx="14" ry="16" fill="#D4A574" stroke="#5A3010" stroke-width="1.5"/>
  <path d="M196 318 Q200 304 210 302 Q220 304 224 318" fill="#5A3010"/>
  <circle cx="206" cy="323" r="2" fill="#5A3010"/>
  <circle cx="214" cy="323" r="2" fill="#5A3010"/>
  <!-- Closed mouth for NO -->
  <path d="M204 330 Q210 333 216 330" fill="none" stroke="#5A3010" stroke-width="1.5"/>
  <text x="210" y="358" text-anchor="middle" font-family="Georgia,serif" font-size="12" fill="#8B0000" font-weight="bold">NO</text>
  <!-- Arrow between them suggesting coherence -->
  <line x1="88" y1="338" x2="192" y2="338" stroke="#B8860B" stroke-width="1.5" stroke-dasharray="6,4"/>
  <path d="M186 334 L194 338 L186 342Z" fill="#B8860B"/>
  <path d="M94 334 L86 338 L94 342Z" fill="#B8860B"/>
  <path d="M14 365 Q140 351 266 363 L266 418 L14 418 Z" fill="#3A7A20" stroke="#2E6318" stroke-width="1"/>''')

# ── 23 LA ALEGRÍA ──────────────────────────────────────────────────────────
cards["23_alegria"] = card_wrap("XXIII","LA ALEGRÍA","Juan 15:11", '''
  <rect x="14" y="58" width="252" height="195" fill="#E8F5E9" opacity="0.5" rx="3"/>
  <!-- Bright radiant sun -->
  <circle cx="140" cy="108" r="50" fill="#FFE44D" opacity="0.4"/>
  <circle cx="140" cy="108" r="36" fill="#FFD700" stroke="#FFA500" stroke-width="2"/>
  <circle cx="140" cy="108" r="26" fill="#FFE88A"/>
  <circle cx="136" cy="104" r="3" fill="#8B6914"/>
  <circle cx="144" cy="104" r="3" fill="#8B6914"/>
  <path d="M133 116 Q140 122 147 116" fill="none" stroke="#8B6914" stroke-width="2"/>
  <g stroke="#FFA500" stroke-width="2.5" opacity="0.9">
    <line x1="140" y1="62" x2="140" y2="46"/><line x1="166" y1="72" x2="176" y2="59"/>
    <line x1="182" y1="96" x2="196" y2="91"/><line x1="175" y1="128" x2="190" y2="135"/>
    <line x1="114" y1="72" x2="104" y2="59"/><line x1="98" y1="96" x2="84" y2="91"/>
    <line x1="105" y1="128" x2="90" y2="135"/>
    <line x1="158" y1="66" x2="166" y2="54"/><line x1="122" y1="66" x2="114" y2="54"/>
  </g>
  <!-- Flowering tree - abundant joyful -->
  <!-- Trunk -->
  <rect x="128" y="250" width="24" height="60" fill="#5D4037" stroke="#4E342E" stroke-width="1.5" rx="3"/>
  <line x1="132" y1="250" x2="132" y2="310" stroke="#795548" stroke-width="1.5" opacity="0.5"/>
  <!-- Branch left -->
  <path d="M130 275 Q108 265 88 270" fill="none" stroke="#5D4037" stroke-width="6" stroke-linecap="round"/>
  <!-- Branch right -->
  <path d="M150 272 Q172 262 192 267" fill="none" stroke="#5D4037" stroke-width="6" stroke-linecap="round"/>
  <!-- Tree canopy - very lush and joyful -->
  <ellipse cx="140" cy="236" rx="66" ry="55" fill="#2E7D32" stroke="#1B5E20" stroke-width="1.5"/>
  <ellipse cx="140" cy="224" rx="56" ry="46" fill="#388E3C"/>
  <ellipse cx="140" cy="213" rx="46" ry="37" fill="#43A047"/>
  <ellipse cx="140" cy="203" rx="35" ry="28" fill="#4CAF50"/>
  <ellipse cx="140" cy="194" rx="24" ry="20" fill="#66BB6A"/>
  <!-- Flowers on tree - very colorful -->
  <circle cx="90" cy="228" r="8" fill="#FF69B4" stroke="#CC3399" stroke-width="1"/>
  <circle cx="90" cy="228" r="4" fill="#FFD700"/>
  <circle cx="115" cy="198" r="7" fill="#FF69B4" stroke="#CC3399" stroke-width="1"/>
  <circle cx="115" cy="198" r="3.5" fill="#FFD700"/>
  <circle cx="165" cy="198" r="7" fill="#FF69B4" stroke="#CC3399" stroke-width="1"/>
  <circle cx="165" cy="198" r="3.5" fill="#FFD700"/>
  <circle cx="190" cy="228" r="8" fill="#FF69B4" stroke="#CC3399" stroke-width="1"/>
  <circle cx="190" cy="228" r="4" fill="#FFD700"/>
  <circle cx="140" cy="182" r="6" fill="#FF8800" stroke="#CC5500" stroke-width="1"/>
  <circle cx="140" cy="182" r="3" fill="#FFD700"/>
  <!-- Fruits abundant -->
  <circle cx="108" cy="240" r="9" fill="#CC2200" stroke="#8B0000" stroke-width="1"/>
  <circle cx="130" cy="245" r="8" fill="#FF8800" stroke="#CC5500" stroke-width="1"/>
  <circle cx="152" cy="244" r="8" fill="#8B0000" stroke="#6B0000" stroke-width="1"/>
  <circle cx="172" cy="240" r="9" fill="#CC2200" stroke="#8B0000" stroke-width="1"/>
  <!-- Birds in flight - joy -->
  <path d="M52 150 Q58 143 64 150 Q58 155 52 150Z" fill="#1B3A6B" stroke="#0F2870" stroke-width="1"/>
  <path d="M70 138 Q76 131 82 138 Q76 143 70 138Z" fill="#1B3A6B" stroke="#0F2870" stroke-width="1"/>
  <path d="M200 148 Q206 141 212 148 Q206 153 200 148Z" fill="#1B3A6B" stroke="#0F2870" stroke-width="1"/>
  <path d="M218 132 Q224 125 230 132 Q224 137 218 132Z" fill="#1B3A6B" stroke="#0F2870" stroke-width="1"/>
  <!-- Figure with arms raised in joy -->
  <ellipse cx="48" cy="320" rx="12" ry="14" fill="#D4A574" stroke="#5A3010" stroke-width="1.5"/>
  <path d="M36 313 Q40 300 48 298 Q56 300 60 313" fill="#6B3A00"/>
  <circle cx="44" cy="318" r="1.8" fill="#5A3010"/><circle cx="52" cy="318" r="1.8" fill="#5A3010"/>
  <!-- Big smile -->
  <path d="M42 328 Q48 336 54 328" fill="#8B0000" stroke="#5A3010" stroke-width="1"/>
  <path d="M36 334 Q32 355 30 375 L66 375 Q64 355 60 334Z" fill="#CC2200" stroke="#8B0000" stroke-width="1"/>
  <!-- Arms raised joyfully up -->
  <path d="M36 345 Q22 330 16 318" fill="none" stroke="#CC2200" stroke-width="9" stroke-linecap="round"/>
  <path d="M60 345 Q74 330 80 318" fill="none" stroke="#CC2200" stroke-width="9" stroke-linecap="round"/>
  <!-- Second joyful figure right -->
  <ellipse cx="232" cy="320" rx="12" ry="14" fill="#D4A574" stroke="#5A3010" stroke-width="1.5"/>
  <path d="M220 313 Q224 300 232 298 Q240 300 244 313" fill="#5A3010"/>
  <circle cx="228" cy="318" r="1.8" fill="#5A3010"/><circle cx="236" cy="318" r="1.8" fill="#5A3010"/>
  <path d="M226 328 Q232 336 238 328" fill="#8B0000" stroke="#5A3010" stroke-width="1"/>
  <path d="M220 334 Q218 355 216 375 L248 375 Q246 355 244 334Z" fill="#1B3A6B" stroke="#0F2870" stroke-width="1"/>
  <path d="M220 345 Q206 330 200 318" fill="none" stroke="#1B3A6B" stroke-width="9" stroke-linecap="round"/>
  <path d="M244 345 Q258 330 264 318" fill="none" stroke="#1B3A6B" stroke-width="9" stroke-linecap="round"/>
  <path d="M14 348 Q140 333 266 346 L266 418 L14 418 Z" fill="#3A7A20" stroke="#2E6318" stroke-width="1"/>''')

# ── 24 LA RECONCILIACIÓN ───────────────────────────────────────────────────
cards["24_reconciliacion"] = card_wrap("XXIV","LA RECONCILIACIÓN","2 Corintios 5:18-19", '''
  <rect x="14" y="58" width="252" height="195" fill="#E8F5FF" opacity="0.4" rx="3"/>
  <text x="38" y="92" font-family="serif" font-size="10" fill="#B8860B" opacity="0.6">✦</text>
  <text x="224" y="92" font-family="serif" font-size="10" fill="#B8860B" opacity="0.6">✦</text>
  <text x="38" y="148" font-family="serif" font-size="8" fill="#B8860B" opacity="0.5">✦</text>
  <text x="224" y="148" font-family="serif" font-size="8" fill="#B8860B" opacity="0.5">✦</text>
  <!-- Dove above center - reconciliation from above -->
  <ellipse cx="140" cy="98" rx="16" ry="10" fill="#FFFFFF" stroke="#C8C8B8" stroke-width="1.5"/>
  <circle cx="150" cy="94" r="8" fill="#FFFFFF" stroke="#C8C8B8" stroke-width="1.5"/>
  <path d="M156 94 L165 91 L163 97Z" fill="#FFA500"/>
  <circle cx="153" cy="92" r="1.8" fill="#333"/>
  <path d="M132 95 Q116 86 104 91 Q116 97 130 96Z" fill="#FFFFFF" stroke="#CCC" stroke-width="1"/>
  <path d="M148 95 Q164 86 176 91 Q164 97 150 96Z" fill="#FFFFFF" stroke="#CCC" stroke-width="1"/>
  <!-- Olive branch -->
  <path d="M163 93 Q174 87 184 84 Q177 90 167 94" fill="#3A7A20"/>
  <ellipse cx="172" cy="87" rx="5" ry="3" fill="#4CAF50" transform="rotate(-25 172 87)"/>
  <ellipse cx="180" cy="84" rx="5" ry="3" fill="#4CAF50" transform="rotate(-20 180 84)"/>
  <!-- RIVER between two figures - flows freely, clear blue -->
  <path d="M82 255 Q140 240 198 255 L198 340 Q140 325 82 340Z" fill="#1B6BB0" opacity="0.55" stroke="#0F4F8B" stroke-width="1.5"/>
  <!-- River waves -->
  <path d="M90 270 Q115 263 140 268 Q165 273 190 266" fill="none" stroke="#87CEEB" stroke-width="2" opacity="0.7"/>
  <path d="M86 288 Q115 280 140 285 Q165 290 194 282" fill="none" stroke="#87CEEB" stroke-width="1.5" opacity="0.6"/>
  <path d="M84 308 Q115 300 140 305 Q165 310 196 302" fill="none" stroke="#87CEEB" stroke-width="1.5" opacity="0.5"/>
  <!-- Ground -->
  <path d="M14 355 Q140 340 266 353 L266 418 L14 418 Z" fill="#3A7A20" stroke="#2E6318" stroke-width="1"/>
  <!-- LEFT FIGURE (approaching from left) - one hand extended forward -->
  <ellipse cx="62" cy="200" rx="15" ry="17" fill="#D4A574" stroke="#5A3010" stroke-width="1.5"/>
  <path d="M47 192 Q52 177 62 175 Q72 177 77 192" fill="#8B4513"/>
  <circle cx="58" cy="198" r="2" fill="#5A3010"/><circle cx="66" cy="198" r="2" fill="#5A3010"/>
  <path d="M56 210 Q62 215 68 210" fill="none" stroke="#5A3010" stroke-width="1.2"/>
  <path d="M47 217 Q44 260 42 310 L82 310 Q80 260 77 217Z" fill="#1B3A6B" stroke="#0F2870" stroke-width="1.5"/>
  <!-- Left arm extended forward in handshake gesture -->
  <path d="M77 235 Q98 228 112 222" fill="none" stroke="#1B3A6B" stroke-width="10" stroke-linecap="round"/>
  <path d="M110 216 Q120 210 126 215 Q132 221 128 230 Q123 238 113 236 Q104 233 103 225Z" fill="#D4A574" stroke="#5A3010" stroke-width="1.5"/>
  <line x1="112" y1="212" x2="116" y2="230" stroke="#5A3010" stroke-width="1"/>
  <line x1="120" y1="211" x2="122" y2="228" stroke="#5A3010" stroke-width="1"/>
  <!-- RIGHT FIGURE (approaching from right) - hand extended toward left -->
  <ellipse cx="218" cy="200" rx="15" ry="17" fill="#C8956A" stroke="#5A3010" stroke-width="1.5"/>
  <path d="M203 192 Q208 177 218 175 Q228 177 233 192" fill="#5A3010"/>
  <circle cx="214" cy="198" r="2" fill="#5A3010"/><circle cx="222" cy="198" r="2" fill="#5A3010"/>
  <path d="M212 210 Q218 215 224 210" fill="none" stroke="#5A3010" stroke-width="1.2"/>
  <path d="M203 217 Q200 260 198 310 L238 310 Q236 260 233 217Z" fill="#CC2200" stroke="#8B0000" stroke-width="1.5"/>
  <!-- Right arm extended forward in handshake gesture -->
  <path d="M203 235 Q182 228 168 222" fill="none" stroke="#CC2200" stroke-width="10" stroke-linecap="round"/>
  <path d="M170 216 Q160 210 154 215 Q148 221 152 230 Q157 238 167 236 Q176 233 177 225Z" fill="#C8956A" stroke="#5A3010" stroke-width="1.5"/>
  <line x1="168" y1="212" x2="164" y2="230" stroke="#5A3010" stroke-width="1"/>
  <line x1="160" y1="211" x2="158" y2="228" stroke="#5A3010" stroke-width="1"/>
  <!-- HANDSHAKE over the river - clear clasped hands in the center -->
  <path d="M126 242 Q134 236 140 238 Q146 236 154 242 Q156 252 148 258 Q140 264 132 258 Q124 252 126 242Z" fill="#D4A574" stroke="#5A3010" stroke-width="2"/>
  <!-- Clasped fingers detail -->
  <line x1="128" y1="244" x2="126" y2="256" stroke="#5A3010" stroke-width="1"/>
  <line x1="135" y1="238" x2="134" y2="252" stroke="#5A3010" stroke-width="1"/>
  <line x1="145" y1="238" x2="146" y2="252" stroke="#5A3010" stroke-width="1"/>
  <line x1="152" y1="244" x2="154" y2="256" stroke="#5A3010" stroke-width="1"/>
  <!-- Light rays from handshake area - reconciliation light -->
  <g stroke="#FFD700" stroke-width="1.2" opacity="0.4">
    <line x1="140" y1="238" x2="120" y2="210"/><line x1="140" y1="238" x2="140" y2="208"/>
    <line x1="140" y1="238" x2="160" y2="210"/>
  </g>''')

for name, svg in cards.items():
    with open(f"/home/claude/verbum24/imagenes/{name}.svg", "w") as f:
        f.write(svg)
print("Cards 21-24 saved:", list(cards.keys()))
