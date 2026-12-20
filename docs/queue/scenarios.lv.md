# Rindas lietošanas piemēri

[English](./scenarios.md) · [Русский](./scenarios.ru.md) · **Latviešu**

## Pirmā palaišana

Pārbaudiet konfigurāciju, iesniedziet darbu un apskatiet rindu. Aizstājiet piemēru ID ar saviem.

   ```bash
   cy-queue config
   ```

   ```text
   name: my-queue
   root: /srv/cy-queue
   coordination root: /var/lib/cy-queue
   config path: /home/user/.config/clearml-yolo/queue.toml
   root source: config
   max used memory gib: 2.0
   ```

   ```bash
   cy-queue submit --gpus 1 --label my-run -- ground_truth=data/ground_truth.csv
   ```

   ```text
   Submitted Job 17 · my-run
   ```

   ```bash
   cy-queue list
   ```

   ```text
   my-queue | gpu-host | revision 1 | archived 0 | warnings 0
   1	Job 17 · my-run	uid=1000	pending	request=1	allocation=-	Owner worker unavailable
   ```

Palaidiet izpildītāju atsevišķā terminālī. Vēlreiz pārbaudiet rindu, atveriet interaktīvo skatu un izejiet ar `q`. Žurnālam mainīgajā `JOB_ID` norādiet pilno darba ID no JSON.

   ```bash
   cy-queue worker
   ```

   ```bash
   cy-queue list
   ```

   ```text
   my-queue | gpu-host | revision 4 | archived 0 | warnings 0
   1	Job 17 · my-run	uid=1000	running	request=1	allocation=0
   ```

   ```bash
   cy-queue tui
   ```

   ```bash
   cy-queue list --json
   tail -f "${CY_HOME:-$PWD}/.cy/queue-logs/${JOB_ID}.log"
   ```

## Parametru kombinācijas

Norādiet `-m` aiz `--`. Pirms katras pārvietošanas pārbaudiet pašreizējo versiju. Ja versija ir novecojusi, atsvaidziniet sarakstu.

   ```bash
   cy-queue submit --gpus 1 --label my-run -- -m ground_truth=data/ground_truth.csv ultralytics.epochs=10,20
   ```

   ```text
   Submitted Job 18 · my-run
   Submitted Job 19 · my-run
   ```

   ```bash
   cy-queue list
   ```

   ```text
   my-queue | gpu-host | revision 12 | archived 0 | warnings 0
   1	Job 17 · my-run	uid=1000	completed	request=1	allocation=0
   2	Job 18 · my-run	uid=1000	pending	request=1	allocation=-	Owner worker unavailable
   3	Job 19 · my-run	uid=1000	pending	request=1	allocation=-	Owner worker unavailable
   ```

   ```bash
   cy-queue move job-19 top --revision 12
   ```

   ```bash
   cy-queue move job-19 after job-18 --revision 13
   ```

Atceliet, arhivējiet un atjaunojiet savu darbu. Arhivēšana maina tikai redzamību.

   ```bash
   cy-queue cancel job-18
   ```

   ```text
   Job 18 · my-run: cancelled
   ```

   ```bash
   cy-queue archive job-18
   ```

   ```text
   Archived 1 job(s)
   ```

   ```bash
   cy-queue restore job-18
   ```

   ```text
   Restored 1 job(s)
   ```

## Atkopšana

Statusa `recovery_required` gadījumā ar `nvidia-smi` pārbaudiet procesus, pat ja rinda nerāda rezervāciju. Tikai īpašnieks var atkopt darbu. Atkārtotai izpildei iesniedziet to vēlreiz.

   ```bash
   cy-queue gpu list
   nvidia-smi
   ```

   ```text
   0	holds=-	job=-
   1	holds=-	job=-
   ```

   ```bash
   cy-queue recover job-17
   ```

   ```text
   Job 17 · my-run: cancelled
   ```

**Brīdinājums.** Noņemiet novecojušu rezervāciju tikai pēc pārbaudes, ka nav palicis neviens darba process. Komanda noņem visu lietotāju aizturēšanas ierakstus un neaptur procesus.

   ```bash
   cy-queue gpu free 1
   ```

   ```text
   GPU 1: reservations and holds cleared
   ```

[CY dokumentācija](../README.lv.md)
