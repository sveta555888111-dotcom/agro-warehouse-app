import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import "../components"

Page {
    background: Rectangle { color: "#F4F6F4" }

    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 24
        spacing: 14

        Label {
            text: "Аналитика склада"
            font.pixelSize: 27
            font.bold: true
            color: "#203D2D"
        }
        Label {
            text: "Показатели рассчитываются по текущим данным базы"
            color: "#718075"
        }

        GridLayout {
            Layout.fillWidth: true
            columns: 2
            rowSpacing: 12
            columnSpacing: 12

            StatCard {
                Layout.fillWidth: true
                title: "Материалов в каталоге"
                value: String(controller.statistics.total_materials || 0)
                description: "Количество разных позиций"
            }
            StatCard {
                Layout.fillWidth: true
                title: "Низкий остаток"
                value: String(controller.statistics.low_stock || 0)
                description: "Позиции на уровне минимума или ниже"
            }
            StatCard {
                Layout.fillWidth: true
                title: "Всего операций"
                value: String(controller.statistics.total_movements || 0)
                description: "Поступления и расходы"
            }
            StatCard {
                Layout.fillWidth: true
                title: "Поступления"
                value: String(controller.statistics.incoming_count || 0)
                description: "Количество операций поступления"
            }
            StatCard {
                Layout.fillWidth: true
                title: "Расходы"
                value: String(controller.statistics.outgoing_count || 0)
                description: "Количество операций расхода"
            }
        }
    }
}
