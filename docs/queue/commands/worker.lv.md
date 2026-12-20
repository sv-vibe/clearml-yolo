# cy-queue worker

[English](./worker.md) · [Русский](./worker.ru.md) · **Latviešu**

Katram lietotājam palaidiet savu izpildītāju atsevišķā terminālī vai kā pakalpojumu. Tas palaiž tikai šī lietotāja darbus. Noklusējuma līmenis `INFO` ziņo par izmaiņām un katru minūti apliecina darbību. Katras aptaujas apskatei izmantojiet `DEBUG`, bet mazākai izvadei — `WARNING`.

```bash
cy-queue worker
```

```bash
cy-queue worker --log-level DEBUG
```

```bash
cy-queue worker --log-level WARNING
```

```text
cy-queue [--root ROOT] worker [-h] [--log-level {DEBUG,INFO,WARNING,ERROR}]
```

## Apturēšana un atkopšana

Nospiediet Ctrl+C vai nosūtiet `SIGTERM`, lai pārtrauktu jaunu darbu pieņemšanu. Uzraugi turpina pārvaldīt aktīvos darbus. Pārējie darbi gaida, līdz īpašnieks atkal palaiž izpildītāju. Kļūmes meklējiet ar [list](list.lv.md) un [darba žurnālā](../state.lv.md). Ja uzraugs pazūd, pirms [atkopšanas](jobs.lv.md) pārbaudiet GPU procesus.

[CY dokumentācija](../../README.lv.md)
