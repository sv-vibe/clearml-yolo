# Queue scenarios

**English** · [Русский](./scenarios.ru.md) · [Latviešu](./scenarios.lv.md)

## First run

Check the configuration, submit a job and inspect the queue. Replace example IDs with your own.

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

Run the worker in a separate terminal. Check the queue again, open the interactive view and press `q` to exit. Use the full JSON job ID as `JOB_ID` for the log.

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

## Parameter sweeps

Place `-m` after `--`. Read the current revision before each move. Refresh the list if the revision is stale.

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

Cancel, archive and restore your own job. Archiving only changes visibility.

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

## Recovery

For `recovery_required`, inspect processes with `nvidia-smi` even when the queue shows no reservation. Only the owner can recover a job. Resubmit to run it again.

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

**Warning.** Only clear a stale reservation after checking that no job processes remain. This clears holds for all users and leaves processes running.

   ```bash
   cy-queue gpu free 1
   ```

   ```text
   GPU 1: reservations and holds cleared
   ```

[CY documentation](../README.md)
