#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
# SPDX-FileCopyrightText: 2024 Nyarch Linux

"""Pages data model for QML consumption"""

from PySide6.QtCore import QAbstractListModel, Qt, QModelIndex, Slot, Property, Signal
from PySide6.QtQml import QmlElement

QML_IMPORT_NAME = "moe.nyarchlinux.wizardqt"
QML_IMPORT_MAJOR_VERSION = 1


# Page data - adapted from original Nyarch Wizard
PAGES = [
    {
        "icon": "nyarchwitch",
        "title": "Welcome to Nyarch Linux",
        "iconSize": 200,
        "body": "I'm here to show you some useful and interesting Linux apps",
        "apps": [],
    },
    {
        "icon": "office-symbolic",
        "title": "Office",
        "iconSize": 200,
        "body": "Choose these programs to work with office files",
        "apps": [
            {
                "title": "LibreOffice",
                "subtitle": "LibreOffice is a powerful office suite.",
                "icon": "libreoffice",
                "appId": "org.libreoffice.LibreOffice"
            },
            {
                "title": "ONLYOFFICE Desktop Editors",
                "subtitle": "Create, view and edit text documents, spreadsheets and presentations.",
                "icon": "onlyoffice",
                "appId": "org.onlyoffice.desktopeditors"
            },
            {
                "title": "Xournal++",
                "subtitle": "Xournal++ is a hand note taking software.",
                "icon": "xournalpp",
                "appId": "com.github.xournalpp.xournalpp"
            },
            {
                "title": "KmPlot",
                "subtitle": "KmPlot is a program to plot graphs of functions, their integrals or derivatives.",
                "icon": "kmplot",
                "appId": "org.kde.kmplot"
            },
            {
                "title": "TexMatch",
                "subtitle": "Search through over 1000 different LaTeX symbols by sketching.",
                "icon": "texmatch",
                "appId": "fyi.zoey.TeX-Match"
            },
            {
                "title": "PDF Arranger",
                "subtitle": "Merge or split pdf documents and rotate, crop and rearrange their pages.",
                "icon": "pdfarranger",
                "appId": "com.github.jeromerobert.pdfarranger"
            },
        ]
    },
    {
        "icon": "gaming-symbolic",
        "title": "Gaming",
        "iconSize": 200,
        "body": "The best Linux software for gaming",
        "apps": [
            {
                "title": "Steam",
                "subtitle": "Game distribution service",
                "icon": "steam",
                "appId": "com.valvesoftware.Steam"
            },
            {
                "title": "Bottles",
                "subtitle": "Run Windows software on Linux",
                "icon": "bottles",
                "appId": "com.usebottles.bottles"
            },
            {
                "title": "Lutris",
                "subtitle": "Lutris helps you install and play video games",
                "icon": "lutris",
                "appId": "net.lutris.Lutris"
            },
            {
                "title": "Heroic Games Launcher",
                "subtitle": "Client to play games on Epic Games and GOG",
                "icon": "heroic",
                "appId": "com.heroicgameslauncher.hgl"
            },
        ]
    },
    {
        "icon": "comunication-symbolic",
        "title": "Communication",
        "iconSize": 200,
        "body": "Apps to communicate and socialize",
        "apps": [
            {
                "title": "Telegram",
                "subtitle": "Telegram is an instant messaging application.",
                "icon": "telegram",
                "appId": "org.telegram.desktop"
            },
            {
                "title": "Discord",
                "subtitle": "Free all in one messaging, voice, and video client.",
                "icon": "discord",
                "appId": "com.discordapp.Discord"
            },
            {
                "title": "Vesktop",
                "subtitle": "Snappier Discord app with Vencord and screen sharing support.",
                "icon": "vesktop",
                "appId": "dev.vencord.Vesktop"
            },
            {
                "title": "Tangram",
                "subtitle": "Tangram organizes and runs your Web applications.",
                "icon": "tangram",
                "appId": "re.sonny.Tangram"
            },
            {
                "title": "NeoChat",
                "subtitle": "Matrix messaging client for KDE",
                "icon": "neochat",
                "appId": "org.kde.neochat"
            },
        ]
    },
    {
        "icon": "audio-symbolic",
        "title": "Audio and Music",
        "iconSize": 200,
        "body": "Apps to work with audio files and listen to music",
        "apps": [
            {
                "title": "Audacity",
                "subtitle": "Record and edit audio files",
                "icon": "audacity",
                "appId": "org.audacityteam.Audacity"
            },
            {
                "title": "Elisa",
                "subtitle": "Music player for KDE",
                "icon": "elisa",
                "appId": "org.kde.elisa"
            },
            {
                "title": "Mousai",
                "subtitle": "Identify any songs in seconds.",
                "icon": "mousai",
                "appId": "io.github.seadve.Mousai"
            },
            {
                "title": "Spotify",
                "subtitle": "Official Spotify client for Linux.",
                "icon": "spotify",
                "appId": "com.spotify.Client"
            },
            {
                "title": "AudioTube",
                "subtitle": "Search, explore and listen to music from Youtube Music",
                "icon": "audiotube",
                "appId": "org.kde.audiotube"
            },
        ]
    },
    {
        "icon": "photo-symbolic",
        "title": "Image Editing",
        "iconSize": 200,
        "body": "Apps to edit images",
        "apps": [
            {
                "title": "GIMP",
                "subtitle": "Create images and edit photographs",
                "icon": "gimp",
                "appId": "org.gimp.GIMP"
            },
            {
                "title": "Krita",
                "subtitle": "Digital painting art studio",
                "icon": "krita",
                "appId": "org.kde.krita"
            },
            {
                "title": "Inkscape",
                "subtitle": "Vector graphics editor",
                "icon": "inkscape",
                "appId": "org.inkscape.Inkscape"
            },
            {
                "title": "Darktable",
                "subtitle": "Organize and develop images from digital cameras",
                "icon": "darktable",
                "appId": "org.darktable.Darktable"
            },
        ]
    },
    {
        "icon": "video-symbolic",
        "title": "Video Editing",
        "iconSize": 200,
        "body": "Apps to edit videos",
        "apps": [
            {
                "title": "OBS Studio",
                "subtitle": "Live streaming and video recording software",
                "icon": "obs",
                "appId": "com.obsproject.Studio"
            },
            {
                "title": "Kdenlive",
                "subtitle": "Video editor for KDE",
                "icon": "kdenlive",
                "appId": "org.kde.kdenlive"
            },
            {
                "title": "Blender",
                "subtitle": "Free and open source 3D creation suite",
                "icon": "blender",
                "appId": "org.blender.Blender"
            },
            {
                "title": "Pitivi",
                "subtitle": "Video editor",
                "icon": "pitivi",
                "appId": "org.pitivi.Pitivi"
            },
        ]
    },
    {
        "icon": "developer-symbolic",
        "title": "Developer Tools",
        "iconSize": 200,
        "body": "Useful tools for developers",
        "apps": [
            {
                "title": "Visual Studio Code",
                "subtitle": "Powerful text and code editor",
                "icon": "vscode",
                "appId": "com.visualstudio.code"
            },
            {
                "title": "KDevelop",
                "subtitle": "Cross-platform IDE for KDE",
                "icon": "kdevelop",
                "appId": "org.kde.kdevelop"
            },
            {
                "title": "KDiff3",
                "subtitle": "Compare and merge your files",
                "icon": "kdiff3",
                "appId": "org.kde.kdiff3"
            },
            {
                "title": "GitHub Desktop",
                "subtitle": "Official GitHub client for Linux",
                "icon": "github",
                "appId": "io.github.shiftey.Desktop"
            },
        ]
    },
    {
        "icon": "notes-symbolic",
        "title": "Note Taking",
        "iconSize": 200,
        "body": "Apps built for note-taking",
        "apps": [
            {
                "title": "Rnote",
                "subtitle": "Sketch and take handwritten notes",
                "icon": "rnote",
                "appId": "com.github.flxzt.rnote"
            },
            {
                "title": "Xournal++",
                "subtitle": "Xournal++ is a hand note taking software.",
                "icon": "xournalpp",
                "appId": "com.github.xournalpp.xournalpp"
            },
            {
                "title": "LogSeq",
                "subtitle": "A local-first, non-linear, outliner notebook",
                "icon": "logseq",
                "appId": "com.logseq.Logseq"
            },
            {
                "title": "KleverNotes",
                "subtitle": "Note taking and management application. Supports handwritten and markdown notes.",
                "icon": "klevernotes",
                "appId": "org.kde.klevernotes"
            },
            {
                "title": "Marknote",
                "subtitle": "Marknote is a note-taking app that lets you create rich text notes organized into customizable notebooks.",
                "icon": "marknote",
                "appId": "org.kde.marknote"
            },
        ]
    },
    {
        "icon": "other-symbolic",
        "title": "Other useful apps",
        "iconSize": 200,
        "body": "Some more apps you might like",
        "apps": [
            {
                "title": "Mission Center",
                "subtitle": "Monitor your CPU, Memory, Disk, Network and GPU usage",
                "icon": "missioncenter",
                "appId": "io.missioncenter.MissionCenter"
            },
            {
                "title": "Kontainer",
                "subtitle": "Use any Linux distribution inside your terminal",
                "icon": "kontainer",
                "appId": "io.github.DenysMb.Kontainer"
            },
            {
                "title": "Bitwarden",
                "subtitle": "A secure and free password manager",
                "icon": "bitwarden",
                "appId": "com.bitwarden.desktop"
            },
            {
                "title": "Nextcloud Desktop",
                "subtitle": "Nextcloud desktop synchronization client",
                "icon": "nextcloud",
                "appId": "com.nextcloud.desktopclient.nextcloud"
            },
            {
                "title": "Syncthing",
                "subtitle": "Continuous file synchronization",
                "icon": "syncthing",
                "appId": "me.kozec.syncthingtk"
            },
        ]
    },
]


@QmlElement
class PagesModel(QAbstractListModel):
    """Model exposing page data to QML"""

    # Define roles
    TitleRole = Qt.UserRole + 1
    IconRole = Qt.UserRole + 2
    IconSizeRole = Qt.UserRole + 3
    BodyRole = Qt.UserRole + 4
    AppsRole = Qt.UserRole + 5

    def __init__(self, parent=None):
        super().__init__(parent)
        self._pages = PAGES

    def rowCount(self, parent=QModelIndex()):
        return len(self._pages)

    def data(self, index, role=Qt.DisplayRole):
        if not index.isValid() or index.row() >= len(self._pages):
            return None

        page = self._pages[index.row()]

        if role == self.TitleRole:
            return page.get("title", "")
        elif role == self.IconRole:
            return page.get("icon", "")
        elif role == self.IconSizeRole:
            return page.get("iconSize", 128)
        elif role == self.BodyRole:
            return page.get("body", "")
        elif role == self.AppsRole:
            return page.get("apps", [])

        return None

    def roleNames(self):
        return {
            self.TitleRole: b"title",
            self.IconRole: b"icon",
            self.IconSizeRole: b"iconSize",
            self.BodyRole: b"body",
            self.AppsRole: b"apps",
        }

    @Slot(int, result=list)
    def getApps(self, index):
        """Get apps for a specific page index"""
        if 0 <= index < len(self._pages):
            return self._pages[index].get("apps", [])
        return []

    @Slot(result=int)
    def pageCount(self):
        """Return the total number of pages"""
        return len(self._pages)

    @Slot(int, result=str)
    def getPageTitle(self, index):
        """Get title for a specific page"""
        if 0 <= index < len(self._pages):
            return self._pages[index].get("title", "")
        return ""

    @Slot(int, result=str)
    def getPageIcon(self, index):
        """Get icon for a specific page"""
        if 0 <= index < len(self._pages):
            return self._pages[index].get("icon", "")
        return ""

    @Slot(int, result=str)
    def getPageBody(self, index):
        """Get body text for a specific page"""
        if 0 <= index < len(self._pages):
            return self._pages[index].get("body", "")
        return ""
