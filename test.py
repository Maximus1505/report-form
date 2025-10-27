import openpyxl
import qrcode

# Пути к файлам
route_path = "Маршрутный лист образец.xlsx"
report_path = "Отчет образец.xlsx"

# === 1. Открываем маршрутный лист ===
wb_route = openpyxl.load_workbook(route_path, data_only=True)
ws_route = wb_route.active

# Извлечение данных по вашим координатам
data = {
    "Номер маршрутного листа": ws_route["K4"].value,
    "Номер требования": ws_route["N4"].value,
    "Номер заказа": ws_route["A9"].value,
    "Шифр детали": ws_route["C9"].value,
    "Наименование детали": ws_route["G9"].value,
    "Количество заготовок": ws_route["J9"].value,
    "Количество деталей": ws_route["P9"].value,
    "Длина заготовки": ws_route["M9"].value,
    "Дата запуска": ws_route["R9"].value,
    "Марка материала": ws_route["A16"].value,
    "Сечение материала": ws_route["O16"].value,
}

# === 2. Генерация QR-кода ===
# Данные, которые будем кодировать в QR
qr_text = (
    f"МЛ: {data['Номер маршрутного листа']}\n"
    f"Заказ: {data['Номер заказа']}\n"
    f"Шифр: {data['Шифр детали']}\n"
    f"Наименование: {data['Наименование детали']}"
)

qr_img = qrcode.make(qr_text)

# Сохраняем QR-код в файл
qr_filename = f"qr_{data['Номер маршрутного листа']}.png"
qr_img.save(qr_filename)
print(f"✅ QR-код сохранён как {qr_filename}")

# (Дополнительно можно вставлять QR-код в Excel, если нужно)
# from openpyxl.drawing.image import Image
# img = Image(qr_filename)
# ws_route.add_image(img, "S4")  # вставить в маршрутный лист
# wb_route.save("Маршрутный лист с QR.xlsx")

# === 3. Добавляем данные в отчёт ===
wb_report = openpyxl.load_workbook(report_path)
ws_report = wb_report.active

new_row = [
    data["Дата запуска"],          # Дата
    data["Номер заказа"],          # Заказ
    "",                            # Пост (рабочий центр)
    "",                            # ФИО
    data["Шифр детали"],           # Шифр
    data["Наименование детали"],   # Название
    "", "", "",                    # Операция, Факт, Поправка
    data["Номер маршрутного листа"], # № марш-го листа
    "", "", "", "", "", "", "", ""  # Остальные столбцы
]

ws_report.append(new_row)
wb_report.save("Отчет_обновленный.xlsx")

print("✅ Данные успешно добавлены в файл 'Отчет_обновленный.xlsx'")
