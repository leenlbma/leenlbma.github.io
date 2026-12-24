# Leen Ma

[Home](https://leenlbma.github.io/) · [Tianmu Research](https://tianmuresearch.github.io/) · [Biography](https://leenlbma.github.io/bio.txt) · [Reading index](https://leenlbma.github.io/llms.txt) · [Profile](https://leenlbma.github.io/profile.json)

Edit the English biography in [data/bio.txt](data/bio.txt). The build copies it byte for byte to both `/bio.txt` and `/data/bio.txt`. Share the shorter URL.

## Publishing

Each push to `main` rebuilds and deploys the site. To redeploy the same revision, select **Run workflow** under [Publish personal site](https://github.com/leenlbma/leenlbma.github.io/actions/workflows/pages.yml) or run the following command.

```sh
gh workflow run pages.yml --repo leenlbma/leenlbma.github.io --ref main
```

A scheduled workflow also checks both published biography URLs every six hours and skips deployment when both match the source.

## Local preview

Use Python 3 to build the static site in `_site/` offline. The profile metadata, research areas, project links, and reading list live in `build.py`.

```sh
python3 build.py
python3 -m http.server 8000 --bind 127.0.0.1 --directory _site
```
