import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

Page {
    background: Rectangle { color: "#F4F6F4" }

    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 24
        spacing: 12

        Label {
            text: "История операций"
            font.pixelSize: 27
            font.bold: true
            color: "#203D2D"
        }
        Label {
            text: "Последние операции поступления и расхода"
            color: "#718075"
        }

        RowLayout {
            Layout.fillWidth: true
            Label { text: "Дата"; Layout.preferredWidth: 100; font.bold: true }
            Label { text: "Материал"; Layout.fillWidth: true; font.bold: true }
            Label { text: "Операция"; Layout.preferredWidth: 130; font.bold: true }
            Label { text: "Количество"; Layout.preferredWidth: 110; font.bold: true }
        }

        ListView {
            id: historyList
            Layout.fillWidth: true
            Layout.fillHeight: true
            spacing: 6
            clip: true
            model: controller.movements
            delegate: Rectangle {
                width: historyList.width
                height: 62
                radius: 8
                color: "white"
                border.color: "#E0E7E1"

                RowLayout {
                    anchors.fill: parent
                    anchors.margins: 10
                    Label { text: modelData.movement_date; Layout.preferredWidth: 100; color: "#64746A" }
                    ColumnLayout {
                        Layout.fillWidth: true
                        spacing: 2
                        Label { text: modelData.material_name; font.bold: true; color: "#203D2D" }
                        Label { text: modelData.comment; font.pixelSize: 11; color: "#8A968D" }
                    }
                    Label {
                        text: modelData.movement_type
                        Layout.preferredWidth: 130
                        color: modelData.movement_type === "Поступление" ? "#26834A" : "#B15B40"
                    }
                    Label {
                        text: modelData.quantity + " " + modelData.unit
                        Layout.preferredWidth: 110
                        font.bold: true
                    }
                }
            }
            ScrollBar.vertical: ScrollBar {}
        }
    }
}
