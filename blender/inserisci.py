# Inserisce in index.html le viste 3D con etichette, accanto agli schemi esistenti.
import json, re, sys
from PIL import Image
from html import escape
REPO = '/home/claude/guida-sopravvivenza/'
OUT = '/home/claude/blender/out/'

def anchors(n):
    try: return json.load(open(OUT + n + '.json'))['pts']
    except FileNotFoundError: return {}

def size(n):
    im = Image.open(OUT + n + '.png'); return im.width, im.height

def label(x, y, lines, anchor_pt=None, cls='', align='start'):
    fs = 42; out = []
    if anchor_pt:
        ax, ay = anchor_pt
        wmax = max(len(l) for l in lines)*fs*0.47
        if align == 'start': ex = x - 10 if ax < x else x + wmax + 10
        elif align == 'end': ex = x + 10 if ax > x else x - wmax - 10
        else: ex = x
        ey = y - fs*0.35 if align != 'middle' else (y - fs if ay < y else y + fs*(len(lines)-1) + 12)
        if align == 'middle': ex = x
        out.append(f'<path d="M{ax} {ay} L{ex:.0f} {ey:.0f}" class="ld"/><path d="M{ax} {ay} L{ex:.0f} {ey:.0f}" class="ln"/><circle cx="{ax}" cy="{ay}" r="9" class="dt"/>')
    ta = {'start': 'start', 'end': 'end', 'middle': 'middle'}[align]
    for i, l in enumerate(lines):
        out.append(f'<text x="{x}" y="{y + i*fs*1.12:.0f}" text-anchor="{ta}" class="l3 {cls}">{escape(l)}</text>')
    return ''.join(out)

def arrow(x1, y1, x2, y2):
    import math
    a = math.atan2(y2-y1, x2-x1); h = 34
    p1 = (x2 - h*math.cos(a-0.5), y2 - h*math.sin(a-0.5)); p2 = (x2 - h*math.cos(a+0.5), y2 - h*math.sin(a+0.5))
    return f'<path d="M{x1} {y1} L{x2} {y2} M{p1[0]:.0f} {p1[1]:.0f} L{x2} {y2} L{p2[0]:.0f} {p2[1]:.0f}" class="ar"/>'

# per ogni immagine: descrizione e etichette (x, y, righe, punto o None, classe, allineamento)
S = {
 'rcp': ("Massaggio cardiaco in 3D: soccorritore in ginocchio con le braccia dritte e le mani al centro del torace della persona sdraiata", [
    (760, 175, ["Braccia dritte,", "spalle sopra le mani"], 'spalla', '', 'start'),
    (760, 640, ["Mani una sull'altra,", "al centro del torace"], 'mani', '', 'start')]),
 'pls': ("Posizione laterale di sicurezza vista dall'alto", [
    (60, 150, ["Mano sotto la guancia"], 'mano', '', 'start'),
    (60, 770, ["Braccio a terra ad angolo retto"], 'braccio', '', 'start'),
    (780, 730, ["Gamba di sopra piegata", "ad angolo retto"], 'ginocchio', '', 'start')]),
 'soff_colpi': ("Colpi tra le scapole: la persona che soffoca è piegata in avanti, il soccorritore la sostiene sul petto e la colpisce tra le scapole", [
    (60, 110, ["Fino a 5 colpi tra le scapole,", "con la base del palmo"], 'schiena', '', 'start'),
    (820, 640, ["L'altra mano", "sostiene il petto"], 'petto', '', 'start')]),
 'soff_addome': ("Compressioni sulla pancia: il soccorritore abbraccia da dietro la persona che soffoca e preme con il pugno sopra l'ombelico", [
    (800, 520, ["Pugno tra ombelico", "e costole: tira verso", "di te e in alto"], 'pugno', '', 'start')]),
 'maschera': ("Tre volti con la mascherina FFP2: messa bene, sotto il naso, sul mento", [
    (318, 520, ["SÌ: copre", "naso e mento"], None, 'ok', 'middle'),
    (660, 520, ["NO: naso", "scoperto"], None, 'no', 'middle'),
    (1002, 520, ["NO: sul", "mento"], None, 'no', 'middle')]),
 'laccio': ("Laccio emostatico stretto sull'avambraccio tra la ferita e il gomito, con l'etichetta per l'ora", [
    (760, 610, ["Laccio: 5-7 cm sopra", "la ferita, verso il cuore"], 'laccio', '', 'start'),
    (930, 180, ["Ferita"], 'ferita', 'no', 'start'),
    (120, 520, ["Gomito: mai sopra", "un'articolazione"], 'gomito', '', 'start'),
    (420, 110, ["Scrivi l'ora"], 'etichetta', '', 'start')]),
 'terremoto': ("Stanza durante un terremoto: una persona rannicchiata sotto un tavolo robusto, che ne tiene una gamba", [
    (60, 690, ["Sotto un tavolo robusto,", "tenendone una gamba"], 'tavolo', 'ok', 'start'),
    (40, 120, ["Vano porta nel muro portante"], 'porta', 'ok', 'start'),
    (880, 640, ["Lontano da armadi,", "finestre e lampadari"], 'armadio', 'no', 'start')]),
 'frane': ("Frana che scende dritta lungo il pendio e una persona che si sposta di lato", [
    (40, 560, ["La frana scende", "dritta a valle"], 'frana', 'no', 'start'),
    (860, 430, ["Spostati di lato", "e verso l'alto"], 'persona', 'ok', 'start')]),
 'allerta': ("Palazzo in sezione durante un'alluvione: interrato pieno d'acqua, piano terra e strada allagati, una persona al primo piano", [
    (40, 800, ["Interrato: mai"], 'interrato', 'no', 'start'),
    (40, 420, ["Piano terra allagato"], 'pianoterra', 'no', 'start'),
    (620, 140, ["Sali ai piani alti"], 'persona', 'ok', 'start'),
    (930, 640, ["Non andare in strada", "né in auto"], 'strada', 'no', 'start')]),
 'fuoco_mat': ("Esca, legnetti e legna a confronto con una scatola di fiammiferi", [
    (60, 110, ["Esca: fine come capelli"], 'esca', '', 'start'),
    (430, 620, ["Legnetti: da fiammifero a dito"], 'legnetti', '', 'start'),
    (640, 140, ["Legna: grossa come un polso"], 'legna', '', 'start'),
    (60, 560, ["fiammiferi, per misura"], 'fiammiferi', '', 'start')]),
 'fuoco_str': ("Due strutture per il fuoco dentro un cerchio di pietre: la tenda a cono e la capanna a strati incrociati", [
    (330, 70, ["Tenda (a cono)"], 'tenda', '', 'start'),
    (760, 90, ["Capanna (a strati)"], 'capanna', '', 'start')]),
 'incendi': ("Incendio nel bosco spinto dal vento: zona già bruciata, fronte del fuoco e una persona che si allontana di lato lungo la strada", [
    (40, 250, ["Zona già bruciata"], 'bruciato', '', 'start'),
    (560, 250, ["Fronte del fuoco"], 'fronte', 'no', 'start'),
    (720, 780, ["Via di fuga: di lato,", "lungo la strada"], 'persona', 'ok', 'start')]),
 'mareggiate': ("Mareggiata: un'onda si rompe sul molo dove c'è una persona; un'altra guarda da lontano sulla passeggiata", [
    (800, 140, ["NO: sul molo"], 'molo', 'no', 'start'),
    (760, 660, ["SÌ: lontano dalla riva"], 'riva', 'ok', 'start')]),
 'industriale': ("Stanza chiusa durante un incidente industriale: panno bagnato sotto la porta, nastro sulle fessure della finestra, condizionatore spento, radio a pile accesa", [
    (60, 720, ["Panno bagnato", "sotto la porta"], 'panno', '', 'start'),
    (300, 210, ["Nastro sulle fessure"], 'nastro', '', 'start'),
    (560, 90, ["Condizionatore spento"], 'clima', '', 'start'),
    (780, 650, ["Radio a pile accesa"], 'radio', '', 'start')]),
 'generatore': ("Casa con un generatore acceso nel box pieno di fumo e un altro generatore sul prato, lontano dalla casa", [
    (420, 130, ["NO: nel box o in casa"], 'box', 'no', 'start'),
    (640, 780, ["SÌ: all'aperto, ad almeno", "6 m da porte e finestre"], 'gen2', 'ok', 'start')]),
 'bastone': ("Bastone piantato al sole con due ombre e due sassi alle punte: il primo segno e quello 15 minuti dopo", [
    (180, 160, ["Bastone"], 'bastone', '', 'start'),
    (760, 220, ["1° segno = ovest"], 'uno', 'no', 'start'),
    (860, 480, ["2° segno, 15 min", "dopo = est"], 'due', 'bl', 'start')]),
 'dove': ("Profilo di un versante con i posti dove non fermarsi e il pianoro dove montare la tenda", [
    (30, 140, ["Cresta: fulmini"], 'cresta', 'no', 'start'),
    (440, 215, ["Albero secco"], 'albero', 'no', 'start'),
    (290, 780, ["Qui: piano, riparato"], 'tenda', 'ok', 'start'),
    (780, 790, ["Letto del torrente"], 'torrente', 'no', 'start'),
    (1290, 160, ["Sotto pareti"], 'parete', 'no', 'end')]),
 'tettoia': ("Tettoia vista dal lato del vento: palo legato tra due alberi, rami inclinati, copertura di foglie e letto di foglie secche", [
    (1040, 190, ["Palo legato", "tra due alberi"], (995, 395), '', 'start'),
    (40, 150, ["Copertura spessa", "di rami e foglie"], (470, 330), '', 'start'),
    (330, 820, ["Rami inclinati fino a terra"], (640, 650), '', 'start'),
    (960, 680, ["Letto di", "foglie secche"], (830, 570), '', 'start')]),
}
EXTRA = {
 'incendi': arrow(300, 110, 520, 110) + '<text x="300" y="78" class="l3">VENTO</text>',
 'tettoia': arrow(60, 760, 250, 640) + arrow(60, 620, 230, 512) + '<text x="40" y="580" transform="rotate(-32 40 580)" class="l3">VENTO</text>',
}

def svg(n):
    w, h = size(n); desc, labels = S[n]; A = anchors(n); parts = []
    for (x, y, lines, a, cls, al) in labels:
        pt = A.get(a) if isinstance(a, str) else a
        parts.append(label(x, y, lines, pt, cls, al))
    return (f'<div class="v3d"><svg viewBox="0 0 {w} {h}" role="img" aria-label="{escape(desc)}">'
            f'<image href="img/{n}.webp" width="{w}" height="{h}"/>{EXTRA.get(n, "")}{"".join(parts)}</svg></div>')

PLACE = [
 ("Sezione di un palazzo", ['allerta']), ("Vista dall'alto di un pendio", ['frane']), ("Tre grandezze di materiale", ['fuoco_mat']),
 ("Due strutture viste di lato", ['fuoco_str']), ("Stanza vista di lato durante una scossa", ['terremoto']), ("Vista dall'alto: il vento soffia", ['incendi']),
 ("Vista di lato di un molo", ['mareggiate']), ("Stanza vista dall'interno durante un incidente", ['industriale']), ("Generatore:", ['generatore']),
 ("Come si indossa la mascherina", ['maschera']), ("Massaggio cardiaco visto di lato", ['rcp']), ("Sequenza per il soffocamento", ['soff_colpi', 'soff_addome']),
 ("Braccio visto di lato", ['laccio']), ("Metodo del bastone", ['bastone']), ("Profilo di un versante", ['dove']), ("Tettoia vista di lato", ['tettoia']),
]
s = open(REPO + 'index.html').read()
s = re.sub(r'<div class="v3d">.*?</svg></div>', '', s, flags=re.S)          # rieseguibile
s = re.sub(r'<figure class="pls3d">.*?</figure>\n', '', s, flags=re.S)
for key, names in PLACE:
    i = s.index('aria-label="' + key); j = s.index('</svg>', i) + len('</svg>')
    s = s[:j] + ''.join(svg(n) for n in names) + s[j:]
# posizione laterale: figura nuova
k = s.index('<p class="small">Se il respiro peggiora o diventa a singhiozzo')
s = s[:k] + '<figure class="pls3d">' + svg('pls') + '<figcaption>Posizione laterale di sicurezza vista dall\'alto: testa inclinata indietro, mano sotto la guancia, braccio a terra e gamba di sopra piegati ad angolo retto.</figcaption></figure>\n  ' + s[k:]
css = ('.v3d{margin-top:12px}.v3d svg{border-radius:10px}.pls3d .v3d{margin-top:0}'
       '.l3{font:700 42px Barlow,system-ui,sans-serif;fill:#15191c;paint-order:stroke;stroke:#fff;stroke-width:11px;stroke-linejoin:round}'
       '.l3.ok{fill:#16753f}.l3.no{fill:#b3261e}.l3.bl{fill:#1d5f8a}'
       '.v3d .ln{stroke:#15191c;stroke-width:4;fill:none}.v3d .ld{stroke:#fff;stroke-width:11;fill:none;stroke-linecap:round}.v3d .dt{fill:#15191c;stroke:#fff;stroke-width:4}'
       '.v3d .ar{stroke:#2b3741;stroke-width:12;fill:none;stroke-linecap:round;stroke-linejoin:round}')
if '.v3d{' not in s:
    s = s.replace('figcaption{font-size:14.5px;color:var(--mute);margin-top:8px}', 'figcaption{font-size:14.5px;color:var(--mute);margin-top:8px}\n' + css, 1)
else:
    s = re.sub(r'\.v3d\{margin-top.*?stroke-linejoin:round\}(?=\n)', css, s, flags=re.S)
open(REPO + 'index.html', 'w').write(s)
print('ok', s.count('class="v3d"'))
