# Rindas resursdatora sagatavošana

[English](./setup.md) · [Русский](./setup.ru.md) · **Latviešu**

Izmantojiet Linux ar pidfd un subreaper atbalstu, Python `>=3.12.13,<3.14` un NVML redzamus NVIDIA GPU. MIG netiek atbalstīts. Instalējiet [CY](../installation.lv.md) un pārbaudiet rindas komandu.

```bash
cy-queue --help
```

/.config/clearml-yolo/queue.toml` for each user. Share the queue root for shared jobs. All users on a host must agree on one coordination root for GPU reservations.

```toml
[queue]
name = "my-queue"
root = "/srv/cy-queue"
coordination_root = "/var/lib/cy-queue"
```

```bash
cy-queue config
```

## Failu sistēmas un resursdatora piesaiste

Izmantojiet atbalstītu lokālo failu sistēmu, piemēram, ext4 vai XFS. NFS gadījumā pārbaudiet montēšanas opcijas. Pirms ceļu maiņas pārbaudiet esošās piesaistes. Nedzēsiet aktīvos koordinācijas ierakstus, lai apietu kļūdu.

```text
cy-queue: Queue coordination_root requires a supported host-local Linux filesystem or NFS with hard,local_lock=flock and shared cache
```

```text
cy-queue: NFS coordination requires effective hard and local_lock=flock or local_lock=all with shared cache (no soft, softerr or nosharecache); check the mount options with your administrator
```

```text
cy-queue: Host coordination is already bound to <bound>, not <selected>; set coordination_root to the bound location
```

```text
binding root: /tmp/clearml-yolo-queue
host binding: bound
```

```text
cy-queue: Existing host coordination evidence requires maintenance before relocation; keep the current coordination root to preserve recovery
```

Ja sistēma restartēšanas laikā iztīra `/tmp`, administrators var iestatīt pastāvīgu piesaisti failā `/etc/clearml-yolo/queue.toml`. Ja mapē drīkst rakstīt visi, tai vajadzīgs sticky bits.

```toml
[host]
binding_root = "/var/lib/clearml-yolo-queue"
```

```bash
sudo mkdir -m 1777 /var/lib/clearml-yolo-queue
```

Katram lietotājam palaidiet savu izpildītāju. Pirms Python vai pakotņu atjaunināšanas pabeidziet darbus vai atceliet tos un iesniedziet jaunajā vidē.

```bash
cy-queue worker
```

[CY dokumentācija](../README.lv.md)
