# Datu kopas

[English](./datasets.md) · [Русский](./datasets.ru.md) · **Latviešu**

Norādiet YOLO datu kopas YAML failu komandai [cy-ground-truth](../commands/cy-ground-truth.lv.md). Pārbaudiet, vai katrai attēlu mapei ir atbilstošas anotācijas un klašu ID atbilst nosaukumu secībai. Pirms apmācības pārbaudiet iegūto [CSV failu](ground-truth.lv.md).

```yaml
# data/dataset.yaml: изображения в data/images/{train,val}, метки в data/labels/{train,val}
train: images/train
val: images/val
names:
  0: car
  1: person
```

## Apmācības kopija

Komandas `cy` un `cy-train` pārbauda CSV un kopē sākotnējos attēlus. Kešatmiņu norādiet ar `dataset_cache_dir`. Glabājiet to zem `CY_HOME`, ārpus palaidiena mapes.

YOLO noklusējums ir `dataset_format=flat`. CY saglabā sākotnējos failu nosaukumus mapē `images/<split>/` un ieraksta atbilstošos teksta failus mapē `labels/<split>/`. Katrā daļā failu nosaukumiem bez paplašinājuma jābūt unikāliem, neņemot vērā burtu reģistru. Ja `a.jpg` un `A.png` ir vienā daļā, pirms apmācības pārdēvējiet vienu no tiem. No vecām konfigurācijām izņemiet `dataset_format=ndjson` vai nomainiet vērtību uz `flat`. CY brīdina, lieto `flat` un vairs neveido `dataset.ndjson`.

Citi modeļi izmanto `coco` ar numurētiem attēliem un failu `_annotations.coco.json` katrā daļā. Validācijas mape ir `valid/`.

Abiem formātiem glabājiet sākotnējos attēlus un kešatmiņu vienā failu sistēmā, lai Linux varētu koplietot datu blokus (reflink). Izmaiņas sagatavotajā kopijā neietekmē oriģinālu. NFSv4.2 serverim un tā failu sistēmai jāatbalsta izvēles operācija `CLONE`. Ja klonēšana nav pieejama, CY izveido parastu kopiju.

Pēc kešatmiņas lietošanas CY pārbauda tās saknes failu `.last_reflink`. Ja UTC laika zīmoga nav, tas ir nederīgs vai pagājušas vismaz 30 dienas, komanda var aizņemt vairāk laika, kamēr CY meklē [attēlu dublikātus](../commands/cy-dedup.lv.md) sagatavotajās datu kopās. CY izlaiž bloķētos ierakstus un atstāj dublikātus neskartus, ja klonēšana nav pieejama. Pēc sekmīgas pārbaudes CY atjaunina laika zīmogu. Kļūme neietekmē apmācības rezultātus. Nākamajā kešatmiņas lietošanas reizē CY mēģina vēlreiz.

### Attēlu atkārtota izmantošana dažādos diskos un pārvaldītās versijās

Gatavojot jaunu datu kopu, CY izmanto attēlus, kas atrodas kešatmiņas ierīcē, tieši no avota. Ja attēli ir citā ierīcē, mainīgajā `CVETA2_GLOBAL_CONFIG` norādiet ceļu uz kopīgo cveta2 YAML failu. Sarakstā `cache_folders` iekļaujiet abas saknes mapes. CY pārbauda spoguļkopijas norādītajā secībā un kešatmiņas ierīcē meklē tieši tādu pašu ceļu `images/<organization>/<project>.<ID>/...`. CY spoguļkopijas tikai lasa.

Pārvaldītām versijām CY var arī atrast vietējo attēlu no `expected_parent` norādītās versijas, izmantojot indeksu `.versions/` kešatmiņas saknē. Attēlu var pārvietot uz citu datu kopas daļu. CY izlaiž no datu kopas izņemtos attēlus un izveido visas anotācijas no jauna. Oriģināliem jābūt pieejamiem. CY pārbauda to izmērus un pirms kopijas izmantošanas salīdzina saturu baitu pa baitam.

[CY dokumentācija](../README.lv.md)
