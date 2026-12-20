# Darba mape

[English](./workspace.md) · [Русский](./workspace.ru.md) · **Latviešu**

Pirms darba iestatiet `CY_HOME`. Pagaidu failu relatīvos ceļus nosaka attiecībā pret šo mapi. Zemāk redzams, kur meklēt rezultātus, konfigurāciju, kešatmiņu un žurnālus.

```text
/workspace/project/                       # CY_HOME
├── runs/                                  # каталоги запусков
│   ├── latest -> my-project/my-run-<task-id>
│   └── my-project/my-run-<task-id>/
├── outputs/<дата>/<время>-<host>-<pid>/   # каталог Hydra для обычного запуска
├── multirun/<дата>/<время>-<host>-<pid>/  # каталог Hydra для sweep
├── .cache/clearml-yolo/                   # кэш весов, исходников и датасетов
├── .config/clearml-yolo/                  # таблицы batch size
└── .tmp/cy-runtime-*/                     # временные файлы и журналы каждого запуска
```

## Rakstīšanas ierobežojumi

Pēc simbolisko saišu atrisināšanas visiem CY rezultātiem jāatrodas zem `CY_HOME`. Ievaddati un bibliotēku kešatmiņas var atrasties ārpus tā. Komandai `cy` novietojiet `dataset_cache_dir` ārpus `run_dir`. Ja ceļš neatbilst prasībām, mainiet mērķi vai izvēlieties darba mapi, kas to ietver.

```text
ValueError: Project write destination /elsewhere/x must be contained beneath CY_HOME=/workspace/project; choose a destination inside CY_HOME or select the intended project workspace. External input and library configuration paths remain supported.
```

## Tīrīšana

Saglabājiet `.config/clearml-yolo/`, lai nezaudētu pakešu mērījumus. Dzēsiet `.cache/clearml-yolo/` tikai tad, kad neviens darbs nenotiek. CY no jauna lejupielādēs vai sagatavos failus. Pēc izpildes var dzēst `.tmp/cy-runtime-*`, ja žurnāli vairs nav vajadzīgi. Hydra raksta žurnālus un konfigurācijas momentuzņēmumus mapēs `outputs/` un `multirun/`. Dzēšot rezultātus, saite `runs/latest` var nedarboties līdz nākamajai `cy` vai `cy-train` palaišanai.

[CY dokumentācija](README.lv.md)
