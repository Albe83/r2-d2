# R2D2 sceglie la stessa risposta quando cambiamo l’ordine delle alternative?

23 dicembre 2026 · ChaosNLI v1.0 · Qwen4-35B IQ3_XXS · Profilo `r2d2-v1`

**In 1.677 domande su 4.645, R2D2 ha cambiato risposta almeno una volta dopo uno scambio delle alternative.** Anche una risposta a cui il modello assegna il 99% può cambiare. Perciò oggi eviterei di autorizzare un’azione automatica sulla sola base di quel numero.

## Un caso reale

Due ipotesi provano a spiegare lo stesso evento. Su 100 persone, 98 hanno scelto H1. Anche l’etichetta originale del dataset indica H1. Abbiamo presentato la domanda a R2D2 nei due ordini possibili.

| Ordine mostrato | Risposta scelta | Peso assegnato a H1 | Peso assegnato a H2 |
|---|---|---:|---:|
| A = H1, B = H2 | B, cioè H2 | 1,24% | 98,76% |
| A = H2, B = H1 | B, cioè H1 | 99,04% | 0,96% |

In entrambi i casi vince B. Il significato della risposta si capovolge. Un controllo che confrontasse solo le lettere dichiarerebbe le due decisioni identiche.

Il caso è verificabile nel file delle predizioni, subset `alphanli`, UID `eb486115-9f35-4537-a5bb-e5bec2a043bd-1`. Lo abbiamo scelto per illustrare il fenomeno. La sua frequenza si misura sull’intero campione.

## Tre domande diverse

| Cosa vogliamo sapere | Come lo misuriamo | Cosa abbiamo trovato |
|---|---|---|
| Sceglie bene? | Confrontiamo la scelta nell’ordine originale con due riferimenti umani. | Su 4.645 domande concorda 3.233 volte con l’etichetta originale e 3.412 volte con la maggioranza dei nuovi voti. |
| Sceglie sempre la stessa cosa? | Spostiamo le opzioni e confrontiamo il significato della risposta. | In 2.968 casi la scelta resta identica in tutti gli ordini. Negli altri 1.677 cambia almeno una volta. |
| Quanto possiamo fidarci dei numeri? | Confrontiamo le probabilità dichiarate con la frequenza di successo su molte domande. | Il peso medio della scelta vincente è 90,46%. L’accordo con l’etichetta originale è 69,60%. |

Una risposta stabile può essere sbagliata. Una risposta corretta può cambiare se spostiamo le opzioni. Per questo misuriamo le due proprietà separatamente.

### Che cosa significa “90%”?

Se una probabilità è ben calibrata, su 100 risposte a cui assegna circa il 90% ci aspettiamo circa 90 successi rispetto al riferimento scelto. È una proprietà di un insieme di casi.

R2D2 prende i pesi delle lettere ammesse e li riporta a una somma del 100%. Il peso più alto è il **picco**. Il campo SystemOne `confidence` misura quanto il picco supera una scelta uniforme. Con due opzioni al 90% e 10%, il picco è 90% e la `confidence` è 80%.

Sul full il picco raggiunge il 99% in 1.975 domande nell’ordine originale. **In 317 di queste, circa una su sei, un altro ordine cambia il vincitore.** Questo conteggio riguarda il picco. I calcoli di calibrazione sotto usano anch’essi il picco.

## Cosa abbiamo misurato sul Bosgame

Il benchmark ha inviato 21.742 richieste a R2D2 tramite `POST /v1/systemone`. R2D2 ha interrogato llama.cpp sulla rotta chat. Ogni richiesta conteneva una domanda `choice`. Tutte le risposte hanno superato la validazione formale. La latenza mediana è stata 308,6 ms e il 95° percentile 321,0 ms. Il test sequenziale ha richiesto 1 h 49 min 35 s.

| Gruppo | Domande | Ordini per domanda | Domande che cambiano scelta |
|---|---:|---:|---:|
| SNLI | 1.514 | 6 | 532 (35,14%) |
| MNLI matched | 1.599 | 6 | 741 (46,34%) |
| αNLI | 1.532 | 2 | 404 (26,37%) |
| Totale | 4.645 | — | 1.677 (36,10%) |

Il 36,10% indica quante domande cambiano **almeno una volta**. Una domanda con sei ordini offre più occasioni di osservare un cambiamento di una con due. Scegliendo due ordini distinti a caso per domanda, la frequenza media di disaccordo è 21,65%.

Nel controllo su 30 domande, una sola ha cambiato risposta durante 20 ripetizioni identiche. Per gli stessi 30 identificativi, nel full ne sono cambiate 9 tra le permutazioni. È un indizio a favore dell’effetto dell’ordine. Il piccolo controllo non quantifica tutto il rumore del sistema.

### Che cosa sappiamo sulla causa?

In αNLI ogni ipotesi compare esattamente una volta in prima posizione e una in seconda. La seconda posizione vince nel 60,84% delle richieste. Poiché la seconda posizione si chiama sempre B, il test non distingue la preferenza per B dalla preferenza per l’ultima posizione.

I dati descrivono il sistema completo con questo prompt. Per attribuire il fenomeno al modello, al prompt o alla quantizzazione occorrono confronti in cui cambia un solo fattore.

## Cosa abbiamo simulato offline

Nessuna nuova chiamata al Bosgame. Abbiamo riutilizzato le probabilità registrate, riallineato le alternative per significato e dato lo stesso peso a ogni domanda.

### 1. Chiedere due volte aiuta?

Per ogni alternativa facciamo la media dei pesi ricevuti nell’ordine originale e in quello inverso. Scegliamo poi l’alternativa con la media più alta.

| Strategia | Richieste per domanda | Accordo con etichetta originale | Accordo con maggioranza |
|---|---:|---:|---:|
| Ordine originale | 1 | 69,60% | 73,46% |
| Originale e inverso | 2 | 71,47% | 78,45% |
| Tutti gli ordini | 2 o 6 | 71,71% | 78,71% |

Rispetto alla maggioranza, l’inversione recupera 421 casi e ne perde 189. Il saldo è **232 accordi in più**. Usare tutti gli ordini aggiunge solo altri 12 accordi netti. Con due alternative entrambi i metodi usano le stesse richieste.

Il vantaggio stimato della doppia richiesta è di 4,99 punti percentuali, con intervallo al 95% da +3,94 a +6,03. Per tutti gli ordini rispetto a due, la differenza è +0,26 punti, con intervallo da −0,30 a +0,84. Su questi dati il vantaggio aggiuntivo è incerto. Il costo in richieste è noto. La latenza di un servizio che le combini resta da misurare.

### 2. Possiamo migliorare con una sola richiesta?

Abbiamo usato 300 domande per stimare due correzioni. Le altre 4.345 servono alla verifica. I risultati di questa tabella vanno confrontati solo tra loro.

- **Correzione della posizione.** Stimiamo il vantaggio medio di ogni lettera nella posizione assegnata. Lo sottraiamo prima di scegliere. Questo può cambiare il vincitore.
- **Temperatura.** Riduciamo gli eccessi di sicurezza. Per esempio, con temperatura 2 una distribuzione 90/10 diventa 75/25. La stessa opzione continua a vincere.

| Una richiesta per decisione | Accordo originale | Accordo maggioranza | Cambia con l’ordine | Errore di calibrazione ↓ | Brier ↓ |
|---|---:|---:|---:|---:|---:|
| Senza correzioni | 70,06% | 73,72% | 35,83% | 20,64 pp | 0,494 |
| Solo temperatura | 70,06% | 73,72% | 35,83% | 3,30 pp | 0,410 |
| Solo posizione | 70,82% | 76,39% | 31,99% | 19,33 pp | 0,466 |
| Posizione e temperatura | 70,82% | 76,39% | 31,99% | 2,35 pp | 0,395 |

**Il miglioramento maggiore riguarda l’affidabilità delle probabilità.** Con entrambe le correzioni la scelta cambia ancora in quasi un terzo dei casi. L’errore di calibrazione di 2,35 punti non significa che sbagliamo solo il 2,35% delle domande.

Le correzioni sono sperimentali. Il servizio non le applica. La temperatura in questa analisi agisce sulle probabilità già raccolte. Il parametro di sampling di llama.cpp rimane invariato.

## Cosa decidere adesso

Manteniamo `r2d2-v1` come controllo. Confrontiamo i [quattro prompt della issue #2](https://github.com/Albe83/r2-d2/issues/2#issuecomment-8006900887) sugli stessi esempi prima di modificare il calcolo delle probabilità. Per un eventuale uso operativo, ripetiamo la verifica su casi reali di instradamento con un riferimento concordato dal team.

ChaosNLI misura inferenza linguistica in inglese. La maggioranza dei 100 voti è un riferimento di consenso. Può divergere dall’etichetta originale. Nei 36 pareggi usiamo il campo `majority_label` fornito dal dataset per replicare il report. Escludendoli, l’accordo iniziale con la maggioranza è 73,79%. Non estendiamo questi risultati a `noul`, `score` o domande con più di tre alternative.

## Dati e riproducibilità

- [Baseline completa alla revisione analizzata](https://github.com/Albe83/r2-d2/tree/1b1e253229a1e92f1480d53c0b4b34741afa5ef0/benchmarks/baselines/baseline-full) · [Report](../benchmarks/baselines/baseline-full/report.md) · [Manifest](../benchmarks/baselines/baseline-full/manifest.json) · [Controllo con ripetizioni](../benchmarks/baselines/baseline-repeat/report.md) · [Commento di fine prova](https://github.com/Albe83/r2-d2/issues/1#issuecomment-8007918014).
- [ChaosNLI, Nie et al., EMNLP 2020](https://arxiv.org/abs/2010.03532). Il manifest registra la revisione del dataset, la quantizzazione e il seed 42. La build del backend risulta sconosciuta. Il codice della raccolta aveva modifiche locali (`git_dirty=true`). Possiamo riprodurre i calcoli sui dati salvati. Una nuova esecuzione potrebbe dare risultati diversi.
- La verifica è esplorativa. I 300 esempi di stima sono i primi 100 per gruppo in ordine di `selection_rank`, gli stessi UID della suite standard. Le predizioni provengono tutte dal full. Gli altri 4.345 esempi sono separati dalla stima, ma abbiamo già esaminato il full. Una conferma indipendente richiede dati nuovi.

<details>
<summary>Metodo numerico e script riproducibile</summary>

Il codice usa Python 3.12, NumPy 2.3.5 e SciPy 1.17.0. Eseguire il blocco dalla radice del repository con le asserzioni attive. Legge il file compresso, controlla lo SHA-256 dei byte decompressi e verifica che ogni domanda contenga tutti gli ordini. Non scarica il dataset e non contatta il server.

Per ciascun numero di alternative stimiamo il bias medio per posizione sui logaritmi naturali delle probabilità. Per ogni ordine sottraiamo prima la media di quella riga. Poi calcoliamo la media per posizione su tutti gli ordini di stima. I valori ottenuti sono circa (−0,998, +0,998) per due opzioni e (−0,662, +0,680, −0,018) per tre. Questi valori descrivono rapporti tra probabilità. La frequenza con cui una lettera arriva prima misura un’altra proprietà.

Applichiamo `softmax((log(p) - bias) / T)`. Stimiamo T minimizzando la log loss rispetto a `old_label` sugli ordini originali dei 300 casi. Otteniamo T ≈ 4,36 senza bias e T ≈ 3,77 dopo la correzione.

Brier è la somma degli errori quadratici sulle alternative rispetto a `old_label`, mediata sulle domande. L’ECE confronta il picco medio con la frequenza di accordo con `old_label` in 10 fasce di ampiezza 0,1. Pesa gli scarti assoluti per la numerosità della fascia. La tabella moltiplica l’ECE per 100 e lo esprime in punti percentuali (pp). Gli intervalli usano 3.000 ricampionamenti appaiati per domanda, seed 42, percentili 2,5 e 97,5.

```python
import gzip, hashlib, json
from collections import defaultdict
from itertools import permutations
from pathlib import Path
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.special import softmax

root = Path("benchmarks/baselines/baseline-full")
raw = gzip.decompress((root / "predictions.jsonl.gz").read_bytes())
meta = json.loads((root / "manifest.json").read_text())
assert hashlib.sha256(raw).hexdigest() == meta["predictions_file"]["sha256"]
groups = defaultdict(dict)
for line in raw.splitlines():
    r = json.loads(line)
    g = groups[r["subset"], r["uid"]]
    order = tuple(r["ordered_keys"])
    assert order not in g and r["validation_result"] == "ok"
    g[order] = r
assert len(groups) == 4645 and sum(map(len, groups.values())) == 21742

# p ha una riga per ordine e una colonna per alternativa semantica.
items = []
for g in groups.values():
    ref = next(iter(g.values()))["reference"]
    keys = tuple(ref["canonical_keys"])
    orders = list(permutations(keys))
    assert set(orders) == set(g) and g[keys]["permutation_index"] == 0
    assert all(r["reference"] == ref for r in g.values())
    p = np.array([[g[o]["probabilities"][k] for k in keys] for o in orders])
    assert np.all(p > 0) and np.allclose(p.sum(1), 1, atol=1e-6, rtol=0)
    assert all(keys[i] == g[o]["semantic_choice"] for i, o in zip(p.argmax(1), orders))
    pos = np.array([[o.index(k) for k in keys] for o in orders])
    items.append((p, pos, keys.index(ref["old_label"]),
                  keys.index(ref["majority_label"]), g[keys]["selection_rank"]))

def report(rows, mode, bias=None, T=1):
    stats = []
    for p, pos, y, h, _ in rows:
        scores = p
        if bias is not None:
            scores = softmax((np.log(p) - bias[p.shape[1]][pos]) / T, axis=1)
        if mode == "reverse":
            scores = (scores + scores[::-1]) / 2
        if mode == "all":
            scores = np.broadcast_to(scores.mean(0), scores.shape)
        v = scores[0]
        w = v.argmax()
        stats.append([w == y, w == h, 1 + v @ v - 2*v[y], v.max(),
                      np.any(scores.argmax(1) != w)])
    a = np.array(stats, dtype=float)
    bins = np.minimum((10*a[:, 3]).astype(int), 9)
    ece = np.abs(np.bincount(bins, weights=a[:, 3]-a[:, 0])).sum()/len(a)
    print(mode, len(a), "old, majority, Brier, picco, flip, ECE",
          np.round(np.r_[a.mean(0), ece], 6))
    return a[:, 1]

base = report(items, "one")
rev = report(items, "reverse")
full = report(items, "all")
print("Accordi guadagnati e persi", (rev > base).sum(), (rev < base).sum())
print("Picco >= 99%", sum(p[0].max() >= .99 for p, *_ in items))
print("Di cui instabili", sum(p[0].max() >= .99 and len(set(p.argmax(1))) > 1
                             for p, *_ in items))

fit = [r for r in items if r[-1] < 100]
test = [r for r in items if r[-1] >= 100]
assert len(fit) == 300 and len(test) == 4345
zero = {n: np.zeros(n) for n in (2, 3)}
bias = {}
for n in (2, 3):
    centered = []
    for p, pos, *_ in fit:
        if p.shape[1] == n:
            z = np.take_along_axis(np.log(p), pos.argsort(1), axis=1)
            centered.extend(z - z.mean(1, keepdims=True))
    bias[n] = np.mean(centered, axis=0)

def temperature(b):
    def loss(t):
        return np.mean([-np.log(softmax((np.log(p[0])-b[len(p[0])])/t)[y])
                        for p, _, y, _, _ in fit])
    return minimize_scalar(loss, bounds=(.1, 20), method="bounded").x

t0, t1 = temperature(zero), temperature(bias)
print("Bias, T senza e con correzione", bias, t0, t1)
report(test, "one")
report(test, "solo T", zero, t0)
report(test, "solo bias", bias)
report(test, "bias + T", bias, t1)

rng = np.random.default_rng(42)
for delta in (rev-base, full-rev):
    estimates = [rng.choice(delta, len(delta)).mean() for _ in range(3000)]
    print("Differenza in punti e IC 95%", 100*delta.mean(),
          100*np.percentile(estimates, [2.5, 97.5]))
```

</details>
