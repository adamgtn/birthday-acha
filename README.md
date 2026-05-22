# Happy Birthday Acha — Interactive Motion Web

Single-file HTML birthday card buat Acha dari Marklee.

## Struktur Project

```
birthday-acha/
├── template.html       # Source HTML/CSS/JS (edit di sini!)
├── build.py            # Script buat embed assets ke 1 file HTML
├── assets/
│   ├── 1.png ... 9.png # Chibi character images
│   └── music.mp3       # NCT LAB - MARK "Child"
└── README.md
```

## Cara Build

```bash
python3 build.py
```

Output: `dist/happy_birthday_acha.html` — single file ~9.6MB yang bisa dibuka di browser apa aja atau di-upload ke static host (Netlify Drop, GitHub Pages, Vercel).

## Cara Edit

**Edit `template.html`** — di situ semua source code-nya:
- HTML structure dari 10 scene (intro + 8 cerita + finale) ada di `<section data-scene="N">`
- CSS variables buat theme di `:root { ... }` (warna, font)
- JS di akhir file dibagi modul: `Audio`, `BgParticles`, `Fx`, `Story`
- Gambar pakai placeholder `{{IMG_1}}` sampai `{{IMG_9}}` yang akan di-replace pas build
- Musik pakai placeholder `{{MUSIC_MP3}}`

**Quick edits:**
- Ganti dialog: cari `data-typed="..."` di tiap scene
- Ganti warna: edit CSS variables di `:root` (cari `--peach`, `--rose`, dll)
- Ganti gambar: replace file `assets/1.png` ... `assets/9.png` (jaga nama file-nya)
- Ganti musik: replace `assets/music.mp3` lalu rebuild
- Tambah scene: copy salah satu `<section data-scene="N">` + tambah handler di JS bawah pakai `Story.on(N, async (scene) => { ... })`

## Fitur Tech

- **Web Audio API** untuk SFX (chime, pop, arpeggio) — generated, no files needed
- **MP3 background music** loop dengan fade in/out
- **Two canvases**: bg-canvas (dreamy particles always on), fx-canvas (confetti/fireworks bursts)
- **State machine** scene controller dengan transisi fade+scale
- **Typewriter effect** untuk dialog bubbles
- **Per-scene interactions**: tap pita, blow lilin, POP confetti, gift exchange, wish words, fireworks
- **Mobile responsive** dengan layout stack/alternating side-by-side

## Test di Browser

Setelah build, buka langsung:
```bash
python3 -m http.server 8000
# lalu buka http://localhost:8000/dist/happy_birthday_acha.html
```

Atau drag-drop file HTML-nya ke browser tab.
