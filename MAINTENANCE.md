# Site maintenance

## Update content

| Section | Source files |
| --- | --- |
| About Me | [Biography](_includes/content/about.md) and [contact details](_config.yml) |
| News | [News items](_includes/content/news.md), newest first |
| Research | [Publications](_publications/) and [conferences](_conferences/), one file per entry |
| Experience | [Education](_includes/content/education.md) and [work](_includes/content/work.md) |
| Teaching | [Courses](_includes/content/teaching.md), grouped by course code |
| Blog | `_posts/YYYY-MM-DD-title.md` with `title` and `lang` in the YAML header |

For a new research entry, copy a [paper](_publications/2026-electric-vehicles.md) or [presentation](_conferences/2026-apte.md) and update its details. The `year` field controls sorting and filtering. Mark each corresponding author with `*`.

To enable the CV link, add `assets/xiaotong-xu-cv.pdf` and set `cv` to `/assets/xiaotong-xu-cv.pdf` in [`_config.yml`](_config.yml).

## Preview

On a configured Mac, run `./preview.command`. For a fresh setup, install Ruby and Bundler, then run these commands from the repository root.

```sh
bundle install
bundle exec jekyll serve --safe
```

Check the [local preview](http://127.0.0.1:4000/) at desktop and mobile widths. Restart the server after editing `_config.yml`.

## Publish

Commit the source files and push to `master`. GitHub Pages builds the site automatically. Check the [deployment](https://github.com/xuxiaotong/xuxiaotong.github.io/actions) and verify the [live site](https://xuxiaotong.github.io/).

## Credits

Keep the [figure attribution and licence](_publications/2024-traffic.md) with the featured paper and the [OpenStreetMap](https://www.openstreetmap.org/copyright) and [OpenMapTiles](https://openmaptiles.org/) credits in the footer.
