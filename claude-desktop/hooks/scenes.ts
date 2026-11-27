// Melty Pink SVG backdrops for the Claude Desktop Code tab.
// All colors derive directly from Chrome's "Pink Aura - Pastel Aesthetic Theme" (v1.2).
// Every SVG id contains a hyphen (mp-*) so the desktop sanitizer never strips it.

const STILL = '@media (prefers-reduced-motion: reduce) { * { animation: none !important } }'

function svgOpen(style: string, defs: string): string {
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1000" width="100%" height="100%" preserveAspectRatio="xMidYMid slice"><style>${style} ${STILL}</style><defs>${defs}</defs>`
}

function softGlow(id: string, color: string, peak: number): string {
  return `<radialGradient id="${id}"><stop offset="0" stop-color="${color}" stop-opacity="${peak}"/><stop offset="0.55" stop-color="${color}" stop-opacity="${(peak * 0.45).toFixed(3)}"/><stop offset="1" stop-color="${color}" stop-opacity="0"/></radialGradient>`
}

/**
 * Melty Pink (default): faithful to Chrome Pink Aura's pastel pink & rose palette.
 * Keeps the central conversation column calm in soft milky pink (#f8e6f0) while
 * breathing rose auras (#f0b4c8, #dca0b4, #f0cddf) drift gently around the corners.
 */
export function meltyPinkSvg(): string {
  const style = [
    '.mp-drift{animation:mp-float 48s ease-in-out infinite alternate}',
    '.mp-drift-b{animation:mp-float-b 64s ease-in-out infinite alternate}',
    '.mp-pulse{animation:mp-breathe 28s ease-in-out infinite alternate}',
    '.mp-petal{animation:mp-rise 54s linear infinite}',
    '@keyframes mp-float{from{transform:translate(-48px,-24px) scale(0.97)}to{transform:translate(48px,26px) scale(1.04)}}',
    '@keyframes mp-float-b{from{transform:translate(40px,22px) scale(1.03)}to{transform:translate(-44px,-28px) scale(0.96)}}',
    '@keyframes mp-breathe{from{opacity:0.72}to{opacity:1}}',
    '@keyframes mp-rise{from{transform:translateY(0);opacity:0}15%{opacity:0.85}85%{opacity:0.65}to{transform:translateY(-1080px);opacity:0}}',
  ].join('')

  const defs = [
    '<linearGradient id="mp-base" x1="0" y1="0" x2="1" y2="1">',
    '<stop offset="0" stop-color="#f0cddf"/>',
    '<stop offset="0.48" stop-color="#f8e6f0"/>',
    '<stop offset="1" stop-color="#f2d7e4"/>',
    '</linearGradient>',
    '<radialGradient id="mp-center-veil" cx="0.5" cy="0.5" r="0.55">',
    '<stop offset="0" stop-color="#fdf5f9" stop-opacity="0.72"/>',
    '<stop offset="0.65" stop-color="#f8e6f0" stop-opacity="0.32"/>',
    '<stop offset="1" stop-color="#f8e6f0" stop-opacity="0"/>',
    '</radialGradient>',
    softGlow('mp-aura-frame', '#f0b4c8', 0.78),
    softGlow('mp-aura-rose', '#dca0b4', 0.56),
    softGlow('mp-aura-toolbar', '#ebc3d7', 0.65),
    softGlow('mp-aura-white', '#ffffff', 0.72),
    softGlow('mp-aura-berry', '#8c465f', 0.14),
  ].join('')

  return `${svgOpen(style, defs)}
<rect width="1600" height="1000" fill="url(#mp-base)"/>
<g class="mp-drift">
  <ellipse cx="180" cy="140" rx="580" ry="420" fill="url(#mp-aura-frame)"/>
  <ellipse cx="1440" cy="860" rx="640" ry="460" fill="url(#mp-aura-rose)"/>
</g>
<g class="mp-drift-b">
  <ellipse cx="1460" cy="130" rx="540" ry="380" fill="url(#mp-aura-toolbar)"/>
  <ellipse cx="160" cy="900" rx="560" ry="400" fill="url(#mp-aura-frame)"/>
</g>
<ellipse class="mp-pulse" cx="800" cy="40" rx="740" ry="220" fill="url(#mp-aura-white)"/>
<ellipse class="mp-pulse" cx="1520" cy="520" rx="340" ry="360" fill="url(#mp-aura-berry)" style="animation-delay:-11s"/>
<ellipse class="mp-pulse" cx="90" cy="540" rx="320" ry="340" fill="url(#mp-aura-berry)" style="animation-delay:-19s"/>
<circle class="mp-petal" cx="110" cy="1050" r="36" fill="url(#mp-aura-white)" style="animation-delay:-6s"/>
<circle class="mp-petal" cx="1490" cy="1060" r="44" fill="url(#mp-aura-white)" style="animation-delay:-24s"/>
<circle class="mp-petal" cx="1390" cy="1040" r="24" fill="url(#mp-aura-frame)" style="animation-delay:-39s"/>
<circle class="mp-petal" cx="210" cy="1070" r="28" fill="url(#mp-aura-frame)" style="animation-delay:-16s"/>
<rect width="1600" height="1000" fill="url(#mp-center-veil)"/>
</svg>`
}

/**
 * Melty Pink Milk: airier, whiter milky-pink canvas (#fdf5f9) with delicate rose corners
 * for maximum reading comfort during long coding sessions.
 */
export function meltyPinkMilkSvg(): string {
  const style = [
    '.mpm-drift{animation:mpm-float 56s ease-in-out infinite alternate}',
    '.mpm-drift-b{animation:mpm-float-b 72s ease-in-out infinite alternate}',
    '@keyframes mpm-float{from{transform:translate(-36px,-18px)}to{transform:translate(36px,18px)}}',
    '@keyframes mpm-float-b{from{transform:translate(32px,16px)}to{transform:translate(-32px,-20px)}}',
  ].join('')

  const defs = [
    '<linearGradient id="mp-milk-base" x1="0" y1="0" x2="1" y2="1">',
    '<stop offset="0" stop-color="#f8e6f0"/>',
    '<stop offset="0.5" stop-color="#fdf5f9"/>',
    '<stop offset="1" stop-color="#f9ebf3"/>',
    '</linearGradient>',
    softGlow('mp-milk-pink', '#f0b4c8', 0.45),
    softGlow('mp-milk-rose', '#ebc3d7', 0.42),
    softGlow('mp-milk-white', '#ffffff', 0.85),
  ].join('')

  return `${svgOpen(style, defs)}
<rect width="1600" height="1000" fill="url(#mp-milk-base)"/>
<g class="mpm-drift">
  <ellipse cx="140" cy="120" rx="540" ry="380" fill="url(#mp-milk-pink)"/>
  <ellipse cx="1480" cy="880" rx="580" ry="420" fill="url(#mp-milk-rose)"/>
</g>
<g class="mpm-drift-b">
  <ellipse cx="1460" cy="140" rx="480" ry="340" fill="url(#mp-milk-rose)"/>
  <ellipse cx="160" cy="900" rx="500" ry="340" fill="url(#mp-milk-pink)"/>
</g>
<ellipse cx="800" cy="500" rx="760" ry="520" fill="url(#mp-milk-white)"/>
</svg>`
}
