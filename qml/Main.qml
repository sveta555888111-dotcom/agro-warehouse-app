import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import "pages"
import "components"

ApplicationWindow {
    id: root
    visible: true
    width: 1180
    height: 760
    minimumWidth: 920
    minimumHeight: 620
    title: "Складские запасы АПК"
    color: "#F4F6F4"

    property int currentPage: 0

    RowLayout {
        anchors.fill: parent
        spacing: 0

        Rectangle {
            Layout.preferredWidth: 230
            Layout.fillHeight: true
            color: "#203D2D"

            ColumnLayout {
                anchors.fill: parent
                anchors.margins: 16
                spacing: 10

                Label {
                    text: "СКЛАД АПК"
                    color: "white"
                    font.pixelSize: 23
                    font.bold: true
                    Layout.bottomMargin: 22
                }

                NavigationButton {
                    text: "Склад"
                    selected: root.currentPage === 0
                    onClicked: root.currentPage = 0
                }
                NavigationButton {
                    text: "Движение товаров"
                    selected: root.currentPage === 1
                    onClicked: root.currentPage = 1
                }
                NavigationButton {
                    text: "История операций"
                    selected: root.currentPage === 2
                    onClicked: root.currentPage = 2
                }
                NavigationButton {
                    text: "Аналитика"
                    selected: root.currentPage === 3
                    onClicked: root.currentPage = 3
                }

                Item { Layout.fillHeight: true }
                Label {
                    text: "Учёт складских запасов"
                    color: "#C6D5CA"
                    font.pixelSize: 11
                    Layout.bottomMargin: 8
                }
            }
        }

        StackLayout {
            Layout.fillWidth: true
            Layout.fillHeight: true
            currentIndex: root.currentPage

            InventoryPage {}
            MovementPage {}
            HistoryPage {}
            AnalyticsPage {}
        }
    }

    Dialog {
        id: messageDialog
        property string message: ""
        title: "Сообщение"
        modal: true
        standardButtons: Dialog.Ok
        anchors.centerIn: parent
        contentItem: Label {
            text: messageDialog.message
            wrapMode: Text.WordWrap
            width: 330
        }
    }

    Connections {
        target: controller
        function onMessageRaised(message) {
            messageDialog.message = message
            messageDialog.open()
        }
    }
}
