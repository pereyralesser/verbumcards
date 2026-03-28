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

# ── 16 EL PERDÓN ───────────────────────────────────────────────────────────
cards["16_perdon"] = card_wrap("XVI","EL PERDÓN","Lucas 15:20", '''
  <rect x="14" y="58" width="252" height="195" fill="#FFF0E0" opacity="0.5" rx="3"/>
  <text x="38" y="92" font-family="serif" font-size="10" fill="#B8860B" opacity="0.6">✦</text>
  <text x="224" y="92" font-family="serif" font-size="10" fill="#B8860B" opacity="0.6">✦</text>
  <!-- Road path -->
  <path d="M80 255 Q140 240 200 255 L195 340 Q140 330 85 340Z" fill="#D4A574" opacity="0.3" stroke="#C8A050" stroke-width="1"/>
  <!-- FATHER figure - standing, arms wide open -->
  <!-- Head -->
  <ellipse cx="140" cy="148" rx="18" ry="20" fill="#D4A574" stroke="#5A3010" stroke-width="1.5"/>
  <path d="M122 140 Q126 124 140 121 Q154 124 158 140" fill="#F0F0F0"/>
  <!-- White beard -->
  <path d="M124 158 Q126 175 128 184 Q134 192 140 194 Q146 192 152 184 Q154 175 156 158" fill="#F0F0F0" stroke="#E0E0E0" stroke-width="1"/>
  <circle cx="134" cy="147" r="2.5" fill="#4A3000"/><circle cx="146" cy="147" r="2.5" fill="#4A3000"/>
  <path d="M130 162 Q140 167 150 162" fill="none" stroke="#8B6914" stroke-width="1.5"/>
  <!-- Nimbus / halo father -->
  <circle cx="140" cy="146" r="26" fill="none" stroke="#FFD700" stroke-width="1.5" opacity="0.6"/>
  <!-- Body - robe with arms fully spread wide, joyful welcoming -->
  <path d="M122 194 Q118 248 114 310 L166 310 Q162 248 158 194 Z" fill="#CC2200" stroke="#8B0000" stroke-width="1.5"/>
  <!-- LEFT arm spread wide open -->
  <path d="M122 210 Q96 205 72 198" fill="none" stroke="#CC2200" stroke-width="12" stroke-linecap="round"/>
  <path d="M64 192 Q56 186 58 196 Q60 208 70 210 Q80 212 84 205 Q88 197 80 192Z" fill="#D4A574" stroke="#5A3010" stroke-width="1.5"/>
  <line x1="64" y1="194" x2="68" y2="208" stroke="#5A3010" stroke-width="1"/>
  <line x1="72" y1="192" x2="74" y2="207" stroke="#5A3010" stroke-width="1"/>
  <!-- RIGHT arm spread wide open -->
  <path d="M158 210 Q184 205 208 198" fill="none" stroke="#CC2200" stroke-width="12" stroke-linecap="round"/>
  <path d="M216 192 Q224 186 222 196 Q220 208 210 210 Q200 212 196 205 Q192 197 200 192Z" fill="#D4A574" stroke="#5A3010" stroke-width="1.5"/>
  <line x1="216" y1="194" x2="212" y2="208" stroke="#5A3010" stroke-width="1"/>
  <line x1="208" y1="192" x2="206" y2="207" stroke="#5A3010" stroke-width="1"/>
  <!-- SON figure - small, bent, approaching, humble posture -->
  <ellipse cx="165" cy="278" rx="12" ry="14" fill="#C8956A" stroke="#5A3010" stroke-width="1.5"/>
  <path d="M153 272 Q157 260 165 258 Q173 260 177 272" fill="#5A3010"/>
  <circle cx="161" cy="276" r="1.8" fill="#4A3000"/><circle cx="169" cy="276" r="1.8" fill="#4A3000"/>
  <!-- Son body strongly bowed/bent forward (returning humble) -->
  <path d="M153 292 Q148 316 145 345 L182 345 Q181 316 178 292Z" fill="#8B6914" stroke="#6B4F10" stroke-width="1.5"/>
  <!-- Son head bowed down -->
  <path d="M153 294 Q145 302 140 310" fill="none" stroke="#8B6914" stroke-width="10" stroke-linecap="round"/>
  <!-- Son arm reaching out toward father -->
  <path d="M153 302 Q138 295 128 290" fill="none" stroke="#8B6914" stroke-width="8" stroke-linecap="round"/>
  <path d="M120 284 Q112 280 114 290 Q116 299 126 300 Q134 300 135 293Z" fill="#D4A574" stroke="#5A3010" stroke-width="1.5"/>
  <!-- Embrace rays / light between them -->
  <g stroke="#FFD700" stroke-width="1.2" opacity="0.35">
    <line x1="122" y1="210" x2="153" y2="278"/><line x1="140" y1="194" x2="162" y2="270"/>
    <line x1="158" y1="210" x2="176" y2="278"/>
  </g>
  <path d="M14 358 Q140 344 266 356 L266 418 L14 418 Z" fill="#3A7A20" stroke="#2E6318" stroke-width="1"/>''')

# ── 17 LA OBEDIENCIA ───────────────────────────────────────────────────────
cards["17_obediencia"] = card_wrap("XVII","LA OBEDIENCIA","Juan 14:15", '''
  <rect x="14" y="58" width="252" height="195" fill="#EEF0F8" opacity="0.5" rx="3"/>
  <text x="38" y="92" font-family="serif" font-size="10" fill="#B8860B" opacity="0.6">✦</text>
  <text x="224" y="92" font-family="serif" font-size="10" fill="#B8860B" opacity="0.6">✦</text>
  <text x="38" y="148" font-family="serif" font-size="8" fill="#B8860B" opacity="0.5">✦</text>
  <text x="224" y="148" font-family="serif" font-size="8" fill="#B8860B" opacity="0.5">✦</text>
  <!-- Light from above - divine light -->
  <g stroke="#FFD700" stroke-width="1.5" opacity="0.5">
    <line x1="140" y1="62" x2="125" y2="175"/><line x1="140" y1="62" x2="140" y2="175"/>
    <line x1="140" y1="62" x2="155" y2="175"/>
    <line x1="140" y1="62" x2="108" y2="175"/><line x1="140" y1="62" x2="172" y2="175"/>
  </g>
  <circle cx="140" cy="66" r="12" fill="#FFD700" opacity="0.6" stroke="#FFA500" stroke-width="1"/>
  <circle cx="140" cy="66" r="6" fill="#FFE44D"/>
  <!-- LARGE OPEN DOOR - clear symbol -->
  <rect x="98" y="140" width="84" height="130" fill="#F5E6C8" stroke="#8B6914" stroke-width="2.5" rx="3"/>
  <rect x="98" y="140" width="84" height="130" fill="none" stroke="#B8860B" stroke-width="1" rx="3"/>
  <!-- Door frame ornament -->
  <rect x="94" y="136" width="92" height="12" fill="#8B6914" rx="2"/>
  <rect x="94" y="268" width="92" height="8" fill="#8B6914" rx="1"/>
  <!-- Door hinges -->
  <rect x="100" y="155" width="10" height="20" fill="#B8860B" rx="2"/>
  <rect x="100" y="220" width="10" height="20" fill="#B8860B" rx="2"/>
  <!-- Door knob -->
  <circle cx="174" cy="208" r="6" fill="#FFD700" stroke="#B8860B" stroke-width="1.5"/>
  <!-- Doorway light spilling through (door is open) -->
  <path d="M140 148 Q165 148 180 160 L182 262 Q165 268 140 268 Z" fill="#FFE89A" opacity="0.4"/>
  <!-- Light rays through door -->
  <g stroke="#FFD700" stroke-width="1" opacity="0.3">
    <line x1="140" y1="148" x2="115" y2="290"/><line x1="155" y1="150" x2="125" y2="295"/>
    <line x1="170" y1="158" x2="140" y2="300"/>
  </g>
  <!-- Door panels design -->
  <rect x="108" y="152" width="28" height="40" fill="none" stroke="#8B6914" stroke-width="1" rx="2"/>
  <rect x="144" y="152" width="28" height="40" fill="none" stroke="#8B6914" stroke-width="1" rx="2"/>
  <rect x="108" y="200" width="28" height="60" fill="none" stroke="#8B6914" stroke-width="1" rx="2"/>
  <rect x="144" y="200" width="28" height="60" fill="none" stroke="#8B6914" stroke-width="1" rx="2"/>
  <!-- FIGURE kneeling before door - very clear kneeling posture -->
  <ellipse cx="80" cy="218" rx="14" ry="16" fill="#D4A574" stroke="#5A3010" stroke-width="1.5"/>
  <path d="M66 211 Q70 197 80 195 Q90 197 94 211" fill="#6B3A00"/>
  <circle cx="76" cy="216" r="2" fill="#5A3010"/><circle cx="84" cy="216" r="2" fill="#5A3010"/>
  <path d="M74 226 Q80 230 86 226" fill="none" stroke="#5A3010" stroke-width="1.2"/>
  <!-- Body kneeling - bent forward posture -->
  <path d="M66 234 Q60 260 56 285 L102 285 Q100 260 94 234Z" fill="#1B3A6B" stroke="#0F2870" stroke-width="1.5"/>
  <!-- Kneeling legs visible on ground -->
  <path d="M56 285 Q44 292 40 300 L68 300Z" fill="#1B3A6B" stroke="#0F2870" stroke-width="1"/>
  <path d="M102 285 Q114 292 118 300 L90 300Z" fill="#1B3A6B" stroke="#0F2870" stroke-width="1"/>
  <!-- Arms extended toward door (offering/supplication) -->
  <path d="M66 248 Q76 238 92 232" fill="none" stroke="#1B3A6B" stroke-width="9" stroke-linecap="round"/>
  <path d="M90 226 Q98 220 104 225 Q110 231 106 240 Q100 247 92 244 Q85 241 84 234Z" fill="#D4A574" stroke="#5A3010" stroke-width="1.5"/>
  <line x1="92" y1="222" x2="96" y2="240" stroke="#5A3010" stroke-width="1"/>
  <line x1="100" y1="223" x2="102" y2="238" stroke="#5A3010" stroke-width="1"/>
  <path d="M14 348 Q140 334 266 346 L266 418 L14 418 Z" fill="#3A7A20" stroke="#2E6318" stroke-width="1"/>''')

# ── 18 LA PACIENCIA ────────────────────────────────────────────────────────
cards["18_paciencia"] = card_wrap("XVIII","LA PACIENCIA","Santiago 1:3-4", '''
  <rect x="14" y="58" width="252" height="195" fill="#1A0A00" opacity="0.6" rx="3"/>
  <!-- Dark earth above ground line -->
  <path d="M14 195 Q140 182 266 193 L266 255 Q140 245 14 255Z" fill="#3D2008" stroke="#2A1504" stroke-width="1"/>
  <!-- Ground layer -->
  <path d="M14 250 Q140 238 266 248 L266 418 L14 418 Z" fill="#5D3A1A" stroke="#3D2008" stroke-width="1"/>
  <!-- Grass on top of ground -->
  <path d="M14 250 Q140 238 266 248" fill="none" stroke="#3A7A20" stroke-width="3"/>
  <!-- SEED underground - clearly visible, glowing -->
  <ellipse cx="140" cy="220" rx="20" ry="14" fill="#8B6914" stroke="#B8860B" stroke-width="2"/>
  <ellipse cx="140" cy="220" rx="12" ry="8" fill="#D4A017"/>
  <!-- Root emerging from seed -->
  <path d="M140 234 Q138 248 135 256" fill="none" stroke="#5D3A1A" stroke-width="3" stroke-linecap="round"/>
  <path d="M140 234 Q143 248 144 258" fill="none" stroke="#5D3A1A" stroke-width="2" stroke-linecap="round"/>
  <!-- Light rays illuminating seed from above (hope) -->
  <g stroke="#FFD700" stroke-width="1.2" opacity="0.4">
    <line x1="140" y1="195" x2="140" y2="210"/><line x1="128" y1="197" x2="134" y2="210"/>
    <line x1="152" y1="197" x2="146" y2="210"/>
  </g>
  <!-- Horizon - SUN RISING (patient waiting) - warm dawn colors -->
  <path d="M14 140 Q80 130 140 128 Q200 130 266 140 L266 195 Q200 190 140 188 Q80 190 14 195Z" fill="#FF8800" opacity="0.2"/>
  <!-- Dawn horizon glow -->
  <path d="M14 170 Q80 162 140 160 Q200 162 266 170" fill="none" stroke="#FF8800" stroke-width="2" opacity="0.5"/>
  <!-- Rising sun semicircle at horizon -->
  <path d="M100 195 Q100 165 140 162 Q180 165 180 195" fill="#FFD700" stroke="#FFA500" stroke-width="2"/>
  <path d="M112 195 Q112 172 140 169 Q168 172 168 195" fill="#FFE44D" opacity="0.8"/>
  <!-- Sun rays above horizon -->
  <g stroke="#FFA500" stroke-width="1.8" opacity="0.7">
    <line x1="140" y1="162" x2="140" y2="142"/><line x1="162" y1="168" x2="172" y2="152"/>
    <line x1="176" y1="182" x2="192" y2="175"/><line x1="118" y1="168" x2="108" y2="152"/>
    <line x1="104" y1="182" x2="88" y2="175"/>
  </g>
  <!-- Stars in dark sky (night still partly) -->
  <text x="48" y="85" font-family="serif" font-size="12" fill="#FFD700" opacity="0.7">✦</text>
  <text x="215" y="85" font-family="serif" font-size="12" fill="#FFD700" opacity="0.7">✦</text>
  <text x="82" y="75" font-family="serif" font-size="10" fill="#FFD700" opacity="0.6">✦</text>
  <text x="178" y="75" font-family="serif" font-size="10" fill="#FFD700" opacity="0.6">✦</text>
  <text x="125" y="70" font-family="serif" font-size="8" fill="#FFD700" opacity="0.5">✦</text>
  <!-- Small green shoot emerging from ground (hope growing) -->
  <line x1="140" y1="258" x2="140" y2="295" stroke="#3A7A20" stroke-width="3" stroke-linecap="round"/>
  <path d="M140 275 Q150 267 158 270 Q152 278 140 280" fill="#4CAF50" stroke="#388E3C" stroke-width="1"/>
  <path d="M140 285 Q130 277 122 280 Q128 288 140 290" fill="#388E3C" stroke="#2E7D32" stroke-width="1"/>
  <ellipse cx="140" cy="294" rx="5" ry="7" fill="#66BB6A" stroke="#4CAF50" stroke-width="1"/>
  <!-- Person kneeling in soil watching and waiting -->
  <ellipse cx="68" cy="270" rx="11" ry="13" fill="#D4A574" stroke="#5A3010" stroke-width="1.5"/>
  <path d="M57 264 Q61 252 68 250 Q75 252 79 264" fill="#6B3A00"/>
  <circle cx="64" cy="268" r="1.8" fill="#5A3010"/><circle cx="72" cy="268" r="1.8" fill="#5A3010"/>
  <!-- Person bowed looking at ground (waiting) -->
  <path d="M57 283 Q52 305 50 328 L86 328 Q84 305 79 283Z" fill="#8B0000" stroke="#6B0000" stroke-width="1"/>
  <path d="M57 295 Q45 298 40 310 L58 310Z" fill="#8B0000"/>
  <path d="M79 295 Q91 298 95 310 L77 310Z" fill="#8B0000"/>
  <!-- Arms hanging patient, hand pointing to ground/seed -->
  <path d="M57 298 Q47 310 42 322" fill="none" stroke="#8B0000" stroke-width="8" stroke-linecap="round"/>
  <path d="M35 317 Q30 323 33 331 Q37 338 46 337 Q54 336 55 328 Q56 320 48 317Z" fill="#D4A574" stroke="#5A3010" stroke-width="1.5"/>
  <!-- Label for seed -->
  <text x="162" y="225" font-family="Georgia,serif" font-size="9" fill="#FFD700" opacity="0.7" font-style="italic">semilla</text>''')

# ── 19 LA SOLIDARIDAD ──────────────────────────────────────────────────────
cards["19_solidaridad"] = card_wrap("XIX","LA SOLIDARIDAD","Gálatas 6:2", '''
  <rect x="14" y="58" width="252" height="195" fill="#E8F0FB" opacity="0.4" rx="3"/>
  <text x="38" y="90" font-family="serif" font-size="10" fill="#B8860B" opacity="0.6">✦</text>
  <text x="224" y="90" font-family="serif" font-size="10" fill="#B8860B" opacity="0.6">✦</text>
  <!-- CIRCLE OF HANDS - the central clear symbol -->
  <!-- 6 hands forming a visible circle, each from a different figure -->
  <!-- Hand 1 top center -->
  <path d="M140 115 Q150 108 160 113 Q168 120 165 130 Q160 140 150 140 Q140 140 136 132 Q132 122 140 115Z" fill="#D4A574" stroke="#5A3010" stroke-width="1.8"/>
  <line x1="148" y1="108" x2="150" y2="122" stroke="#5A3010" stroke-width="1"/>
  <line x1="156" y1="110" x2="158" y2="124" stroke="#5A3010" stroke-width="1"/>
  <line x1="162" y1="116" x2="162" y2="130" stroke="#5A3010" stroke-width="1"/>
  <!-- Hand 2 top right -->
  <path d="M195 148 Q205 140 215 145 Q222 152 219 163 Q214 172 204 172 Q194 172 191 163 Q188 153 195 148Z" fill="#C8956A" stroke="#5A3010" stroke-width="1.8"/>
  <line x1="204" y1="140" x2="206" y2="154" stroke="#5A3010" stroke-width="1"/>
  <line x1="211" y1="142" x2="213" y2="156" stroke="#5A3010" stroke-width="1"/>
  <!-- Hand 3 bottom right -->
  <path d="M196 210 Q206 204 215 210 Q222 217 218 228 Q212 237 202 236 Q192 235 189 226 Q187 216 196 210Z" fill="#D4B896" stroke="#5A3010" stroke-width="1.8"/>
  <line x1="205" y1="204" x2="206" y2="218" stroke="#5A3010" stroke-width="1"/>
  <line x1="212" y1="208" x2="213" y2="222" stroke="#5A3010" stroke-width="1"/>
  <!-- Hand 4 bottom center -->
  <path d="M140 245 Q150 240 158 246 Q164 253 160 263 Q154 271 144 270 Q134 269 131 260 Q129 250 140 245Z" fill="#C8956A" stroke="#5A3010" stroke-width="1.8"/>
  <line x1="148" y1="240" x2="150" y2="254" stroke="#5A3010" stroke-width="1"/>
  <line x1="155" y1="242" x2="156" y2="256" stroke="#5A3010" stroke-width="1"/>
  <!-- Hand 5 bottom left -->
  <path d="M84 210 Q94 204 103 210 Q110 218 106 228 Q100 237 90 236 Q80 234 77 225 Q75 215 84 210Z" fill="#D4A574" stroke="#5A3010" stroke-width="1.8"/>
  <line x1="92" y1="204" x2="94" y2="218" stroke="#5A3010" stroke-width="1"/>
  <line x1="100" y1="207" x2="101" y2="220" stroke="#5A3010" stroke-width="1"/>
  <!-- Hand 6 top left -->
  <path d="M65 148 Q75 140 85 145 Q92 152 89 162 Q84 172 74 172 Q64 172 61 163 Q58 153 65 148Z" fill="#C8956A" stroke="#5A3010" stroke-width="1.8"/>
  <line x1="73" y1="140" x2="75" y2="154" stroke="#5A3010" stroke-width="1"/>
  <line x1="80" y1="142" x2="82" y2="156" stroke="#5A3010" stroke-width="1"/>
  <!-- Arms connecting to figures around the circle -->
  <!-- Top arm -->
  <line x1="148" y1="135" x2="140" y2="158" stroke="#D4A574" stroke-width="8" stroke-linecap="round"/>
  <!-- Top-right arm -->
  <line x1="205" y1="168" x2="198" y2="192" stroke="#C8956A" stroke-width="8" stroke-linecap="round"/>
  <!-- Bottom-right arm -->
  <line x1="202" y1="232" x2="192" y2="248" stroke="#D4B896" stroke-width="8" stroke-linecap="round"/>
  <!-- Bottom arm -->
  <line x1="148" y1="262" x2="140" y2="245" stroke="#C8956A" stroke-width="8" stroke-linecap="round"/>
  <!-- Bottom-left arm -->
  <line x1="88" y1="228" x2="96" y2="246" stroke="#D4A574" stroke-width="8" stroke-linecap="round"/>
  <!-- Top-left arm -->
  <line x1="74" y1="168" x2="82" y2="190" stroke="#C8956A" stroke-width="8" stroke-linecap="round"/>
  <!-- Center circle glow -->
  <circle cx="140" cy="190" r="28" fill="none" stroke="#FFD700" stroke-width="1.5" opacity="0.4" stroke-dasharray="6,4"/>
  <circle cx="140" cy="190" r="16" fill="#FFD700" opacity="0.15"/>
  <!-- Cross in center -->
  <line x1="140" y1="178" x2="140" y2="202" stroke="#B8860B" stroke-width="2.5"/>
  <line x1="128" y1="190" x2="152" y2="190" stroke="#B8860B" stroke-width="2.5"/>
  <!-- Figures around circle - small heads to indicate people -->
  <ellipse cx="140" cy="100" rx="10" ry="12" fill="#D4A574" stroke="#5A3010" stroke-width="1.2"/><!-- top -->
  <ellipse cx="215" cy="135" rx="10" ry="12" fill="#C8956A" stroke="#5A3010" stroke-width="1.2"/><!-- top right -->
  <ellipse cx="215" cy="225" rx="10" ry="12" fill="#D4A574" stroke="#5A3010" stroke-width="1.2"/><!-- bot right -->
  <ellipse cx="140" cy="285" rx="10" ry="12" fill="#C8956A" stroke="#5A3010" stroke-width="1.2"/><!-- bot -->
  <ellipse cx="65" cy="225" rx="10" ry="12" fill="#D4A574" stroke="#5A3010" stroke-width="1.2"/><!-- bot left -->
  <ellipse cx="65" cy="135" rx="10" ry="12" fill="#C8956A" stroke="#5A3010" stroke-width="1.2"/><!-- top left -->
  <path d="M14 330 Q140 315 266 328 L266 418 L14 418 Z" fill="#3A7A20" stroke="#2E6318" stroke-width="1"/>''')

# ── 20 LA PUREZA ───────────────────────────────────────────────────────────
cards["20_pureza"] = card_wrap("XX","LA PUREZA","Mateo 5:8", '''
  <rect x="14" y="58" width="252" height="195" fill="#E8F5FF" opacity="0.5" rx="3"/>
  <text x="38" y="92" font-family="serif" font-size="10" fill="#B8860B" opacity="0.6">✦</text>
  <text x="224" y="92" font-family="serif" font-size="10" fill="#B8860B" opacity="0.6">✦</text>
  <text x="38" y="145" font-family="serif" font-size="8" fill="#B8860B" opacity="0.5">✦</text>
  <text x="224" y="145" font-family="serif" font-size="8" fill="#B8860B" opacity="0.5">✦</text>
  <!-- Large HEART open, with flame inside and water around - clear symbol -->
  <!-- Water surrounding heart -->
  <ellipse cx="140" cy="205" rx="70" ry="60" fill="#87CEEB" stroke="#1B6BB0" stroke-width="1.5" opacity="0.5"/>
  <!-- Water ripples -->
  <ellipse cx="140" cy="205" rx="82" ry="70" fill="none" stroke="#1B6BB0" stroke-width="1" opacity="0.35"/>
  <ellipse cx="140" cy="205" rx="95" ry="80" fill="none" stroke="#1B6BB0" stroke-width="0.8" opacity="0.2"/>
  <!-- Heart - open/pure shape -->
  <path d="M140 248 C140 248 90 215 90 185 C90 165 106 156 122 162 C130 165 140 176 140 176 C140 176 150 165 158 162 C174 156 190 165 190 185 C190 215 140 248 140 248Z" fill="#F8F0FF" stroke="#9B59B6" stroke-width="2.5"/>
  <!-- Inner heart glow -->
  <path d="M140 240 C140 240 104 215 104 190 C104 175 114 168 124 172 C132 175 140 183 140 183 C140 183 148 175 156 172 C166 168 176 175 176 190 C176 215 140 240 140 240Z" fill="#EDD9FF" opacity="0.7"/>
  <!-- Flame inside heart - clean inner flame -->
  <path d="M140 188 C145 200 152 210 149 222 C146 230 140 234 140 234 C140 234 134 230 131 222 C128 210 135 200 140 188Z" fill="#CC2200" stroke="#8B0000" stroke-width="1.5"/>
  <path d="M140 196 C144 205 148 214 146 222 C144 227 140 230 140 230 C140 230 136 227 134 222 C132 214 136 205 140 196Z" fill="#FF7700" opacity="0.85"/>
  <path d="M140 205 C142 212 144 219 143 224 C142 227 140 229 140 229 C140 229 138 227 137 224 C136 219 138 212 140 205Z" fill="#FFD700" opacity="0.8"/>
  <!-- Water waves clearing around heart - clear blue -->
  <path d="M72 218 Q88 210 104 218" fill="none" stroke="#1B6BB0" stroke-width="2.5" stroke-linecap="round"/>
  <path d="M176 218 Q192 210 208 218" fill="none" stroke="#1B6BB0" stroke-width="2.5" stroke-linecap="round"/>
  <path d="M82 234 Q98 226 114 234" fill="none" stroke="#1B6BB0" stroke-width="2" stroke-linecap="round"/>
  <path d="M166 234 Q182 226 198 234" fill="none" stroke="#1B6BB0" stroke-width="2" stroke-linecap="round"/>
  <!-- Pure white dove above heart -->
  <ellipse cx="140" cy="128" rx="18" ry="11" fill="#FFFFFF" stroke="#C8C8B8" stroke-width="1.5"/>
  <circle cx="152" cy="123" r="9" fill="#FFFFFF" stroke="#C8C8B8" stroke-width="1.5"/>
  <path d="M159 123 L168 120 L166 126Z" fill="#FFA500"/>
  <circle cx="155" cy="121" r="2" fill="#333"/>
  <path d="M132 125 Q114 115 100 120 Q112 126 126 126Z" fill="#FFFFFF" stroke="#CCC" stroke-width="1"/>
  <path d="M148 125 Q166 115 180 120 Q168 126 154 126Z" fill="#FFFFFF" stroke="#CCC" stroke-width="1"/>
  <!-- Stars / light -->
  <circle cx="96" cy="162" r="4" fill="#FFFFFF" stroke="#B8860B" stroke-width="1" opacity="0.7"/>
  <circle cx="184" cy="162" r="4" fill="#FFFFFF" stroke="#B8860B" stroke-width="1" opacity="0.7"/>
  <path d="M14 338 Q140 324 266 336 L266 418 L14 418 Z" fill="#3A7A20" stroke="#2E6318" stroke-width="1"/>''')

for name, svg in cards.items():
    with open(f"/home/claude/verbum24/imagenes/{name}.svg", "w") as f:
        f.write(svg)
print("Cards 16-20 saved:", list(cards.keys()))
