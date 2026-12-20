# Rindas faili

[English](./state.md) · [Русский](./state.ru.md) · **Latviešu**

Rinda glabā katra resursdatora un lietotāja ierakstus zem `root`. Publiskais stāvoklis ir atdalīts no privātā izpildes faila `snapshot.json`. GPU rezervācijas un aizturēšanas ieraksti atrodas zem `coordination_root`.

```text
/srv/cy-queue/                          1777, если каталог создала очередь
├── queue-identity.json                 идентификатор этого каталога очереди
└── hosts/                              0777
    └── <host-id>/                      0777, раздел хоста
        └── actors/                     0777
            └── <uid>/                  0755, записи одного пользователя
                ├── worker.json         пишет worker пользователя, удаляет при остановке
                ├── batches/            0755, записи о поставленных пачках заданий
                ├── events/             0755, перестановки этого пользователя (move)
                └── jobs/               0755
                    └── <job-id>/       0755
                        ├── public.json
                        ├── snapshot.json
                        └── archive.json
```

Pilno darba ID skatiet JSON izvadē. Žurnāls atrodas `CY_HOME/.cy/queue-logs/<job-id>.log`, bet izpildes gaita — `.cy/queue-status/<job-id>.json`.

```bash
cy-queue list --json
tail -f "${CY_HOME:-$PWD}/.cy/queue-logs/${JOB_ID}.log"
```

Dzēsiet žurnālus un statusa failus tikai pēc darba pabeigšanas, atcelšanas vai kļūmes. Kamēr pastāv darbi vai darbojas izpildītāji, saglabājiet rindas, koordinācijas un piesaistes mapes. Saglabājiet iesniegšanas vidi un darba mapi. Lai paslēptu pabeigtu darbu, izmantojiet [archive](commands/jobs.lv.md).

[CY dokumentācija](../README.lv.md)
