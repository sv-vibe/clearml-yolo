# Etalonanotācijas

[English](./ground-truth.md) · [Русский](./ground-truth.ru.md) · **Latviešu**

Norādiet `ground_truth` vietējo CSV ceļu vai pabeigtu ClearML datu kopu. Izvēlieties datu kopas ID vai projektu un nosaukumu ar neobligātu versiju. Atkārtojamiem rezultātiem norādiet versiju. Attēliem jābūt pieejamiem izpildes resursdatorā. Attālinātos CSV failos ieteicami absolūti ceļi.

```bash
cy-train "ground_truth={dataset_id:${DATASET_ID}}"
cy-train 'ground_truth={project_name:my-project,name:my-dataset,version:"1.0.0"}'
```

## CSV

Laukam `image_name` jāatbilst faila nosaukumam ceļā `image_path`. Relatīvos ceļus nosaka no CSV mapes. Katrs attēls pieder vienai daļai. Apmācībai vajag `train` un `val` un vismaz vienu derīgu apmācības ietvaru. Iekļaujiet visas prasītās daļas. Ja lietojat `source_row_id`, vērtībām jābūt unikālām un aizpildītām.

Katram objektam izmantojiet vienu rindu un koordinātas pikseļos no augšējā kreisā līdz apakšējam labajam stūrim. Nosaukums `background` ir rezervēts. Attēliem bez objektiem klasi un koordinātas atstājiet tukšas.

```csv
b.jpg,images/train/b.jpg,,,,,,train
```

```csv
image_name,image_path,instance_label,bbox_x_tl,bbox_y_tl,bbox_x_br,bbox_y_br,split
a.jpg,images/train/a.jpg,car,240,120,400,360,train
a.jpg,images/train/a.jpg,person,0,0,160,120,train
b.jpg,images/train/b.jpg,,,,,,train
d.jpg,images/val/d.jpg,car,240,120,400,360,val
c.jpg,images/test/c.jpg,car,240,120,400,360,test
```

[CY dokumentācija](../README.lv.md)
