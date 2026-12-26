import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

Page {
    background: Rectangle { color: "#F4F6F4" }

    ColumnLayout {
        anchors.top: parent.top
        anchors.left: parent.left
        anchors.right: parent.right
        anchors.margins: 26
        spacing: 14

        Label {
            text: "Движение товаров"
            font.pixelSize: 27
            font.bold: true
            color: "#203D2D"
        }
        Label {
            text: "Оформление поступления или расхода материала"
            color: "#718075"
        }

        Rectangle {
            Layout.fillWidth: true
            implicitHeight: 360
            radius: 12
            color: "white"
            border.color: "#E0E7E1"

            ColumnLayout {
                anchors.fill: parent
                anchors.margins: 22
                spacing: 12

                Label { text: "Материал"; font.bold: true }
                ComboBox {
                    id: materialBox
                    Layout.fillWidth: true
                    model: controller.materialOptions
                    textRole: "name"
                    valueRole: "id"
                }
                Label { text: "Тип операции"; font.bold: true }
                ComboBox {
                    id: movementTypeBox
                    Layout.fillWidth: true
                    model: ["Поступление", "Расход"]
                }
                Label { text: "Количество"; font.bold: true }
                TextField {
                    id: quantityField
                    Layout.fillWidth: true
                    placeholderText: "Введите количество"
                    validator: DoubleValidator { bottom: 0.000001; decimals: 3 }
                    inputMethodHints: Qt.ImhFormattedNumbersOnly
                }
                Label { text: "Комментарий"; font.bold: true }
                TextField {
                    id: commentField
                    Layout.fillWidth: true
                    placeholderText: "Например, выдача в производство"
                }
                Button {
                    text: "Сохранить операцию"
                    highlighted: true
                    Layout.alignment: Qt.AlignRight
                    onClicked: {
                        if (materialBox.currentIndex < 0 || quantityField.text.trim() === "") {
                            return
                        }
                        controller.add_movement(
                            Number(materialBox.currentValue),
                            movementTypeBox.currentText,
                            Number(quantityField.text),
                            commentField.text
                        )
                        quantityField.text = ""
                        commentField.text = ""
                    }
                }
            }
        }

        Label {
            text: "Остаток рассчитывается автоматически по всем операциям. Расход больше доступного остатка запрещён."
            wrapMode: Text.WordWrap
            Layout.fillWidth: true
            color: "#64746A"
        }
    }
}
