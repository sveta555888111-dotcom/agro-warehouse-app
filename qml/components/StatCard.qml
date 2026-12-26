import QtQuick
import QtQuick.Controls

Rectangle {
    id: root
    property string title: ""
    property string value: "0"
    property string description: ""

    implicitWidth: 250
    implicitHeight: 132
    radius: 12
    color: "white"
    border.color: "#E0E7E1"

    Column {
        anchors.fill: parent
        anchors.margins: 18
        spacing: 8

        Text {
            text: root.title
            color: "#637267"
            font.pixelSize: 13
        }
        Text {
            text: root.value
            color: "#203D2D"
            font.pixelSize: 29
            font.bold: true
        }
        Text {
            text: root.description
            color: "#8A968D"
            font.pixelSize: 11
        }
    }
}
