# Guida di sopravvivenza

Web app installabile che funziona anche senza internet: allerte e alluvioni a Genova, frane, terremoto, incendi boschivi, mareggiate, incidenti industriali, blackout, pandemie, primo soccorso, acqua potabile, fuoco, orientamento, riparo, kit di emergenza, piano di famiglia, torcia SOS e GPS.

**Sito:** https://icetrouble-sketch.github.io/guida-sopravvivenza/

## File
- `index.html` — tutta l'app (testi, disegni, strumenti)
- `sw.js` — salva l'app sul telefono per l'uso offline. **A ogni aggiornamento cambia `VERSIONE`.**
- `manifest.webmanifest`, `icon-192.png`, `icon-512.png` — installazione sul telefono
- `fonts/` — caratteri Barlow (SIL Open Font License)
- `img/` — viste 3D dei disegni, fatte con Blender (formato WebP, salvate anche per l'uso offline)
- `blender/` — script delle scene 3D (`lib.py` contiene il manichino e le impostazioni comuni; `inserisci.py` mette immagini ed etichette in `index.html`)
- `aggiungi-icone.py` — inserisce in `index.html` le icone Tabler e Healthicons (MIT) usate

I dati personali (kit, piano di famiglia) restano solo sul telefono di chi usa l'app.
