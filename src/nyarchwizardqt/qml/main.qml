// SPDX-License-Identifier: GPL-3.0-or-later
// SPDX-FileCopyrightText: 2024 Nyarch Linux

import QtQuick
import QtQuick.Layouts
import QtQuick.Controls as Controls
import org.kde.kirigami as Kirigami

Kirigami.ApplicationWindow {
    id: root

    title: qsTr("Nyarch Wizard")

    minimumWidth: Kirigami.Units.gridUnit * 30
    minimumHeight: Kirigami.Units.gridUnit * 35
    width: Kirigami.Units.gridUnit * 35
    height: Kirigami.Units.gridUnit * 40

    // Custom header
    header: Controls.ToolBar {
        id: toolbar

        RowLayout {
            anchors.fill: parent
            spacing: Kirigami.Units.smallSpacing

            // Previous button
            Controls.ToolButton {
                id: prevButton
                icon.name: "go-previous"
                enabled: swipeView.currentIndex > 0
                opacity: enabled ? 1.0 : 0.3
                onClicked: swipeView.currentIndex--

                Controls.ToolTip.visible: hovered
                Controls.ToolTip.text: qsTr("Previous")
            }

            Item { Layout.fillWidth: true }

            // Page indicator
            Controls.PageIndicator {
                id: pageIndicator
                count: swipeView.count
                currentIndex: swipeView.currentIndex
                interactive: true
                onCurrentIndexChanged: {
                    if (currentIndex !== swipeView.currentIndex) {
                        swipeView.currentIndex = currentIndex
                    }
                }
            }

            Item { Layout.fillWidth: true }

            // Next button
            Controls.ToolButton {
                id: nextButton
                icon.name: "go-next"
                enabled: swipeView.currentIndex < swipeView.count - 1
                opacity: enabled ? 1.0 : 0.3
                onClicked: swipeView.currentIndex++

                Controls.ToolTip.visible: hovered
                Controls.ToolTip.text: qsTr("Next")
            }

            // Menu button
            Controls.ToolButton {
                icon.name: "application-menu"
                onClicked: optionMenu.popup()

                Controls.Menu {
                    id: optionMenu
                    
                    Controls.MenuItem {
                        text: qsTr("About Nyarch Wizard")
                        icon.name: "help-about"
                        onTriggered: aboutDialog.open()
                    }

                    Controls.MenuItem {
                        text: qsTr("Quit")
                        icon.name: "application-exit"
                        onTriggered: Qt.quit()
                    }
                }
            }
        }
    }

    // Main content - SwipeView for carousel navigation
    Controls.SwipeView {
        id: swipeView
        anchors.fill: parent
        clip: true

        Repeater {
            model: pagesModel

            Loader {
                active: Controls.SwipeView.isCurrentItem || Controls.SwipeView.isNextItem || Controls.SwipeView.isPreviousItem
                
                sourceComponent: WizardPage {
                    pageTitle: model.title
                    pageIcon: model.icon
                    pageBody: model.body
                    pageApps: model.apps
                    isWelcomePage: index === 0
                }
            }
        }
    }

    // About Dialog
    Kirigami.Dialog {
        id: aboutDialog
        title: qsTr("About Nyarch Wizard")
        standardButtons: Kirigami.Dialog.Close
        preferredWidth: Kirigami.Units.gridUnit * 20

        ColumnLayout {
            spacing: Kirigami.Units.largeSpacing

            Image {
                source: picturesPath + "/nyarchwitch.svg"
                Layout.preferredWidth: Kirigami.Units.gridUnit * 8
                Layout.preferredHeight: Kirigami.Units.gridUnit * 8
                Layout.alignment: Qt.AlignHCenter
                fillMode: Image.PreserveAspectFit
                mipmap: true
                smooth: true
                sourceSize.width: 256
                sourceSize.height: 256
            }

            Kirigami.Heading {
                text: qsTr("Nyarch Wizard")
                level: 1
                Layout.alignment: Qt.AlignHCenter
            }

            Controls.Label {
                text: qsTr("Version 0.1.0")
                Layout.alignment: Qt.AlignHCenter
                opacity: 0.7
            }

            Controls.Label {
                text: qsTr("A welcome wizard for Nyarch Linux to help you discover recommended applications.")
                wrapMode: Text.WordWrap
                horizontalAlignment: Text.AlignHCenter
                Layout.fillWidth: true
            }

            Controls.Label {
                text: qsTr("Built with Kirigami for KDE Plasma")
                Layout.alignment: Qt.AlignHCenter
                opacity: 0.7
            }

            Controls.Label {
                text: "© 2024 Nyarch Linux"
                Layout.alignment: Qt.AlignHCenter
                opacity: 0.5
            }
        }
    }

    // Keyboard navigation
    Shortcut {
        sequence: "Left"
        onActivated: if (swipeView.currentIndex > 0) swipeView.currentIndex--
    }

    Shortcut {
        sequence: "Right"
        onActivated: if (swipeView.currentIndex < swipeView.count - 1) swipeView.currentIndex++
    }

    Shortcut {
        sequence: StandardKey.Quit
        onActivated: Qt.quit()
    }
}
