import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

Rectangle {
    id: root
    property var materialData: ({})
    signal editRequested(var item)
    signal deleteRequested(int materialId)

    implicitHeight: 88
    radius: 10
    color: "white"
    border.color: "#E0E7E1"

    RowLayout {
        anchors.fill: parent
        anchors.margins: 14
        spacing: 12

        ColumnLayout {
            Layout.fillWidth: true
            spacing: 4
            Label {
                text: root.materialData.name || ""
                font.pixelSize: 16
                font.bold: true
                color: "#203D2D"
            }
            Label {
                text: (root.materialData.category || "") + " · " +
                      (root.materialData.balance || 0) + " " +
                      (root.materialData.unit || "")
                color: "#64746A"
                font.pixelSize: 12
            }
        }

        Label {
            text: "Мин.: " + (root.materialData.min_quantity || 0) + " " +
                  (root.materialData.unit || "")
            color: "#64746A"
            font.pixelSize: 11
        }
        Button {
            text: "Изменить"
            onClicked: root.editRequested(root.materialData)
        }
        Button {
            text: "Удалить"
            onClicked: root.deleteRequested(root.materialData.id)
        }
    }
}
