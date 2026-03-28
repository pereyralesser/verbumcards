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

# ── 11 LA ESPERANZA ────────────────────────────────────────────────────────
cards["11_esperanza"] = card_wrap("XI","LA ESPERANZA","Romanos 5:5", '''
  <rect x="14" y="58" width="252" height="220" fill="#87CEEB" opacity="0.3" rx="3"/>
  <!-- Stormy waves below -->
  <path d="M14 310 Q50 295 90 310 Q130 325 170 310 Q210 295 266 310 L266 380 Q210 368 170 380 Q130 392 90 380 Q50 368 14 380Z" fill="#1B6BB0" stroke="#0F4F8B" stroke-width="1.5" opacity="0.7"/>
  <path d="M14 330 Q50 315 90 330 Q130 345 170 330 Q210 315 266 330 L266 380 L14 380Z" fill="#1B3A6B" opacity="0.5"/>
  <!-- Ground / shore -->
  <path d="M14 375 Q140 360 266 372 L266 418 L14 418 Z" fill="#3A7A20" stroke="#2E6318" stroke-width="1"/>
  <!-- Stars bright in sky -->
  <text x="38" y="90" font-family="serif" font-size="14" fill="#B8860B" opacity="0.9">✦</text>
  <text x="218" y="90" font-family="serif" font-size="14" fill="#B8860B" opacity="0.9">✦</text>
  <text x="80" y="78" font-family="serif" font-size="10" fill="#B8860B" opacity="0.7">✦</text>
  <text x="182" y="78" font-family="serif" font-size="10" fill="#B8860B" opacity="0.7">✦</text>
  <text x="130" y="70" font-family="serif" font-size="8" fill="#B8860B" opacity="0.6">✦</text>
  <text x="38" y="148" font-family="serif" font-size="9" fill="#B8860B" opacity="0.6">✦</text>
  <text x="226" y="148" font-family="serif" font-size="9" fill="#B8860B" opacity="0.6">✦</text>
  <!-- Bright guiding star -->
  <circle cx="140" cy="90" r="18" fill="#FFD700" opacity="0.3" stroke="#FFD700" stroke-width="1"/>
  <circle cx="140" cy="90" r="10" fill="#FFD700" stroke="#FFA500" stroke-width="1.5"/>
  <circle cx="140" cy="90" r="5" fill="#FFEE88"/>
  <line x1="140" y1="68" x2="140" y2="54" stroke="#FFD700" stroke-width="2.5"/>
  <line x1="140" y1="112" x2="140" y2="126" stroke="#FFD700" stroke-width="2.5"/>
  <line x1="118" y1="90" x2="104" y2="90" stroke="#FFD700" stroke-width="2.5"/>
  <line x1="162" y1="90" x2="176" y2="90" stroke="#FFD700" stroke-width="2.5"/>
  <line x1="124" y1="74" x2="114" y2="64" stroke="#FFD700" stroke-width="1.5"/>
  <line x1="156" y1="74" x2="166" y2="64" stroke="#FFD700" stroke-width="1.5"/>
  <line x1="124" y1="106" x2="114" y2="116" stroke="#FFD700" stroke-width="1.5"/>
  <line x1="156" y1="106" x2="166" y2="116" stroke="#FFD700" stroke-width="1.5"/>
  <!-- LARGE ANCHOR - very clear symbol -->
  <line x1="140" y1="145" x2="140" y2="295" stroke="#B8860B" stroke-width="8" stroke-linecap="round"/>
  <!-- Anchor crossbar -->
  <line x1="96" y1="182" x2="184" y2="182" stroke="#B8860B" stroke-width="7" stroke-linecap="round"/>
  <!-- Anchor ring top -->
  <circle cx="140" cy="148" r="14" fill="none" stroke="#B8860B" stroke-width="6"/>
  <circle cx="140" cy="148" r="8" fill="#FFF8EE"/>
  <!-- Anchor flukes bottom -->
  <path d="M140 295 Q108 305 98 295 Q94 282 104 278 Q118 272 140 288" fill="#B8860B" stroke="#8B6914" stroke-width="1.5"/>
  <path d="M140 295 Q172 305 182 295 Q186 282 176 278 Q162 272 140 288" fill="#B8860B" stroke="#8B6914" stroke-width="1.5"/>
  <!-- Chain wrapped around anchor -->
  <path d="M96 182 Q82 250 90 285" fill="none" stroke="#8B6914" stroke-width="3" stroke-dasharray="8,5"/>
  <path d="M184 182 Q198 250 190 285" fill="none" stroke="#8B6914" stroke-width="3" stroke-dasharray="8,5"/>
  <!-- Rays from star down to anchor -->
  <line x1="140" y1="100" x2="140" y2="140" stroke="#FFD700" stroke-width="1.5" opacity="0.5" stroke-dasharray="5,4"/>''')

# ── 12 LA FE ───────────────────────────────────────────────────────────────
cards["12_fe"] = card_wrap("XII","LA FE","Hebreos 11:1", '''
  <!-- Sky + stormy sea -->
  <rect x="14" y="58" width="252" height="200" fill="#87CEEB" opacity="0.35" rx="3"/>
  <!-- Waves - turbulent -->
  <path d="M14 260 Q40 245 70 260 Q100 275 130 260 Q160 245 190 260 Q220 275 266 260 L266 340 Q220 330 190 340 Q160 350 130 340 Q100 330 70 340 Q40 330 14 340Z" fill="#1B6BB0" stroke="#0F4F8B" stroke-width="1.5"/>
  <path d="M14 288 Q40 275 70 288 Q100 300 130 288 Q160 275 190 288 Q220 300 266 288" fill="none" stroke="#1B3A6B" stroke-width="2" opacity="0.6"/>
  <path d="M14 318 Q50 305 90 318 Q130 330 170 318 Q210 305 266 318" fill="none" stroke="#1B3A6B" stroke-width="1.5" opacity="0.4"/>
  <!-- Ground far shore -->
  <path d="M14 362 Q140 348 266 360 L266 418 L14 418 Z" fill="#3A7A20" stroke="#2E6318" stroke-width="1"/>
  <!-- Storm clouds -->
  <ellipse cx="68" cy="105" rx="38" ry="22" fill="#888" opacity="0.3"/>
  <ellipse cx="55" cy="112" rx="28" ry="16" fill="#777" opacity="0.25"/>
  <ellipse cx="200" cy="100" rx="42" ry="24" fill="#888" opacity="0.3"/>
  <ellipse cx="218" cy="108" rx="30" ry="18" fill="#777" opacity="0.25"/>
  <!-- Stars visible above -->
  <text x="38" y="82" font-family="serif" font-size="10" fill="#B8860B" opacity="0.6">✦</text>
  <text x="224" y="82" font-family="serif" font-size="10" fill="#B8860B" opacity="0.6">✦</text>
  <!-- Figure walking on water - clear -->
  <!-- Body / robe -->
  <ellipse cx="140" cy="220" rx="14" ry="16" fill="#D4A574" stroke="#5A3010" stroke-width="1.5"/>
  <path d="M126 212 Q130 198 140 196 Q150 198 154 212" fill="#C8A050"/>
  <circle cx="136" cy="218" r="2" fill="#5A3010"/><circle cx="144" cy="218" r="2" fill="#5A3010"/>
  <path d="M135 227 Q140 231 145 227" fill="none" stroke="#5A3010" stroke-width="1.2"/>
  <path d="M126 236 Q123 268 121 300 L159 300 Q157 268 154 236 Z" fill="#F5F0E0" stroke="#C8A050" stroke-width="1.5"/>
  <!-- Nimbus -->
  <circle cx="140" cy="218" r="22" fill="none" stroke="#FFD700" stroke-width="1.5" opacity="0.7"/>
  <!-- Extended RIGHT hand reaching up/down - invitation -->
  <path d="M154 250 Q172 240 185 232" fill="none" stroke="#F5F0E0" stroke-width="9" stroke-linecap="round"/>
  <path d="M182 226 Q190 220 196 224 Q202 229 200 238 Q197 246 188 248 Q180 250 176 244Z" fill="#D4A574" stroke="#5A3010" stroke-width="1.5"/>
  <line x1="190" y1="222" x2="192" y2="242" stroke="#5A3010" stroke-width="1"/>
  <line x1="196" y1="226" x2="197" y2="242" stroke="#5A3010" stroke-width="1"/>
  <!-- LEFT hand reaching down touching water -->
  <path d="M126 255 Q108 268 94 278" fill="none" stroke="#F5F0E0" stroke-width="9" stroke-linecap="round"/>
  <path d="M86 272 Q80 278 82 287 Q86 295 96 295 Q106 295 108 287 Q110 278 104 273Z" fill="#D4A574" stroke="#5A3010" stroke-width="1.5"/>
  <!-- Water ripples under feet -->
  <ellipse cx="140" cy="300" rx="22" ry="6" fill="none" stroke="#1B6BB0" stroke-width="2"/>
  <ellipse cx="140" cy="300" rx="35" ry="10" fill="none" stroke="#1B6BB0" stroke-width="1.5" opacity="0.6"/>
  <ellipse cx="140" cy="300" rx="48" ry="14" fill="none" stroke="#1B6BB0" stroke-width="1" opacity="0.4"/>
  <!-- Rays of faith light from above -->
  <g stroke="#FFD700" stroke-width="1.2" opacity="0.4">
    <line x1="140" y1="68" x2="136" y2="196"/><line x1="160" y1="72" x2="148" y2="196"/>
    <line x1="120" y1="72" x2="132" y2="196"/>
  </g>''')

# ── 13 LA MISERICORDIA ─────────────────────────────────────────────────────
cards["13_misericordia"] = card_wrap("XIII","LA MISERICORDIA","Mateo 5:7", '''
  <rect x="14" y="58" width="252" height="185" fill="#F5E6C8" opacity="0.5" rx="3"/>
  <!-- Road path -->
  <path d="M60 245 Q140 235 220 248 Q200 310 180 380 Q160 418 140 418 Q120 418 100 380 Q80 310 60 245Z" fill="#D4A574" opacity="0.25"/>
  <path d="M14 362 Q140 348 266 360 L266 418 L14 418 Z" fill="#3A7A20" stroke="#2E6318" stroke-width="1"/>
  <!-- Stars -->
  <text x="38" y="92" font-family="serif" font-size="10" fill="#B8860B" opacity="0.6">✦</text>
  <text x="224" y="92" font-family="serif" font-size="10" fill="#B8860B" opacity="0.6">✦</text>
  <!-- FALLEN FIGURE on ground - clear -->
  <!-- Body lying down -->
  <path d="M55 310 Q90 300 140 305 Q160 306 175 310 L170 326 Q150 320 125 318 Q98 316 60 322Z" fill="#D4A574" stroke="#5A3010" stroke-width="1.5"/>
  <!-- Fallen person head -->
  <ellipse cx="55" cy="310" rx="16" ry="14" fill="#C8956A" stroke="#5A3010" stroke-width="1.5"/>
  <path d="M42 304 Q46 293 55 291 Q64 293 67 304" fill="#6B3A00"/>
  <!-- Fallen person robe -->
  <path d="M58 324 Q80 318 125 320 Q150 322 170 328 L165 348 Q140 342 112 340 Q86 338 62 344Z" fill="#8B0000" opacity="0.7"/>
  <!-- Fallen outstretched arm -->
  <path d="M175 318 Q196 312 212 308" fill="none" stroke="#D4A574" stroke-width="8" stroke-linecap="round"/>
  <path d="M210 302 Q218 298 224 302 Q230 308 226 316 Q221 322 213 320 Q206 318 205 312Z" fill="#D4A574" stroke="#5A3010" stroke-width="1.5"/>
  <!-- SAMARITAN FIGURE leaning over helping - clear inclined posture -->
  <!-- Head -->
  <ellipse cx="165" cy="262" rx="15" ry="17" fill="#D4A574" stroke="#5A3010" stroke-width="1.5"/>
  <path d="M152 255 Q156 241 165 239 Q174 241 178 255" fill="#8B4513"/>
  <circle cx="161" cy="260" r="2" fill="#5A3010"/><circle cx="169" cy="260" r="2" fill="#5A3010"/>
  <!-- Body strongly inclined forward (helping gesture) -->
  <path d="M150 279 Q135 310 128 345 Q158 345 175 345 Q182 310 179 279 Z" fill="#B8860B" stroke="#8B6914" stroke-width="1.5"/>
  <!-- Arms reaching down to help - both arms extended down clearly -->
  <path d="M150 295 Q132 315 118 328" fill="none" stroke="#B8860B" stroke-width="10" stroke-linecap="round"/>
  <path d="M110 322 Q103 328 105 338 Q109 346 119 346 Q129 344 130 336 Q131 327 124 322Z" fill="#D4A574" stroke="#5A3010" stroke-width="1.5"/>
  <line x1="112" y1="324" x2="116" y2="342" stroke="#5A3010" stroke-width="1"/>
  <line x1="120" y1="322" x2="122" y2="340" stroke="#5A3010" stroke-width="1"/>
  <path d="M179 292 Q185 302 183 312" fill="none" stroke="#B8860B" stroke-width="8" stroke-linecap="round"/>
  <!-- Oil and wine bottles nearby -->
  <path d="M218 290 L218 320 Q218 328 226 328 L240 328 Q248 328 248 320 L248 290 Z" fill="#FFD700" stroke="#B8860B" stroke-width="1.5"/>
  <rect x="218" y="286" width="30" height="8" fill="#B8860B" rx="3" stroke="#8B6914" stroke-width="1"/>
  <path d="M228 278 L232 278 Q234 281 232 286 L220 286" fill="none" stroke="#B8860B" stroke-width="1.5"/>
  <!-- Donkey suggestion far right -->
  <ellipse cx="248" cy="350" rx="14" ry="9" fill="#8B6914" stroke="#6B4F10" stroke-width="1.5"/>
  <circle cx="258" cy="343" r="7" fill="#8B6914" stroke="#6B4F10" stroke-width="1.5"/>
  <line x1="243" y1="359" x2="241" y2="376" stroke="#8B6914" stroke-width="3.5" stroke-linecap="round"/>
  <line x1="250" y1="359" x2="248" y2="376" stroke="#8B6914" stroke-width="3.5" stroke-linecap="round"/>
  <!-- Compassion rays from helper to fallen -->
  <g stroke="#FFD700" stroke-width="1" opacity="0.3">
    <line x1="148" y1="272" x2="90" y2="308"/>
    <line x1="152" y1="280" x2="95" y2="318"/>
  </g>''')

# ── 14 LA PERSEVERANCIA ────────────────────────────────────────────────────
cards["14_perseverancia"] = card_wrap("XIV","LA PERSEVERANCIA","Hebreos 12:1", '''
  <rect x="14" y="58" width="252" height="190" fill="#E8F0FB" opacity="0.5" rx="3"/>
  <!-- Crowd of witnesses - suggested as semicircle of small figures far back -->
  <g opacity="0.35">
    <ellipse cx="60" cy="108" rx="8" ry="10" fill="#8B6914"/>
    <ellipse cx="84" cy="102" rx="8" ry="10" fill="#CC2200"/>
    <ellipse cx="108" cy="98" rx="8" ry="10" fill="#1B3A6B"/>
    <ellipse cx="132" cy="96" rx="8" ry="10" fill="#8B6914"/>
    <ellipse cx="156" cy="98" rx="8" ry="10" fill="#3A7A20"/>
    <ellipse cx="180" cy="102" rx="8" ry="10" fill="#CC2200"/>
    <ellipse cx="204" cy="108" rx="8" ry="10" fill="#1B3A6B"/>
    <ellipse cx="228" cy="115" rx="8" ry="10" fill="#8B6914"/>
  </g>
  <!-- Track / path -->
  <path d="M14 280 Q140 268 266 280 L266 320 Q140 308 14 320Z" fill="#D4A574" opacity="0.4" stroke="#C8A050" stroke-width="1"/>
  <!-- Track lane lines -->
  <line x1="14" y1="295" x2="266" y2="295" stroke="#C8A050" stroke-width="1" stroke-dasharray="12,8" opacity="0.5"/>
  <!-- Ground -->
  <path d="M14 350 Q140 336 266 348 L266 418 L14 418 Z" fill="#3A7A20" stroke="#2E6318" stroke-width="1"/>
  <!-- Stars motivation -->
  <text x="38" y="145" font-family="serif" font-size="10" fill="#B8860B" opacity="0.6">✦</text>
  <text x="224" y="145" font-family="serif" font-size="10" fill="#B8860B" opacity="0.6">✦</text>
  <!-- RUNNER figure - clear running posture, leaning forward -->
  <!-- Head -->
  <ellipse cx="158" cy="188" rx="16" ry="18" fill="#D4A574" stroke="#5A3010" stroke-width="1.5"/>
  <path d="M142 180 Q147 165 158 163 Q169 165 174 180" fill="#6B3A00"/>
  <circle cx="154" cy="186" r="2.2" fill="#5A3010"/><circle cx="162" cy="186" r="2.2" fill="#5A3010"/>
  <!-- Body strongly leaning forward (runner) -->
  <path d="M142 206 Q128 240 124 285 L164 290 Q168 248 174 206Z" fill="#CC2200" stroke="#8B0000" stroke-width="1.5"/>
  <!-- Front arm swinging forward -->
  <path d="M142 220 Q118 210 100 200" fill="none" stroke="#CC2200" stroke-width="10" stroke-linecap="round"/>
  <path d="M94 194 Q86 188 88 198 Q90 208 100 210 Q110 212 114 204 Q118 196 110 192Z" fill="#D4A574" stroke="#5A3010" stroke-width="1.5"/>
  <line x1="94" y1="196" x2="100" y2="208" stroke="#5A3010" stroke-width="1"/>
  <line x1="102" y1="194" x2="106" y2="206" stroke="#5A3010" stroke-width="1"/>
  <!-- Back arm swinging back -->
  <path d="M174 220 Q192 232 206 238" fill="none" stroke="#CC2200" stroke-width="10" stroke-linecap="round"/>
  <!-- Running legs - stride clearly visible -->
  <!-- Front leg forward -->
  <path d="M134 285 Q122 308 112 335" fill="none" stroke="#CC2200" stroke-width="11" stroke-linecap="round"/>
  <path d="M112 335 Q100 345 90 340 Q82 335 88 326 Q94 316 106 320 Q112 322 114 332" fill="#CC2200" stroke="#8B0000" stroke-width="1.5"/>
  <!-- Back leg behind -->
  <path d="M158 288 Q170 310 175 340" fill="none" stroke="#8B0000" stroke-width="10" stroke-linecap="round"/>
  <path d="M175 340 Q180 352 192 350 Q202 348 200 338 Q198 326 186 326 Q178 326 176 336" fill="#8B0000" stroke="#6B0000" stroke-width="1.5"/>
  <!-- Motion lines behind runner -->
  <g stroke="#B8860B" stroke-width="1.5" opacity="0.4">
    <line x1="140" y1="205" x2="112" y2="207"/><line x1="144" y1="215" x2="116" y2="218"/>
    <line x1="138" y1="225" x2="110" y2="229"/><line x1="128" y1="255" x2="100" y2="260"/>
  </g>
  <!-- Goal line ahead -->
  <line x1="52" y1="265" x2="52" y2="320" stroke="#FFD700" stroke-width="3"/>
  <rect x="44" y="264" width="16" height="8" fill="#FFD700" stroke="#B8860B" stroke-width="1"/>
  <rect x="44" y="272" width="16" height="8" fill="#8B0000"/>
  <rect x="44" y="280" width="16" height="8" fill="#FFD700"/>
  <!-- Crown at finish (prize) -->
  <path d="M30 260 L35 248 L42 258 L48 244 L54 256 L60 244 L66 258 L72 248 L77 260 Z" fill="#FFD700" stroke="#B8860B" stroke-width="1"/>
  <rect x="30" y="258" width="47" height="6" fill="#B8860B" rx="1"/>''')

# ── 15 LA GENEROSIDAD ──────────────────────────────────────────────────────
cards["15_generosidad"] = card_wrap("XV","LA GENEROSIDAD","2 Corintios 9:7", '''
  <rect x="14" y="58" width="252" height="185" fill="#FFF8E1" opacity="0.5" rx="3"/>
  <text x="38" y="95" font-family="serif" font-size="10" fill="#B8860B" opacity="0.6">✦</text>
  <text x="224" y="95" font-family="serif" font-size="10" fill="#B8860B" opacity="0.6">✦</text>
  <text x="38" y="145" font-family="serif" font-size="8" fill="#B8860B" opacity="0.5">✦</text>
  <text x="224" y="145" font-family="serif" font-size="8" fill="#B8860B" opacity="0.5">✦</text>
  <!-- Rays of light from above -->
  <g stroke="#FFD700" stroke-width="1.2" opacity="0.4">
    <line x1="140" y1="62" x2="130" y2="155"/><line x1="140" y1="62" x2="150" y2="155"/>
    <line x1="140" y1="62" x2="110" y2="155"/><line x1="140" y1="62" x2="170" y2="155"/>
  </g>
  <!-- TWO OPEN HANDS clearly visible - large, central, giving downward -->
  <!-- Left open hand palm facing down pouring -->
  <path d="M72 165 Q66 172 66 182 Q66 195 76 200 Q86 205 98 200 Q108 195 110 182 Q110 170 104 164 Q96 158 85 160 Q76 162 72 165Z" fill="#D4A574" stroke="#5A3010" stroke-width="2"/>
  <!-- Left hand fingers spread - clearly visible -->
  <line x1="72" y1="165" x2="65" y2="150" stroke="#D4A574" stroke-width="6" stroke-linecap="round"/>
  <line x1="80" y1="162" x2="76" y2="146" stroke="#D4A574" stroke-width="6" stroke-linecap="round"/>
  <line x1="88" y1="160" x2="87" y2="144" stroke="#D4A574" stroke-width="6" stroke-linecap="round"/>
  <line x1="96" y1="161" x2="98" y2="145" stroke="#D4A574" stroke-width="6" stroke-linecap="round"/>
  <line x1="104" y1="164" x2="110" y2="150" stroke="#D4A574" stroke-width="6" stroke-linecap="round"/>
  <!-- Left hand outlines on fingers -->
  <line x1="65" y1="150" x2="65" y2="163" stroke="#5A3010" stroke-width="1.2"/>
  <line x1="76" y1="146" x2="77" y2="160" stroke="#5A3010" stroke-width="1.2"/>
  <line x1="87" y1="144" x2="88" y2="158" stroke="#5A3010" stroke-width="1.2"/>
  <line x1="98" y1="145" x2="97" y2="159" stroke="#5A3010" stroke-width="1.2"/>
  <line x1="110" y1="150" x2="107" y2="162" stroke="#5A3010" stroke-width="1.2"/>
  <!-- Right open hand - mirrored -->
  <path d="M208 165 Q214 172 214 182 Q214 195 204 200 Q194 205 182 200 Q172 195 170 182 Q170 170 176 164 Q184 158 195 160 Q204 162 208 165Z" fill="#D4A574" stroke="#5A3010" stroke-width="2"/>
  <line x1="208" y1="165" x2="215" y2="150" stroke="#D4A574" stroke-width="6" stroke-linecap="round"/>
  <line x1="200" y1="162" x2="204" y2="146" stroke="#D4A574" stroke-width="6" stroke-linecap="round"/>
  <line x1="192" y1="160" x2="193" y2="144" stroke="#D4A574" stroke-width="6" stroke-linecap="round"/>
  <line x1="184" y1="161" x2="182" y2="145" stroke="#D4A574" stroke-width="6" stroke-linecap="round"/>
  <line x1="176" y1="164" x2="170" y2="150" stroke="#D4A574" stroke-width="6" stroke-linecap="round"/>
  <line x1="215" y1="150" x2="215" y2="163" stroke="#5A3010" stroke-width="1.2"/>
  <line x1="204" y1="146" x2="203" y2="160" stroke="#5A3010" stroke-width="1.2"/>
  <line x1="193" y1="144" x2="192" y2="158" stroke="#5A3010" stroke-width="1.2"/>
  <line x1="182" y1="145" x2="183" y2="159" stroke="#5A3010" stroke-width="1.2"/>
  <line x1="170" y1="150" x2="173" y2="162" stroke="#5A3010" stroke-width="1.2"/>
  <!-- Things falling from hands: bread, coins, fish -->
  <!-- Bread loaf left hand -->
  <path d="M72 202 Q65 208 66 218 Q70 226 82 226 Q94 224 94 216 Q94 206 86 202 Q80 200 72 202Z" fill="#D4A017" stroke="#B8860B" stroke-width="1.5"/>
  <path d="M70 210 Q78 206 90 210" fill="none" stroke="#B8860B" stroke-width="1"/>
  <!-- Coins falling -->
  <circle cx="110" cy="218" r="8" fill="#FFD700" stroke="#B8860B" stroke-width="1.5"/>
  <circle cx="125" cy="235" r="7" fill="#FFD700" stroke="#B8860B" stroke-width="1.5"/>
  <circle cx="108" cy="245" r="6" fill="#B8860B" stroke="#8B6914" stroke-width="1"/>
  <!-- Cross on coins -->
  <line x1="110" y1="215" x2="110" y2="221" stroke="#B8860B" stroke-width="1"/>
  <line x1="107" y1="218" x2="113" y2="218" stroke="#B8860B" stroke-width="1"/>
  <!-- Fish right side -->
  <path d="M172 208 Q178 200 192 202 Q204 206 206 216 Q204 226 192 228 Q178 228 174 220 Q170 214 172 208Z" fill="#1B6BB0" stroke="#0F4F8B" stroke-width="1.5"/>
  <path d="M172 210 Q164 212 158 218 Q164 222 172 220Z" fill="#1B6BB0" stroke="#0F4F8B" stroke-width="1"/>
  <circle cx="196" cy="212" r="2" fill="#FFF"/>
  <!-- More bread + coins scattered -->
  <circle cx="142" cy="252" r="7" fill="#FFD700" stroke="#B8860B" stroke-width="1.5"/>
  <circle cx="158" cy="238" r="6" fill="#FFD700" stroke="#B8860B" stroke-width="1.5"/>
  <path d="M96 258 Q102 252 112 254 Q120 258 118 266 Q114 272 104 270 Q96 268 96 258Z" fill="#D4A017" stroke="#B8860B" stroke-width="1"/>
  <!-- Receiving figures below - small, hands up -->
  <ellipse cx="80" cy="315" rx="10" ry="12" fill="#C8956A" stroke="#5A3010" stroke-width="1.2"/>
  <path d="M70 327 Q68 352 66 378 L94 378 Q92 352 90 327Z" fill="#CC2200" stroke="#8B0000" stroke-width="1"/>
  <path d="M70 338 Q60 330 54 324" fill="none" stroke="#CC2200" stroke-width="7" stroke-linecap="round"/>
  <path d="M90 338 Q100 330 106 324" fill="none" stroke="#CC2200" stroke-width="7" stroke-linecap="round"/>
  <!-- Raised hands receiving -->
  <line x1="56" y1="318" x2="52" y2="305" stroke="#D4A574" stroke-width="5" stroke-linecap="round"/>
  <line x1="63" y1="315" x2="60" y2="302" stroke="#D4A574" stroke-width="5" stroke-linecap="round"/>
  <line x1="103" y1="318" x2="107" y2="305" stroke="#D4A574" stroke-width="5" stroke-linecap="round"/>
  <line x1="110" y1="315" x2="114" y2="302" stroke="#D4A574" stroke-width="5" stroke-linecap="round"/>
  <ellipse cx="185" cy="318" rx="10" ry="12" fill="#D4A574" stroke="#5A3010" stroke-width="1.2"/>
  <path d="M175 330 Q173 355 171 378 L199 378 Q197 355 195 330Z" fill="#1B3A6B" stroke="#0F2870" stroke-width="1"/>
  <line x1="162" y1="318" x2="158" y2="305" stroke="#D4A574" stroke-width="5" stroke-linecap="round"/>
  <line x1="170" y1="315" x2="167" y2="302" stroke="#D4A574" stroke-width="5" stroke-linecap="round"/>
  <path d="M14 362 Q140 348 266 360 L266 418 L14 418 Z" fill="#3A7A20" stroke="#2E6318" stroke-width="1"/>''')

for name, svg in cards.items():
    with open(f"/home/claude/verbum24/imagenes/{name}.svg", "w") as f:
        f.write(svg)
print("Cards 11-15 saved:", list(cards.keys()))
