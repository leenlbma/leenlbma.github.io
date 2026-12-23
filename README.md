# Leen Ma

[Home](https://leenlbma.github.io/) · [Biography](https://leenlbma.github.io/bio.txt) · [Reading index](https://leenlbma.github.io/llms.txt) · [Profile](https://leenlbma.github.io/profile.json)

The English biography has [one source file](https://github.com/leenlbma/leenlbma/blob/main/data/bio.txt). This site copies its [published text](https://leenlbma.github.io/leenlbma/data/bio.txt) byte for byte to both `/bio.txt` and `/data/bio.txt`. Share the shorter URL.

## Publishing

After editing the source, wait for the original Pages URL to update. For an immediate refresh, select **Run workflow** under [Publish personal site](https://github.com/leenlbma/leenlbma.github.io/actions/workflows/pages.yml) on main, or run this command.

```sh
gh workflow run pages.yml --repo leenlbma/leenlbma.github.io --ref main
```

Pushes to main rebuild the site. A scheduled workflow also checks for changes every six hours and skips deployment if both copies match. GitHub may delay scheduled runs or [disable them after 60 days of repository inactivity](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule). If disabled, re-enable the workflow on the Actions page.

## Local preview

Use Python 3 and an internet connection to fetch the public text. The build writes the static site to `_site/`. The profile metadata, project links, and reading list live in `build.py`.

```sh
python3 build.py
python3 -m http.server 8000 --bind 127.0.0.1 --directory _site
```
