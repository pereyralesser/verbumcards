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

# ── 06 LA CREACIÓN ─────────────────────────────────────────────────────────
cards["06_creacion"] = card_wrap("VI","LA CREACIÓN","Colosenses 1:16", '''
  <rect x="14" y="58" width="252" height="195" fill="#87CEEB" opacity="0.3" rx="3"/>
  <circle cx="78" cy="106" r="30" fill="#FFD700" stroke="#FFA500" stroke-width="1.5"/>
  <circle cx="78" cy="106" r="22" fill="#FFE44D"/>
  <circle cx="74" cy="103" r="2.5" fill="#8B6914"/><circle cx="83" cy="103" r="2.5" fill="#8B6914"/>
  <path d="M72 111 Q78 116 85 111" fill="none" stroke="#8B6914" stroke-width="1.5"/>
  <g stroke="#FFA500" stroke-width="1.8" opacity="0.8">
    <line x1="78" y1="68" x2="78" y2="56"/><line x1="101" y1="78" x2="110" y2="70"/>
    <line x1="112" y1="100" x2="124" y2="98"/><line x1="55" y1="78" x2="46" y2="70"/>
    <line x1="44" y1="100" x2="32" y2="98"/>
  </g>
  <path d="M215 78 Q230 87 230 100 Q230 116 215 126 Q228 116 228 100 Q228 87 215 78Z" fill="#FFD700" opacity="0.75"/>
  <!-- Tree trunk -->
  <rect x="128" y="258" width="24" height="55" fill="#5D4037" stroke="#4E342E" stroke-width="1.5" rx="3"/>
  <line x1="132" y1="258" x2="132" y2="313" stroke="#795548" stroke-width="1.5" opacity="0.5"/>
  <!-- Tree canopy layers -->
  <ellipse cx="140" cy="248" rx="62" ry="52" fill="#2E7D32" stroke="#1B5E20" stroke-width="1.5"/>
  <ellipse cx="140" cy="236" rx="52" ry="42" fill="#388E3C" stroke="#2E7D32" stroke-width="1"/>
  <ellipse cx="140" cy="224" rx="42" ry="33" fill="#43A047"/>
  <ellipse cx="140" cy="213" rx="32" ry="25" fill="#4CAF50"/>
  <ellipse cx="140" cy="203" rx="22" ry="17" fill="#66BB6A"/>
  <!-- Bird on branch -->
  <ellipse cx="182" cy="198" rx="9" ry="5.5" fill="#1B3A6B" stroke="#0F2870" stroke-width="1"/>
  <circle cx="188" cy="195" r="6" fill="#1B3A6B" stroke="#0F2870" stroke-width="1"/>
  <path d="M192 195 L200 192 L198 197Z" fill="#B8860B"/>
  <path d="M176 197 Q180 190 186 192" fill="#1B5E8B" stroke="#1B5E8B" stroke-width="1"/>
  <!-- Deer right side -->
  <ellipse cx="218" cy="308" rx="22" ry="14" fill="#8B2020" stroke="#6B1010" stroke-width="1.5"/>
  <circle cx="236" cy="295" r="11" fill="#8B2020" stroke="#6B1010" stroke-width="1.5"/>
  <line x1="208" y1="322" x2="206" y2="344" stroke="#8B2020" stroke-width="4.5" stroke-linecap="round"/>
  <line x1="216" y1="322" x2="214" y2="344" stroke="#8B2020" stroke-width="4.5" stroke-linecap="round"/>
  <line x1="224" y1="322" x2="222" y2="344" stroke="#8B2020" stroke-width="4.5" stroke-linecap="round"/>
  <line x1="232" y1="320" x2="230" y2="342" stroke="#8B2020" stroke-width="4.5" stroke-linecap="round"/>
  <path d="M234 287 Q240 276 246 268 Q249 263 246 258" fill="none" stroke="#6B1010" stroke-width="2"/>
  <path d="M241 273 Q247 268 252 263" fill="none" stroke="#6B1010" stroke-width="1.5"/>
  <circle cx="238" cy="294" r="2" fill="#1A0800"/>
  <!-- Human figure arms open -->
  <ellipse cx="66" cy="278" rx="12" ry="14" fill="#D4A574" stroke="#5A3010" stroke-width="1.5"/>
  <path d="M54 271 Q58 261 66 259 Q74 261 78 271" fill="#8B4513"/>
  <path d="M54 292 Q52 320 50 345 L82 345 Q80 320 78 292 Z" fill="#CC2200" stroke="#8B0000" stroke-width="1"/>
  <path d="M54 302 Q36 295 24 288" fill="none" stroke="#CC2200" stroke-width="9" stroke-linecap="round"/>
  <path d="M78 302 Q96 295 108 288" fill="none" stroke="#CC2200" stroke-width="9" stroke-linecap="round"/>
  <!-- Heart on ground -->
  <path d="M140 348 C140 348 122 334 122 322 C122 312 130 307 136 311 C138 312 140 317 140 317 C140 317 142 312 144 311 C150 307 158 312 158 322 C158 334 140 348 140 348Z" fill="#CC2200" stroke="#8B0000" stroke-width="1.5"/>
  <path d="M14 345 Q140 330 266 342 L266 418 L14 418 Z" fill="#3A7A20" stroke="#2E6318" stroke-width="1"/>
  <!-- Small flowers -->
  <circle cx="38" cy="358" r="7" fill="#FF69B4" stroke="#CC3399" stroke-width="1"/>
  <circle cx="38" cy="358" r="3.5" fill="#FFD700"/>
  <circle cx="245" cy="356" r="7" fill="#FF69B4" stroke="#CC3399" stroke-width="1"/>
  <circle cx="245" cy="356" r="3.5" fill="#FFD700"/>
  <text x="38" y="118" font-family="serif" font-size="10" fill="#B8860B" opacity="0.6">✦</text>
  <text x="218" y="138" font-family="serif" font-size="8" fill="#B8860B" opacity="0.5">✦</text>''')

# ── 07 LO SAGRADO ──────────────────────────────────────────────────────────
cards["07_sagrado"] = card_wrap("VII","LO SAGRADO","1 Corintios 3:16", '''
  <ellipse cx="140" cy="260" rx="108" ry="185" fill="#FFD700" opacity="0.08"/>
  <g stroke="#FFD700" stroke-width="1.2" opacity="0.5">
    <line x1="140" y1="68" x2="140" y2="50"/><line x1="172" y1="80" x2="185" y2="68"/>
    <line x1="192" y1="108" x2="208" y2="104"/><line x1="188" y1="145" x2="205" y2="148"/>
    <line x1="108" y1="80" x2="95" y2="68"/><line x1="88" y1="108" x2="72" y2="104"/>
    <line x1="92" y1="145" x2="75" y2="148"/>
  </g>
  <!-- Nimbus -->
  <circle cx="140" cy="175" r="70" fill="#FFD700" opacity="0.12"/>
  <circle cx="140" cy="175" r="64" fill="none" stroke="#FFD700" stroke-width="2.5"/>
  <circle cx="140" cy="175" r="60" fill="none" stroke="#B8860B" stroke-width="1"/>
  <!-- Crown with cross -->
  <path d="M106 136 L111 118 L119 132 L127 114 L134 128 L140 108 L146 128 L153 114 L161 132 L169 118 L174 136 Z" fill="#FFD700" stroke="#B8860B" stroke-width="1"/>
  <rect x="106" y="133" width="68" height="10" fill="#B8860B" stroke="#8B6914" stroke-width="0.5" rx="1"/>
  <circle cx="120" cy="130" r="3.5" fill="#CC2200" stroke="#8B0000" stroke-width="0.5"/>
  <circle cx="140" cy="127" r="3.5" fill="#1B3A6B" stroke="#0F2870" stroke-width="0.5"/>
  <circle cx="160" cy="130" r="3.5" fill="#CC2200" stroke="#8B0000" stroke-width="0.5"/>
  <rect x="138" y="106" width="4" height="16" fill="#8B0000"/>
  <rect x="133" y="111" width="14" height="4" fill="#8B0000"/>
  <!-- Head white beard -->
  <ellipse cx="140" cy="178" rx="32" ry="36" fill="#D4A574" stroke="#5A3010" stroke-width="1.5"/>
  <path d="M108 162 Q113 140 140 136 Q167 140 172 162" fill="#F0F0F0" stroke="#E0E0E0" stroke-width="1"/>
  <path d="M112 182 Q116 202 118 214 Q129 226 140 228 Q151 226 162 214 Q164 202 168 182" fill="#F0F0F0" stroke="#E0E0E0" stroke-width="1"/>
  <circle cx="130" cy="174" r="3.5" fill="#4A3000"/><circle cx="150" cy="174" r="3.5" fill="#4A3000"/>
  <path d="M125 163 Q130 160 135 163" fill="none" stroke="#F0F0F0" stroke-width="2"/>
  <path d="M145 163 Q150 160 155 163" fill="none" stroke="#F0F0F0" stroke-width="2"/>
  <!-- Large golden robe -->
  <path d="M92 218 Q86 288 83 398 L197 398 Q194 288 188 218 Z" fill="#B8860B" stroke="#8B6914" stroke-width="1.5"/>
  <path d="M108 218 Q104 288 102 398 L140 398 Q138 288 136 218Z" fill="#8B0000" opacity="0.7"/>
  <path d="M172 218 Q176 288 178 398 L197 398 Q194 288 188 218Z" fill="#8B6914" opacity="0.6"/>
  <!-- Right hand blessing - very clear -->
  <path d="M188 238 Q208 228 222 218" fill="none" stroke="#B8860B" stroke-width="14" stroke-linecap="round"/>
  <path d="M218 210 Q226 204 232 208 Q238 213 236 222 Q233 230 224 232 Q216 234 212 228 Z" fill="#D4A574" stroke="#5A3010" stroke-width="1.5"/>
  <line x1="222" y1="208" x2="226" y2="225" stroke="#5A3010" stroke-width="1"/>
  <line x1="228" y1="206" x2="230" y2="222" stroke="#5A3010" stroke-width="1"/>
  <!-- Left hand orb - very clear -->
  <path d="M92 238 Q72 228 58 218" fill="none" stroke="#B8860B" stroke-width="14" stroke-linecap="round"/>
  <circle cx="46" cy="212" r="22" fill="#FFD700" stroke="#B8860B" stroke-width="2"/>
  <circle cx="46" cy="212" r="16" fill="#FFE44D"/>
  <line x1="46" y1="196" x2="46" y2="228" stroke="#8B0000" stroke-width="2.5"/>
  <line x1="32" y1="210" x2="60" y2="210" stroke="#8B0000" stroke-width="2.5"/>
  <ellipse cx="46" cy="212" rx="22" ry="8" fill="none" stroke="#B8860B" stroke-width="1" opacity="0.5"/>''')

# ── 08 LA TEMPLANZA ────────────────────────────────────────────────────────
cards["08_templanza"] = card_wrap("VIII","LA TEMPLANZA","Gálatas 5:22-23", '''
  <!-- Stars -->
  <text x="40" y="88" font-family="serif" font-size="12" fill="#B8860B" opacity="0.7">✦</text>
  <text x="222" y="88" font-family="serif" font-size="12" fill="#B8860B" opacity="0.7">✦</text>
  <text x="30" y="140" font-family="serif" font-size="9" fill="#B8860B" opacity="0.6">✦</text>
  <text x="232" y="140" font-family="serif" font-size="9" fill="#B8860B" opacity="0.6">✦</text>
  <text x="40" y="195" font-family="serif" font-size="8" fill="#B8860B" opacity="0.5">✦</text>
  <text x="222" y="195" font-family="serif" font-size="8" fill="#B8860B" opacity="0.5">✦</text>
  <!-- Wings -->
  <path d="M140 140 Q112 128 86 138 Q100 148 118 146 Q130 144 137 145Z" fill="#CC2200" stroke="#8B0000" stroke-width="1"/>
  <path d="M140 140 Q168 128 194 138 Q180 148 162 146 Q150 144 143 145Z" fill="#CC2200" stroke="#8B0000" stroke-width="1"/>
  <path d="M140 140 Q108 124 80 136 Q96 147 116 146" fill="#FFD700" opacity="0.6"/>
  <path d="M140 140 Q172 124 200 136 Q184 147 164 146" fill="#FFD700" opacity="0.6"/>
  <path d="M100 143 Q88 136 80 140" fill="none" stroke="#8B0000" stroke-width="1.5"/>
  <path d="M118 145 Q106 138 98 141" fill="none" stroke="#8B0000" stroke-width="1.5"/>
  <path d="M180 143 Q192 136 200 140" fill="none" stroke="#8B0000" stroke-width="1.5"/>
  <path d="M162 145 Q174 138 182 141" fill="none" stroke="#8B0000" stroke-width="1.5"/>
  <!-- Nimbus + head -->
  <circle cx="140" cy="126" r="24" fill="none" stroke="#FFD700" stroke-width="2"/>
  <circle cx="140" cy="126" r="19" fill="#FFE89A" opacity="0.4"/>
  <ellipse cx="140" cy="126" rx="16" ry="18" fill="#D4A574" stroke="#5A3010" stroke-width="1.5"/>
  <path d="M124 118 Q128 104 140 102 Q152 104 156 118" fill="#C8A050"/>
  <circle cx="136" cy="124" r="2.5" fill="#5A3010"/><circle cx="144" cy="124" r="2.5" fill="#5A3010"/>
  <path d="M135 133 Q140 137 145 133" fill="none" stroke="#5A3010" stroke-width="1.5"/>
  <!-- Body robe -->
  <path d="M124 144 Q120 192 116 252 L164 252 Q160 192 156 144 Z" fill="#1B3A6B" stroke="#0F2870" stroke-width="1"/>
  <rect x="118" y="192" width="44" height="8" fill="#B8860B" rx="2" stroke="#8B6914" stroke-width="0.5"/>
  <!-- LEFT arm + RED jug (hot water) - very clear -->
  <path d="M124 162 Q100 172 82 184" fill="none" stroke="#1B3A6B" stroke-width="10" stroke-linecap="round"/>
  <!-- Red jug - clear shape -->
  <path d="M58 170 L58 215 Q58 225 68 225 L84 225 Q94 225 94 215 L94 170 Z" fill="#CC2200" stroke="#8B0000" stroke-width="2"/>
  <ellipse cx="76" cy="170" rx="18" ry="6" fill="#AA1800" stroke="#8B0000" stroke-width="1.5"/>
  <ellipse cx="76" cy="170" rx="15" ry="4" fill="#CC2200"/>
  <path d="M94 185 Q106 182 108 190 Q106 198 94 200" fill="none" stroke="#8B0000" stroke-width="2.5"/>
  <!-- RED water stream falling clearly -->
  <path d="M68 225 Q65 242 62 260 Q60 275 64 285" fill="none" stroke="#CC2200" stroke-width="5" stroke-linecap="round"/>
  <path d="M78 225 Q76 242 75 262" fill="none" stroke="#FF3300" stroke-width="3" stroke-linecap="round" opacity="0.7"/>
  <!-- RIGHT arm + BLUE jug (cold water) -->
  <path d="M156 162 Q180 172 198 184" fill="none" stroke="#1B3A6B" stroke-width="10" stroke-linecap="round"/>
  <!-- Blue jug - clear shape -->
  <path d="M196 250 L196 295 Q196 305 206 305 L222 305 Q232 305 232 295 L232 250 Z" fill="#1B6BB0" stroke="#0F4F8B" stroke-width="2"/>
  <ellipse cx="214" cy="250" rx="18" ry="6" fill="#0F4F8B" stroke="#0F3870" stroke-width="1.5"/>
  <ellipse cx="214" cy="250" rx="15" ry="4" fill="#1B6BB0"/>
  <path d="M196 265 Q184 262 182 270 Q184 278 196 280" fill="none" stroke="#0F4F8B" stroke-width="2.5"/>
  <!-- BLUE water received -->
  <path d="M206 305 Q204 320 203 338" fill="none" stroke="#1B6BB0" stroke-width="4" stroke-linecap="round"/>
  <!-- Mixing pool visible -->
  <ellipse cx="128" cy="310" rx="38" ry="14" fill="#7B44AA" stroke="#5A2090" stroke-width="2"/>
  <ellipse cx="128" cy="310" rx="28" ry="9" fill="#9955BB" opacity="0.6"/>
  <text x="110" y="314" text-anchor="middle" font-family="serif" font-size="8" fill="#F0E0FF" opacity="0.8">mezcla</text>
  <!-- Plants -->
  <line x1="58" y1="348" x2="58" y2="316" stroke="#2E7D32" stroke-width="2.5"/>
  <path d="M58 330 Q46 322 40 312 Q50 318 58 325" fill="#388E3C"/>
  <path d="M58 320 Q70 312 76 302 Q66 308 58 315" fill="#43A047"/>
  <ellipse cx="58" cy="312" rx="8" ry="10" fill="#4CAF50" stroke="#388E3C" stroke-width="1"/>
  <line x1="210" y1="348" x2="210" y2="316" stroke="#2E7D32" stroke-width="2.5"/>
  <path d="M210 330 Q222 322 228 312 Q218 318 210 325" fill="#388E3C"/>
  <path d="M210 320 Q198 312 192 302 Q202 308 210 315" fill="#43A047"/>
  <ellipse cx="210" cy="312" rx="8" ry="10" fill="#4CAF50" stroke="#388E3C" stroke-width="1"/>
  <path d="M14 352 Q140 337 266 350 L266 418 L14 418 Z" fill="#3A7A20" stroke="#2E6318" stroke-width="1"/>''')

# ── 09 LA VERDAD ───────────────────────────────────────────────────────────
cards["09_verdad"] = card_wrap("IX","LA VERDAD","Juan 8:32", '''
  <rect x="14" y="58" width="252" height="165" fill="#87CEEB" opacity="0.3" rx="3"/>
  <!-- Big sun -->
  <circle cx="140" cy="115" r="52" fill="#FFE44D" opacity="0.5"/>
  <circle cx="140" cy="115" r="38" fill="#FFD700" stroke="#FFA500" stroke-width="1.5"/>
  <circle cx="140" cy="115" r="28" fill="#FFE88A"/>
  <g stroke="#FFA500" stroke-width="2.5" opacity="0.8">
    <line x1="140" y1="66" x2="140" y2="50"/><line x1="168" y1="76" x2="178" y2="62"/>
    <line x1="186" y1="100" x2="200" y2="96"/><line x1="182" y1="130" x2="196" y2="136"/>
    <line x1="162" y1="154" x2="170" y2="166"/><line x1="112" y1="76" x2="102" y2="62"/>
    <line x1="94" y1="100" x2="80" y2="96"/><line x1="98" y1="130" x2="84" y2="136"/>
    <line x1="118" y1="154" x2="110" y2="166"/>
  </g>
  <text x="38" y="92" font-family="serif" font-size="10" fill="#B8860B" opacity="0.7">✦</text>
  <text x="228" y="92" font-family="serif" font-size="10" fill="#B8860B" opacity="0.7">✦</text>
  <text x="35" y="148" font-family="serif" font-size="8" fill="#B8860B" opacity="0.5">✦</text>
  <text x="230" y="148" font-family="serif" font-size="8" fill="#B8860B" opacity="0.5">✦</text>
  <!-- Large open book center -->
  <path d="M42 256 L140 240 L238 256 L238 312 L140 296 L42 312 Z" fill="#F5F0E0" stroke="#8B6914" stroke-width="2"/>
  <line x1="140" y1="240" x2="140" y2="296" stroke="#8B0000" stroke-width="2"/>
  <path d="M42 256 L42 312 L37 314 L37 253Z" fill="#8B6914" opacity="0.5"/>
  <line x1="54" y1="261" x2="137" y2="246" stroke="#C0A882" stroke-width="1"/>
  <line x1="54" y1="269" x2="137" y2="254" stroke="#C0A882" stroke-width="1"/>
  <line x1="54" y1="277" x2="137" y2="262" stroke="#C0A882" stroke-width="1"/>
  <line x1="54" y1="285" x2="137" y2="270" stroke="#C0A882" stroke-width="1"/>
  <line x1="54" y1="293" x2="137" y2="278" stroke="#C0A882" stroke-width="1"/>
  <line x1="143" y1="246" x2="226" y2="261" stroke="#C0A882" stroke-width="1"/>
  <line x1="143" y1="254" x2="226" y2="269" stroke="#C0A882" stroke-width="1"/>
  <line x1="143" y1="262" x2="226" y2="277" stroke="#C0A882" stroke-width="1"/>
  <line x1="143" y1="270" x2="226" y2="285" stroke="#C0A882" stroke-width="1"/>
  <line x1="143" y1="278" x2="226" y2="293" stroke="#C0A882" stroke-width="1"/>
  <!-- Cross cup -->
  <path d="M116 312 Q112 326 114 338 Q119 350 140 353 Q161 350 166 338 Q168 326 164 312 Z" fill="#3A7A20" stroke="#2E6318" stroke-width="1.5"/>
  <rect x="134" y="353" width="12" height="14" fill="#2E6318"/>
  <ellipse cx="140" cy="368" rx="18" ry="5" fill="#2E6318"/>
  <line x1="140" y1="316" x2="140" y2="338" stroke="#FFD700" stroke-width="2.5"/>
  <line x1="131" y1="325" x2="149" y2="325" stroke="#FFD700" stroke-width="2.5"/>
  <!-- Left figure red hat+robe -->
  <path d="M60 210 Q63 195 72 190 Q81 195 84 210 Z" fill="#CC2200" stroke="#8B0000" stroke-width="1"/>
  <rect x="56" y="208" width="30" height="6" fill="#8B0000" rx="1"/>
  <ellipse cx="71" cy="226" rx="14" ry="16" fill="#C8956A" stroke="#5A3010" stroke-width="1.5"/>
  <circle cx="67" cy="224" r="2" fill="#5A3010"/><circle cx="75" cy="224" r="2" fill="#5A3010"/>
  <path d="M56 242 Q53 278 51 320 L91 320 Q89 278 86 242 Z" fill="#CC2200" stroke="#8B0000" stroke-width="1"/>
  <path d="M86 260 Q105 252 118 246" fill="none" stroke="#CC2200" stroke-width="9" stroke-linecap="round"/>
  <ellipse cx="120" cy="244" rx="8" ry="5" fill="#C8956A" stroke="#5A3010" stroke-width="1.2"/>
  <!-- Right figure blue veil -->
  <path d="M188 205 Q198 196 208 205 Q213 214 211 224 L188 224 Q186 214 188 205Z" fill="#1B3A6B" stroke="#0F2870" stroke-width="1"/>
  <rect x="186" y="220" width="27" height="5" fill="#B8860B" rx="1"/>
  <ellipse cx="199" cy="233" rx="13" ry="15" fill="#D4A574" stroke="#5A3010" stroke-width="1.5"/>
  <circle cx="195" cy="231" r="2" fill="#5A3010"/><circle cx="203" cy="231" r="2" fill="#5A3010"/>
  <path d="M185 248 Q183 280 181 320 L217 320 Q215 280 213 248 Z" fill="#CC2200" stroke="#8B0000" stroke-width="1"/>
  <path d="M185 265 Q167 257 154 251" fill="none" stroke="#CC2200" stroke-width="9" stroke-linecap="round"/>
  <ellipse cx="152" cy="249" rx="8" ry="5" fill="#D4A574" stroke="#5A3010" stroke-width="1.2"/>
  <path d="M14 368 Q140 354 266 366 L266 418 L14 418 Z" fill="#3A7A20" stroke="#2E6318" stroke-width="1"/>''')

# ── 10 LA PAZ ──────────────────────────────────────────────────────────────
cards["10_paz"] = card_wrap("X","LA PAZ","Juan 14:27", '''
  <rect x="14" y="58" width="252" height="220" fill="#87CEEB" opacity="0.4" rx="3"/>
  <!-- Sun -->
  <circle cx="140" cy="105" r="42" fill="#FFE44D" opacity="0.5"/>
  <circle cx="140" cy="105" r="30" fill="#FFD700" stroke="#FFA500" stroke-width="1.5"/>
  <circle cx="140" cy="105" r="22" fill="#FFEE88"/>
  <g stroke="#FFA500" stroke-width="2" opacity="0.9">
    <line x1="140" y1="64" x2="140" y2="50"/><line x1="164" y1="72" x2="172" y2="60"/>
    <line x1="178" y1="93" x2="192" y2="88"/><line x1="175" y1="122" x2="190" y2="128"/>
    <line x1="116" y1="72" x2="108" y2="60"/><line x1="102" y1="93" x2="88" y2="88"/>
    <line x1="105" y1="122" x2="90" y2="128"/>
  </g>
  <!-- Stars -->
  <text x="36" y="88" font-family="serif" font-size="11" fill="#1B3A6B" opacity="0.8">✦</text>
  <text x="226" y="88" font-family="serif" font-size="11" fill="#1B3A6B" opacity="0.8">✦</text>
  <text x="26" y="140" font-family="serif" font-size="9" fill="#1B3A6B" opacity="0.7">✦</text>
  <text x="234" y="140" font-family="serif" font-size="9" fill="#1B3A6B" opacity="0.7">✦</text>
  <text x="44" y="185" font-family="serif" font-size="9" fill="#1B3A6B" opacity="0.6">✦</text>
  <text x="220" y="185" font-family="serif" font-size="9" fill="#1B3A6B" opacity="0.6">✦</text>
  <text x="82" y="232" font-family="serif" font-size="7" fill="#1B3A6B" opacity="0.5">✦</text>
  <text x="185" y="238" font-family="serif" font-size="7" fill="#1B3A6B" opacity="0.5">✦</text>
  <text x="116" y="222" font-family="serif" font-size="7" fill="#1B3A6B" opacity="0.4">✦</text>
  <text x="148" y="228" font-family="serif" font-size="7" fill="#1B3A6B" opacity="0.4">✦</text>
  <!-- Dove - very clear white bird -->
  <ellipse cx="140" cy="170" rx="26" ry="16" fill="#FFFFFF" stroke="#C8C8B8" stroke-width="1.5"/>
  <circle cx="158" cy="163" r="13" fill="#FFFFFF" stroke="#C8C8B8" stroke-width="1.5"/>
  <path d="M169 163 L180 159 L178 166Z" fill="#FFA500" stroke="#CC8800" stroke-width="1"/>
  <circle cx="163" cy="160" r="2.5" fill="#333"/>
  <circle cx="162" cy="159" r="1" fill="#FFF"/>
  <!-- Left wing spread -->
  <path d="M128 166 Q106 150 78 157 Q94 164 112 166 Q120 167 126 167Z" fill="#FFFFFF" stroke="#C8C8B8" stroke-width="1.5"/>
  <path d="M128 166 Q104 147 72 152 Q88 161 108 165" fill="#F0F0F0" opacity="0.8"/>
  <path d="M108 163 Q96 156 86 159" fill="none" stroke="#BBB" stroke-width="1"/>
  <path d="M120 165 Q108 158 100 161" fill="none" stroke="#BBB" stroke-width="1"/>
  <!-- Right wing spread -->
  <path d="M152 166 Q174 150 202 157 Q186 164 168 166 Q160 167 154 167Z" fill="#FFFFFF" stroke="#C8C8B8" stroke-width="1.5"/>
  <path d="M152 166 Q176 147 208 152 Q192 161 172 165" fill="#F0F0F0" opacity="0.8"/>
  <path d="M172 163 Q184 156 194 159" fill="none" stroke="#BBB" stroke-width="1"/>
  <!-- Olive branch - clear green -->
  <path d="M178 162 Q192 155 204 150 Q196 156 184 162" fill="#3A7A20" stroke="#2E6318" stroke-width="1.5"/>
  <ellipse cx="188" cy="154" rx="6" ry="3.5" fill="#4CAF50" stroke="#388E3C" stroke-width="1" transform="rotate(-25 188 154)"/>
  <ellipse cx="196" cy="150" rx="6" ry="3.5" fill="#4CAF50" stroke="#388E3C" stroke-width="1" transform="rotate(-20 196 150)"/>
  <ellipse cx="192" cy="158" rx="5" ry="3" fill="#388E3C" transform="rotate(-35 192 158)"/>
  <!-- Columns -->
  <rect x="20" y="248" width="28" height="152" fill="#CC2200" stroke="#8B0000" stroke-width="1.5"/>
  <rect x="14" y="238" width="40" height="16" fill="#B8860B" stroke="#8B6914" stroke-width="1" rx="2"/>
  <rect x="14" y="398" width="40" height="12" fill="#B8860B" rx="1"/>
  <line x1="30" y1="254" x2="30" y2="398" stroke="#FF3333" stroke-width="1.2" opacity="0.5"/>
  <line x1="37" y1="254" x2="37" y2="398" stroke="#FF3333" stroke-width="1.2" opacity="0.5"/>
  <rect x="232" y="248" width="28" height="152" fill="#1B3A6B" stroke="#0F2870" stroke-width="1.5"/>
  <rect x="226" y="238" width="40" height="16" fill="#B8860B" stroke="#8B6914" stroke-width="1" rx="2"/>
  <rect x="226" y="398" width="40" height="12" fill="#B8860B" rx="1"/>
  <line x1="240" y1="254" x2="240" y2="398" stroke="#2A4F8F" stroke-width="1.2" opacity="0.5"/>
  <line x1="247" y1="254" x2="247" y2="398" stroke="#2A4F8F" stroke-width="1.2" opacity="0.5"/>
  <!-- Hills / ground -->
  <path d="M14 335 Q80 316 140 320 Q200 316 266 335 L266 418 L14 418 Z" fill="#3A7A20" stroke="#2E6318" stroke-width="1"/>
  <!-- Water stream -->
  <path d="M62 368 Q140 352 218 365" fill="none" stroke="#1B6BB0" stroke-width="8" stroke-linecap="round" opacity="0.65"/>
  <!-- Left figure (man blue) -->
  <ellipse cx="82" cy="298" rx="15" ry="17" fill="#D4A574" stroke="#5A3010" stroke-width="1.5"/>
  <path d="M67 290 Q72 275 82 273 Q92 275 97 290" fill="#C8A050"/>
  <circle cx="78" cy="296" r="2.2" fill="#5A3010"/><circle cx="86" cy="296" r="2.2" fill="#5A3010"/>
  <path d="M77 305 Q82 309 87 305" fill="none" stroke="#5A3010" stroke-width="1.2"/>
  <path d="M67 315 Q65 352 62 392 L102 392 Q100 352 97 315 Z" fill="#1B3A6B" stroke="#0F2870" stroke-width="1"/>
  <path d="M67 332 Q58 342 50 348" fill="none" stroke="#1B3A6B" stroke-width="3" stroke-linecap="round"/>
  <!-- Left praying hands raised - clear -->
  <path d="M72 330 Q82 315 92 330" fill="none" stroke="#D4A574" stroke-width="5" stroke-linecap="round"/>
  <ellipse cx="72" cy="332" rx="7" ry="5" fill="#D4A574" stroke="#5A3010" stroke-width="1.2"/>
  <ellipse cx="92" cy="332" rx="7" ry="5" fill="#D4A574" stroke="#5A3010" stroke-width="1.2"/>
  <!-- Right figure (woman red) -->
  <path d="M190" fill="none"/>
  <path d="M184 295 Q188 280 198 278 Q210 278 213 295Z" fill="#B8860B" stroke="#8B6914" stroke-width="1"/>
  <rect x="182" y="291" width="30" height="5" fill="#8B6914" rx="1"/>
  <ellipse cx="198" cy="306" rx="15" ry="17" fill="#D4A574" stroke="#5A3010" stroke-width="1.5"/>
  <circle cx="194" cy="304" r="2.2" fill="#5A3010"/><circle cx="202" cy="304" r="2.2" fill="#5A3010"/>
  <path d="M193 314 Q198 318 203 314" fill="none" stroke="#5A3010" stroke-width="1.2"/>
  <path d="M183 323 Q181 358 179 392 L217 392 Q215 358 213 323 Z" fill="#CC2200" stroke="#8B0000" stroke-width="1"/>
  <!-- Right praying hands raised - clear -->
  <path d="M188 338 Q198 323 208 338" fill="none" stroke="#D4A574" stroke-width="5" stroke-linecap="round"/>
  <ellipse cx="188" cy="340" rx="7" ry="5" fill="#D4A574" stroke="#5A3010" stroke-width="1.2"/>
  <ellipse cx="208" cy="340" rx="7" ry="5" fill="#D4A574" stroke="#5A3010" stroke-width="1.2"/>''')

for name, svg in cards.items():
    with open(f"/home/claude/verbum24/imagenes/{name}.svg", "w") as f:
        f.write(svg)
print("Cards 6-10 saved:", list(cards.keys()))
