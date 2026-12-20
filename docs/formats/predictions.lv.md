# Prognozes

[English](./predictions.md) · [Русский](./predictions.ru.md) · **Latviešu**

Komandas `cy-predict` CSV failu izmantojiet ar `cy-metrics`. Savietošanai saglabājiet `image_name=name`, lai nosaukumi ietvertu paplašinājumus un atbilstu [etalonanotācijām](ground-truth.lv.md). Variants `stem` dod nosaukumu bez paplašinājuma, bet `path` — pilno ceļu.

Norādiet netukšu klasi, kas atšķiras no `background`, ticamību no 0 līdz 1 un koordinātas sākotnējā attēla pikseļos. Ja ir kolonna `source_row_id`, vērtībām jābūt unikālām un netukšām.

```csv
image_name,instance_label,confidence,bbox_x_tl,bbox_y_tl,bbox_x_br,bbox_y_br
a.jpg,car,0.91,240.5,120.0,400.2,360.8
a.jpg,person,0.47,0.0,0.0,158.3,121.0
d.jpg,car,0.88,238.0,119.5,401.0,359.0
```

Glabājiet `predict.csv.provenance.json` blakus `predict.csv`. Tas sasaista failu ar modeļa identitāti, kontrolpunkta jaucējvērtību, nosaukumu režīmu un CSV kontrolsummu.

[CY dokumentācija](../README.lv.md)
