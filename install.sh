#!/bin/bash
# SPDX-License-Identifier: GPL-3.0-or-later
# SPDX-FileCopyrightText: 2024 Nyarch Linux

# Nyarch Wizard QT - Flatpak build and install script

set -e

APP_ID="moe.nyarchlinux.wizardqt"
BUILD_DIR="flatpak-build-dir"
REPO_DIR="repo"

echo "Building Nyarch Wizard QT flatpak..."

# Build the flatpak
flatpak-builder --force-clean --install-deps-from flathub "$BUILD_DIR" "$APP_ID.json"

# Check if we should create a bundle
if [ "$1" == "--bundle" ]; then
    echo "Creating flatpak bundle..."
    flatpak-builder --repo="$REPO_DIR" --force-clean "$BUILD_DIR" "$APP_ID.json"
    flatpak build-bundle "$REPO_DIR" nyarchwizardqt.flatpak "$APP_ID"
    echo "Bundle created: nyarchwizardqt.flatpak"
fi

# Check if we should install
if [ "$1" == "--install" ]; then
    echo "Installing flatpak..."
    flatpak-builder --user --install --force-clean "$BUILD_DIR" "$APP_ID.json"
    echo "Installed! Run with: flatpak run $APP_ID"
fi

# Run if requested
if [ "$1" == "--run" ] || [ -z "$1" ]; then
    echo "Running Nyarch Wizard QT..."
    flatpak-builder --run "$BUILD_DIR" "$APP_ID.json" nyarchwizardqt
fi

echo "Done!"
