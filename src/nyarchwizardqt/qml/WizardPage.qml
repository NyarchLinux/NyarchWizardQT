// SPDX-License-Identifier: GPL-3.0-or-later
// SPDX-FileCopyrightText: 2024 Nyarch Linux

import QtQuick
import QtQuick.Layouts
import QtQuick.Controls as Controls
import org.kde.kirigami as Kirigami

Kirigami.ScrollablePage {
    id: wizardPage

    property string pageTitle: ""
    property string pageIcon: ""
    property string pageBody: ""
    property var pageApps: []
    property bool isWelcomePage: false

    title: pageTitle

    ColumnLayout {
        anchors.left: parent.left
        anchors.right: parent.right
        
        // Ensure the layout takes up at least the whole viewable height on the welcome page
        property real minHeight: wizardPage.height - wizardPage.topPadding - wizardPage.bottomPadding
        height: isWelcomePage ? Math.max(implicitHeight, minHeight) : implicitHeight

        spacing: Kirigami.Units.largeSpacing

        // Spacer for vertically centering welcome page
        Item {
            visible: isWelcomePage
            Layout.fillHeight: true
        }

        // Page header with icon
        Item {
            Layout.fillWidth: true
            Layout.preferredHeight: Kirigami.Units.gridUnit * 12
            Layout.topMargin: Kirigami.Units.gridUnit * 2

            ColumnLayout {
                anchors.centerIn: parent
                spacing: Kirigami.Units.largeSpacing

                // Icon - use custom image for welcome page
                Image {
                    id: pageIconImage
                    visible: isWelcomePage
                    source: isWelcomePage ? picturesPath + "/nyarchwitch.svg" : ""
                    Layout.preferredWidth: Kirigami.Units.gridUnit * 12
                    Layout.preferredHeight: Kirigami.Units.gridUnit * 12
                    Layout.alignment: Qt.AlignHCenter
                    fillMode: Image.PreserveAspectFit
                    mipmap: true
                    smooth: true
                    sourceSize.width: 512
                    sourceSize.height: 512
                }

                // Themeable icon for other pages
                Kirigami.Icon {
                    visible: !isWelcomePage && pageIcon.endsWith("-symbolic")
                    source: (!isWelcomePage && pageIcon.endsWith("-symbolic")) ? picturesPath + "/" + pageIcon + ".svg" : ""
                    isMask: true
                    Layout.preferredWidth: Kirigami.Units.gridUnit * 6
                    Layout.preferredHeight: Kirigami.Units.gridUnit * 6
                    Layout.alignment: Qt.AlignHCenter
                }

                // Title
                Kirigami.Heading {
                    text: pageTitle
                    level: 1
                    Layout.alignment: Qt.AlignHCenter
                    horizontalAlignment: Text.AlignHCenter
                    wrapMode: Text.WordWrap
                    Layout.maximumWidth: Kirigami.Units.gridUnit * 25
                }

                // Description
                Controls.Label {
                    text: pageBody
                    Layout.alignment: Qt.AlignHCenter
                    horizontalAlignment: Text.AlignHCenter
                    wrapMode: Text.WordWrap
                    Layout.maximumWidth: Kirigami.Units.gridUnit * 25
                    opacity: 0.8
                }
            }
        }

        // App list (only if not welcome page and has apps)
        Kirigami.FormLayout {
            visible: !isWelcomePage && pageApps.length > 0
            Layout.fillWidth: true
            Layout.topMargin: Kirigami.Units.gridUnit

            Repeater {
                model: pageApps

                delegate: Kirigami.AbstractCard {
                    Layout.fillWidth: true
                    Layout.margins: Kirigami.Units.smallSpacing

                    contentItem: RowLayout {
                        spacing: Kirigami.Units.largeSpacing

                        // App icon
                        Image {
                            source: picturesPath + "/" + modelData.icon + ".png"
                            Layout.preferredWidth: Kirigami.Units.gridUnit * 3
                            Layout.preferredHeight: Kirigami.Units.gridUnit * 3
                            fillMode: Image.PreserveAspectFit

                            // Fallback to generic icon if image not found
                            onStatusChanged: {
                                if (status === Image.Error) {
                                    source = ""
                                }
                            }

                            // Fallback Kirigami icon
                            Kirigami.Icon {
                                anchors.fill: parent
                                source: "application-x-executable"
                                visible: parent.status === Image.Error
                            }
                        }

                        // App info
                        ColumnLayout {
                            Layout.fillWidth: true
                            spacing: Kirigami.Units.smallSpacing

                            Controls.Label {
                                text: modelData.title
                                font.bold: true
                                Layout.fillWidth: true
                                elide: Text.ElideRight
                            }

                            Controls.Label {
                                text: modelData.subtitle
                                opacity: 0.7
                                Layout.fillWidth: true
                                wrapMode: Text.WordWrap
                                font.pointSize: Kirigami.Theme.smallFont.pointSize
                            }
                        }

                        // Install button
                        Controls.Button {
                            text: qsTr("Install")
                            icon.name: "download"
                            
                            onClicked: {
                                // Use flatpak-spawn to open Discover on the host
                                Qt.openUrlExternally("appstream://" + modelData.appId)
                            }
                        }
                    }
                }
            }
        }

        // Spacer for welcome page
        Item {
            visible: isWelcomePage
            Layout.fillHeight: true
        }

        // Welcome page hint
        Controls.Label {
            visible: isWelcomePage
            text: qsTr("Swipe or use the arrow buttons to explore app categories")
            Layout.alignment: Qt.AlignHCenter
            opacity: 0.6
            font.italic: true
            Layout.bottomMargin: Kirigami.Units.gridUnit * 2
        }
    }
}
