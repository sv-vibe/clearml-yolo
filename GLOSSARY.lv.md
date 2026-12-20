# CY terminu vārdnīca

[English](./GLOSSARY.md) · [Русский](./GLOSSARY.ru.md) · **Latviešu**

Visās valodās saglabājiet komandrindas atslēgas, lauku nosaukumus un vides mainīgos nemainītus.

## Palaišana un datu glabāšana

| Angļu termins | Latviešu termins | Nozīme sistēmā CY |
| --- | --- | --- |
| <a id="workspace"></a>Workspace | Darba direktorija | Ar `CY_HOME` iestatītā saknes direktorija, kurā projekts raksta failus. |
| <a id="run-directory"></a>Run directory | Palaišanas direktorija | Viena eksperimenta rezultātu direktorija. |
| <a id="training-directory"></a>Training directory | Apmācības direktorija | Apmācības rīka rezultāti, tostarp labākais kontrolpunkts. |
| <a id="hydra-output-directory"></a>Hydra output directory | Hydra izvades direktorija | Palaišanai sagatavotā konfigurācija un Hydra žurnāls. |
| <a id="runtime-scratch-directory"></a>Runtime scratch directory | Pagaidu direktorija | Vienas palaišanas pagaidu faili un saglabātā izvade. |
| <a id="write-containment-rule"></a>Write containment | Rakstīšanas ierobežojums | Projekta faila galīgajam ceļam jāatrodas darba direktorijā. |
| <a id="multirun-tag"></a>Multirun tag | Multirun birka | Kopīga ClearML birka vienas parametru pārbaudes sērijas uzdevumiem. |
| <a id="pipeline"></a>Pipeline / <a id="stage"></a>stage | Apstrādes process / posms | Eksperiments, ko `cy` izpilda vienā uzdevumā, un atsevišķa tā darbība. |
| <a id="pipeline-outcome"></a>Pipeline outcome | Apstrādes rezultāts | Kopējais izpildes statuss un katra posma statuss. |

## Dati un modeļi

| Angļu termins | Latviešu termins | Nozīme sistēmā CY |
| --- | --- | --- |
| <a id="ground-truth"></a>Ground truth | Anotācijas | Ievades anotācijas, tostarp rindas attēliem bez objektiem. |
| <a id="image-without-objects"></a>Image without objects | Attēls bez objektiem | Attēls, kura anotācijas rindā klase un ietvara koordinātas ir tukšas. |
| <a id="clearml-dataset-reference"></a>ClearML dataset reference | Atsauce uz ClearML datu kopu | Norāde uz pabeigtu attālo datu kopu. |
| <a id="prepared-dataset-copy"></a>Prepared dataset copy | Datu kopas darba kopija | Apmācības rīkam sagatavota kopija kešatmiņā. |
| <a id="detector-family"></a>Detector family | Modeļu saime | Detektori ar kopīgu izpildes sistēmu un konfigurācijas shēmu. |
| <a id="model-recipe"></a>Model recipe | Modeļa konfigurācija | Modeļu saime, iestatījumu komplekts un parametri, ko var lietot dažādās viena modeļa komandās. |
| <a id="model-provenance"></a>Model provenance | Modeļa izcelsme | Dati, kas sasaista kontrolpunktu ar tā apmācības avotu. |
| <a id="checkpoint-descriptor"></a>Checkpoint descriptor | Kontrolpunkta apraksts | Kontrolpunktam piesaistītā modeļu saime, iestatījumu komplekts, klases un priekšapstrāde. |
| <a id="model-identity"></a>Model identity | Modeļa identitāte | Modeļa nosaukums un avots darbgrāmatas metadatos un kājenē. |
| <a id="model-reference"></a>Model reference | Atsauce uz modeli | Norāde uz vienu no salīdzināmajiem modeļiem. |
| <a id="output-model"></a>Output Model | Izvades modelis | ClearML uzdevumā reģistrēts kontrolpunkts. |
| <a id="weight-mirror"></a>Weight mirror | Svaru spoguļserveris | Alternatīvs avots fiksētu modeļa failu lejupielādei. |
| <a id="native-cache"></a>Native cache | Iebūvētā kešatmiņa | Kešatmiņa, ko pārvalda modeļa bibliotēka. |
| <a id="batch-size-table"></a>Batch size table | Paketes lieluma tabula | Rediģējami ieteikumi atkarībā no aparatūras, modeļa un attēla izmēra. |
| <a id="transforms-profile"></a>Transforms profile | Pārveidojumu profils | Iebūvētu vai pielāgotu apmācības datu papildināšanas paņēmienu izvēle. |
| <a id="augmentation-pipeline-file"></a>Augmentation pipeline file | Datu papildināšanas fails | Serializēts Albumentations pārveidojums apmācībai. |
| <a id="pipeline-snapshot"></a>Pipeline snapshot | Pārveidojumu momentuzņēmums | Fiksēts pārveidojumu saturs, avota ceļš un kontrolsumma. |

## Novērtēšana un publicēšana

| Angļu termins | Latviešu termins | Nozīme sistēmā CY |
| --- | --- | --- |
| <a id="prediction-provenance"></a>Prediction provenance | Prognožu izcelsme | Saglabāto prognožu kontrolsumma, attēlu nosaukumu veidošanas režīms un pieejamie modeļa identifikācijas dati failā `.provenance.json`. |
| <a id="candidate-model"></a>Candidate model | Kandidātmodelis | Modelis, ko salīdzina ar atsauces modeli. |
| <a id="baseline"></a>Baseline | Atsauces modelis | Modelis, ar kuru CY salīdzina kandidātmodeli. |
| <a id="degraded-class"></a>Degraded class | Klase ar pasliktinājumu | Klase, kurai salīdzināšanā konstatēts būtisks rezultātu kritums. |
| <a id="threshold-calibration"></a>Threshold calibration / <a id="selected-confidence-thresholds"></a>selected thresholds | Sliekšņu kalibrēšana / izvēlētie sliekšņi | Darbības sliekšņu atlase validācijas datos un fiksētais rezultāts. |
| <a id="comparison-manifest"></a>Comparison manifest | Salīdzinājuma manifests | Modeļu identifikācijas dati un pārskatiem nepieciešamo metriku tabulu atrašanās vietas. |
| <a id="dashboard"></a>Dashboard | Metriku tabula | Modeļa metrikas vienai datu kopas daļai. |
| <a id="training-example-count"></a>Training example count | Apmācības piemēru skaits | Sākotnējais apmācības piemēru skaits konkrētajam kontrolpunktam un klasei. |
| <a id="clearml-task"></a>ClearML task / <a id="configuration-object"></a>configuration object | ClearML uzdevums / konfigurācijas objekts | Eksperimenta ieraksts un tam pievienota konfigurācija ar nosaukumu. |
| <a id="fiftyone-preflight"></a>FiftyOne preflight | FiftyOne sākotnējā pārbaude | Ierobežota vizualizācijas sistēmas pārbaude. |
| <a id="run-key"></a>Run key | Palaišanas atslēga | No uzdevuma iegūts identifikators attiecīgās palaišanas laukiem sistēmā FiftyOne. |
| <a id="publication-receipt"></a>Publication receipt | Publicēšanas apliecinājums | Lokāls ieraksts, kas identificē publikāciju, datu kopu un laukus. |
| <a id="tensorrt-engine"></a>TensorRT engine | TensorRT dzinis | Serializēts secināšanas dzinis. |
| <a id="export-metadata"></a>Export metadata | Eksporta metadati | Papildu fails, kas sasaista eksporta rezultātu ar kontrolsummu un izpildes prasībām. |
| <a id="optimization-profile"></a>Optimization profile | Optimizācijas profils | Minimālās, optimālās un maksimālās atbalstītās ievades dimensijas. |
| <a id="reflink-clone"></a>Reflink clone | Reflink kopija | Neatkarīgs fails ar kopīgiem datu blokiem, kas tiek kopēti rakstīšanas brīdī. |
