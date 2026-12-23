# Animated GitHub Profile SVG Themes

Six reusable, lightweight animated SVG dashboards for GitHub profile READMEs. No JavaScript, no external renderer, no tracking. The border effect follows the card outline; the ring represents the repository size share, not a skill score. Previews below use illustrative demo data. The SVG respects `prefers-reduced-motion` in browsers that expose this preference.

## Pick a theme

| Theme | Preview / download |
| --- | --- |
| **Carbon Ice** | [Download SVG](https://raw.githubusercontent.com/Benzilya/github-profile-svg-themes/main/themes/carbon-ice.svg) · [source](themes/carbon-ice.svg) |
| **Lava** | [Download SVG](https://raw.githubusercontent.com/Benzilya/github-profile-svg-themes/main/themes/lava.svg) · [source](themes/lava.svg) |
| **Champagne** | [Download SVG](https://raw.githubusercontent.com/Benzilya/github-profile-svg-themes/main/themes/champagne.svg) · [source](themes/champagne.svg) |
| **Petrol** | [Download SVG](https://raw.githubusercontent.com/Benzilya/github-profile-svg-themes/main/themes/petrol.svg) · [source](themes/petrol.svg) |
| **Midnight** | [Download SVG](https://raw.githubusercontent.com/Benzilya/github-profile-svg-themes/main/themes/midnight.svg) · [source](themes/midnight.svg) |
| **Amethyst** | [Download SVG](https://raw.githubusercontent.com/Benzilya/github-profile-svg-themes/main/themes/amethyst.svg) · [source](themes/amethyst.svg) |

### Carbon Ice / matte graphite
![Carbon Ice demo](themes/carbon-ice.svg)

### Lava / graphite
![Lava demo](themes/lava.svg)

### Champagne / black
![Champagne demo](themes/champagne.svg)

### Petrol / emerald
![Petrol demo](themes/petrol.svg)

### Midnight / cobalt
![Midnight demo](themes/midnight.svg)

### Amethyst / black
![Amethyst demo](themes/amethyst.svg)

## Use in your own profile

1. Download the SVG and edit its project names, descriptions, languages, counts, percentages and footer in a text editor, or use the generator below.
2. Save it as `assets/projects.svg` in your own `USERNAME/USERNAME` profile repository.
3. Add `![Selected projects](assets/projects.svg)` to your profile README.

## Render actual GitHub data automatically

Copy `themes/` and `scripts/update_projects.py` to your profile repository. Python 3 (standard library only):

```sh
python3 scripts/update_projects.py --owner YOUR_USERNAME --theme lava
```

The generator selects the four largest non-fork, non-archived public repositories (requires at least four), reads the commit count on each default branch, and saves `assets/projects.svg` atomically. It never uses private repositories. Set `GITHUB_TOKEN` for authenticated requests, if desired; do not commit a token. The result is deterministic for unchanged metrics, so reruns do not create pointless commits.

For daily refresh, copy `examples/refresh-projects.yml` to `.github/workflows/refresh-projects.yml` in your profile repository. Set the theme in its command, ensure Actions can write repository contents, and run it manually once. Scheduled workflows are subject to GitHub's scheduling and inactivity rules.

The visual animation is implemented with SVG CSS. Some viewers may show a static fallback; the project names, actual metrics and rings still remain readable.

## Animated vector alphabet

### Carbon Ice

![Cold vector name demo](examples/name-carbon-ice.svg)

[Download all 37 individual Carbon Ice glyphs](letters/carbon-ice/). Separate letter durations, initial phases and pause windows create asynchronous light sweeps. The SVG animation is deterministic, not runtime random.

```sh
python3 scripts/name_carbon_ice.py "YOUR NAME" --out assets/name.svg --role "Software Engineer"
python3 scripts/update_projects.py --owner YOUR_USERNAME --theme carbon-ice
```

### Lava

![Example heading — Your Name](examples/name-demo.svg)

[**Download individual letters (A–Z), digits (0–9) and dash**](letters/). Each character is an original geometric vector glyph, with a copper light pulse and a transparent background. Combine the letters in your own project, or use the included Python generator to create one responsive standalone SVG:

```sh
python3 scripts/name_svg.py "YOUR NAME" --out assets/name.svg --role "Software Engineer" --focus "WEB / API / MOBILE"
python3 scripts/name_svg.py "YOUR NAME" --width 480 --out assets/name-mobile.svg
```

The generator supports Latin letters, digits, spaces and hyphens. Each letter has its own animation phase; the reduced-motion preference disables the moving highlight. SVGs work without JavaScript or third-party fonts.

## License
MIT. You may reuse and modify this artwork and generator with the included license notice. [LICENSE](LICENSE)
