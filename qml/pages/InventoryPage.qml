import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import "../components"

Page {
    id: root
    background: Rectangle { color: "#F4F6F4" }

    function openNew() {
        materialDialog.editingId = 0
        nameField.text = ""
        categoryBox.currentIndex = 0
        unitBox.currentIndex = 0
        minimumField.text = "0"
        materialDialog.open()
    }

    function openEdit(item) {
        materialDialog.editingId = item.id
        nameField.text = item.name
        categoryBox.currentIndex = categoryBox.find(item.category)
        unitBox.currentIndex = unitBox.find(item.unit)
        minimumField.text = String(item.min_quantity)
        materialDialog.open()
    }

    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 24
        spacing: 14

        Label {
            text: "Складские запасы"
            font.pixelSize: 27
            font.bold: true
            color: "#203D2D"
        }
        Label {
            text: "Каталог материалов и текущие остатки"
            color: "#718075"
        }

        RowLayout {
            Layout.fillWidth: true
            TextField {
                id: searchField
                Layout.fillWidth: true
                placeholderText: "Поиск по названию или категории..."
                onTextChanged: controller.set_search_text(text)
            }
            CheckBox {
                text: "Только низкий запас"
                onToggled: controller.set_low_stock_only(checked)
            }
            Button {
                text: "+ Добавить материал"
                highlighted: true
                onClicked: root.openNew()
            }
        }

        Label {
            text: "Найдено материалов: " + controller.materials.length
            color: "#718075"
        }

        ListView {
            id: materialList
            Layout.fillWidth: true
            Layout.fillHeight: true
            spacing: 9
            clip: true
            model: controller.materials
            delegate: MaterialCard {
                width: materialList.width
                materialData: modelData
                onEditRequested: function(item) { root.openEdit(item) }
                onDeleteRequested: function(materialId) {
                    controller.delete_material(materialId)
                }
            }
            ScrollBar.vertical: ScrollBar {}
        }
    }

    Dialog {
        id: materialDialog
        property int editingId: 0
        title: editingId === 0 ? "Новый материал" : "Изменение материала"
        modal: true
        anchors.centerIn: parent
        width: 430
        standardButtons: Dialog.Save | Dialog.Cancel

        onAccepted: {
            var minimum = Number(minimumField.text)
            if (editingId === 0) {
                controller.add_material(
                    nameField.text,
                    categoryBox.currentText,
                    unitBox.currentText,
                    minimum
                )
            } else {
                controller.update_material(
                    editingId,
                    nameField.text,
                    categoryBox.currentText,
                    unitBox.currentText,
                    minimum
                )
            }
        }

        contentItem: ColumnLayout {
            spacing: 10
            Label { text: "Название" }
            TextField { id: nameField; Layout.fillWidth: true; placeholderText: "Например, семена пшеницы" }
            Label { text: "Категория" }
            ComboBox {
                id: categoryBox
                Layout.fillWidth: true
                model: ["Семена", "Удобрения", "Топливо", "Химия", "Запчасти", "Корма", "Прочее"]
            }
            Label { text: "Единица измерения" }
            ComboBox {
                id: unitBox
                Layout.fillWidth: true
                model: ["кг", "л", "шт."]
            }
            Label { text: "Минимальный остаток" }
            TextField {
                id: minimumField
                Layout.fillWidth: true
                text: "0"
                validator: DoubleValidator { bottom: 0; decimals: 3 }
                inputMethodHints: Qt.ImhFormattedNumbersOnly
            }
        }
    }
}
