# Instalēšana un vide

[English](./installation.md) · [Русский](./installation.ru.md) · **Latviešu**

Izmantojiet Python `>=3.12.13,<3.14` un atsevišķi instalējiet NVIDIA draiveri. Pakotne `cy-training-pipelines` nodrošina visas 15 [komandas](README.lv.md). TensorRT būvēšanai un pārbaudei instalējiet `cy-training-pipelines[tensorrt]`.

## Instalēšana no PyPI

```bash
uv venv --python 3.12
uv pip install cy-training-pipelines
source .venv/bin/activate
```

## Instalēšana no pirmkoda

Izpildiet komandas repozitorija saknes mapē un pārbaudiet, vai tiek parādīta palīdzība.

```bash
uv sync --locked
source .venv/bin/activate
```

```bash
.venv/bin/cy-dedup --help
```

Procesu uzraudzībai Linux vidē vajadzīgas funkcijas `os.pidfd_open`, `signal.pidfd_send_signal` un `os.waitid` ar `P_PIDFD`. Ja redzat šo kļūdu, pārbaudiet kodolu un Python būvējumu.

```text
RuntimeError: Process supervision unavailable in /usr/bin/python3: os.pidfd_open failed ([Errno 38] Function not implemented); native work has not started
```

## Darba mape

Iestatiet `CY_HOME` vai izmantojiet pašreizējo mapi. CY izveido trūkstošās mapes. Glabājiet rezultātus šajā [darba mapē](workspace.lv.md). Git brīdinājums ir informatīvs. Lai izsekotu eksperimenta konfigurācijas izmaiņām, palaidiet komandu no Git darba kopijas.

```bash
export CY_HOME=/workspace/project
cy-train ground_truth=data/ground_truth.csv
```

```text
WARNING | Git working tree could not be verified for launch directory '/workspace/project': Git did not confirm working-tree membership. To version experiment configuration, launch from a Git checkout or deliberately run 'git init' in this directory. Continuing.
```

## Vides mainīgie

Pagaidu failiem izmantojiet `CY_RUNTIME_TEMP_ROOT` (pēc noklusējuma `CY_HOME/.tmp`), bet izpildes gaitas JSON failam — `CY_PROGRESS_FILE`. Abiem jāatrodas zem `CY_HOME`. Iestatiet `LOGURU_LEVEL=INFO`, lai samazinātu izvadi, vai `TRACE`, lai izpētītu aizķeršanos. Pilnai kļūdu izsekošanai izmantojiet `HYDRA_FULL_ERROR=1`.

## Analītika

CY komandas izslēdz lietošanas statistikas vākšanu un atjauninājumu pārbaudi bibliotēkās Ultralytics, ClearML, FiftyOne, Hugging Face Hub, ONNX Runtime un Albumentations. Jūsu ClearML serveris joprojām saņem uzdevumus, un lejupielādes darbojas. CY nemaina šo bibliotēku iestatījumu failus, tāpēc ārpus CY tās ievēro savus iestatījumus. Lai arī tur izslēgtu Ultralytics notikumus, izpildiet `yolo settings sync=False`.

## Piekļuves dati

/clearml.conf` (`CLEARML_CONFIG_FILE`) or supply `CLEARML_API_HOST`, `CLEARML_API_ACCESS_KEY` and `CLEARML_API_SECRET_KEY` through the environment. FiftyOne reads `FIFTYONE_DATABASE_URI`. Keep secrets out of project YAML.

```bash
export CLEARML_API_HOST=https://clearml.example.com
```

## Svaru spoguļserveri

/.netrc` for mirror credentials and `HF_TOKEN` for Hugging Face. Configure HTTPS certificates with `SSL_CERT_FILE`, `REQUESTS_CA_BUNDLE` or `CURL_CA_BUNDLE`. `CY_WEIGHTS_DOWNLOAD_TIMEOUT` defaults to 1800 seconds per archive attempt.

```bash
export GHR=https://artifactory.example/artifactory/github-files
```

[Svaru lejupielāde](commands/cy-download-weights.lv.md) · [Pirmā palaišana](scenarios.lv.md)

[CY dokumentācija](README.lv.md)
