# Guida di sopravvivenza

Web app installabile che funziona anche senza internet: allerte e alluvioni a Genova, frane, terremoto, incendi boschivi, mareggiate, incidenti industriali, blackout, pandemie, primo soccorso, acqua potabile, fuoco, orientamento, riparo, kit di emergenza, piano di famiglia, torcia SOS e GPS.

**Sito:** https://icetrouble-sketch.github.io/guida-sopravvivenza/

## File
- `index.html` — tutta l'app (testi, disegni, strumenti)
- `sw.js` — salva l'app sul telefono per l'uso offline. **A ogni aggiornamento cambia `VERSIONE`.**
- `manifest.webmanifest`, `icon-192.png`, `icon-512.png` — installazione sul telefono
- `fonts/` — caratteri Archivo (ovunque) e Source Serif 4 corsivo (solo nomi latini e acque sulla carta), SIL Open Font License
- `carta/` — carta topografica di Genova ponente dal rilievo NASA SRTM: `genera.py` crea `sestri.json`, `ombra.webp` e `curve.svg`
- `img/sfondi/` — foto di sfondo da Wikimedia Commons (autori e licenze nella pagina Fonti)
- `img/` — viste 3D dei disegni, fatte con Blender (formato WebP, salvate anche per l'uso offline)
- `blender/` — script delle scene 3D (`lib.py` contiene il manichino e le impostazioni comuni; `inserisci.py` mette immagini ed etichette in `index.html`)
- `aggiungi-icone.py` — inserisce in `index.html` le icone Tabler e Healthicons (MIT) usate

I dati personali (kit, piano di famiglia) restano solo sul telefono di chi usa l'app.

## Sistema grafico (v3.0)
- **Foto di sfondo** in testa a Qui, Manuale e ai capitoli, con un velo scuro sotto i titoli. Le istruzioni stanno sempre su fondo pieno.
- **Colori**: ardesia `#20282c` e bianco. Arancio = dove sei e cosa fare adesso; rosso = pericolo o divieto; verde = sicuro. I colori dell'allerta sono quelli ufficiali.
- Qui, Rischi, Manuale e Pronti sono sempre scure (classe `.scura`); il pulsante del tema cambia i capitoli.
- **Riquadro `.subito`**: tre azioni prese dal testo del capitolo; numerate solo dove vanno fatte in ordine.
- L'indice del capitolo (`.salti`) si crea da solo dai titoli `h3`.
- Barra in basso su telefono, atlante laterale da 1000 px in su.
