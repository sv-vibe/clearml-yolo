# Queue host setup

**English** · [Русский](./setup.ru.md) · [Latviešu](./setup.lv.md)

Use Linux with pidfd and subreaper support, Python `>=3.12.13,<3.14` and NVIDIA GPUs visible to NVML. MIG is unsupported. Install [CY](../installation.md) and check the queue command.

```bash
cy-queue --help
```

Create `

```toml
[queue]
name = "my-queue"
root = "/srv/cy-queue"
coordination_root = "/var/lib/cy-queue"
```

```bash
cy-queue config
```

## Filesystems and host binding

Use a supported local filesystem such as ext4 or XFS. If coordination uses NFS, verify the mount options. Check existing bindings before changing paths. Never delete live coordination records to bypass an error.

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

If the system clears `/tmp` on restart, an administrator can configure persistent binding in `/etc/clearml-yolo/queue.toml`. A world-writable binding directory requires the sticky bit.

```toml
[host]
binding_root = "/var/lib/clearml-yolo-queue"
```

```bash
sudo mkdir -m 1777 /var/lib/clearml-yolo-queue
```

Run a worker for each user. Before upgrading Python or packages, finish existing jobs or cancel and resubmit them in the new environment.

```bash
cy-queue worker
```

[CY documentation](../README.md)
