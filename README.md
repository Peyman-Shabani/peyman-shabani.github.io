# peyman-shabani.github.io

Personal website of Peyman Shabani.

## Folder layout

| Path | What it is |
|---|---|
| `index.html` | The homepage |
| `software/double-double/` | The Double-Double laminate finder tool |
| `images/Profile.jpg` | Your photo (keep the one already in the repo) |
| `images/covers/` | Journal and book covers shown next to publications |
| `files/CV.pdf` | Your CV (linked from the menu) |
| `data/citations.json` | Citation counts, refreshed daily from Google Scholar |
| `data/videos.json` | Latest YouTube videos, refreshed daily from the CompVT channel |
| `scripts/` | The two small Python scripts that refresh the data files |
| `.github/workflows/update-data.yml` | Runs those scripts every day on GitHub |
| `.nojekyll` | Tells GitHub Pages to serve the files as they are, without Jekyll |

## Updating things by hand

- **New paper:** add a line to the `P` list in `index.html` (the publication data).
- **New journal cover:** save it as `images/covers/<journal-name-in-lowercase-with-dashes>.jpg` and add the journal's name to the `COV` list in `index.html`.
- **New CV:** replace `files/CV.pdf`.
- **Impact factors:** these are typed into the `P` list and don't update by themselves.

## Automatic updates

The workflow runs every day at 09:17 UTC. To run it straight away, open the repo's
**Actions** tab, choose **Update citations and videos**, and click **Run workflow**.
If Google Scholar blocks a request, the site keeps the previous counts.
