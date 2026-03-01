# Nyarch Wizard QT

A KDE Kirigami-based welcome wizard for Nyarch Linux that helps you discover and install recommended applications.

Built with Python (PySide6) and Kirigami for seamless KDE Plasma integration.

## Features

- Carousel-style navigation through app categories
- One-click app installation via Discover/Flatpak
- Native KDE Plasma look and feel
- Touch-friendly swipe navigation

## App ID

`moe.nyarchlinux.wizardqt`

## Local development

```bash
python3 -m venv --system-site-packages env
source env/bin/activate
pip install --editable .
nyarchwizardqt
```

## Flatpak build

Install runtime dependencies:

```bash
flatpak install flathub org.kde.Platform//6.8 org.kde.Sdk//6.8 io.qt.PySide.BaseApp//6.8
```

Build and run:

```bash
flatpak-builder --force-clean --install-deps-from flathub flatpak-build-dir moe.nyarchlinux.wizardqt.json
flatpak-builder --run flatpak-build-dir moe.nyarchlinux.wizardqt.json nyarchwizardqt
```

## Create distributable bundle

```bash
flatpak-builder --repo=repo --force-clean flatpak-build-dir moe.nyarchlinux.wizardqt.json
flatpak build-bundle repo nyarchwizardqt.flatpak moe.nyarchlinux.wizardqt
```

## License

GPL-3.0-or-later

