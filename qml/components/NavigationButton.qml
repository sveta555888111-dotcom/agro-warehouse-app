import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

Button {
    id: control
    property bool selected: false
    Layout.fillWidth: true
    implicitHeight: 46
    hoverEnabled: true

    contentItem: Text {
        text: control.text
        color: control.selected ? "#203D2D" : "white"
        font.pixelSize: 14
        font.bold: control.selected
        verticalAlignment: Text.AlignVCenter
        leftPadding: 14
    }

    background: Rectangle {
        radius: 8
        color: control.selected ? "#DCE9DF" :
               control.hovered ? "#345640" : "transparent"
    }
}
