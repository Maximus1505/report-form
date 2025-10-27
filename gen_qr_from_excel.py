import os
import qrcode
import win32com.client as win32
import win32timezone

from PIL import Image

# --- настройки полей ---
FIELDS = {
    "Номер МЛ": "K4",
    "Номер требования": "N4",
    "Номер заказа": "A9",
    "Шифр детали": "C9",
    "Наименование детали": "G9",
    "Количество заготовок": "J9",
    "Количество деталей": "P9",
    "Длина заготовки": "M9",
    "Дата запуска": "R9",
    "Марка материала": "A16",
    "Сечение материала": "O16"
}

# куда вставлять QR
QR_CELL = "S4"

def get_active_excel():
    excel = win32.gencache.EnsureDispatch('Excel.Application')
    wb = excel.ActiveWorkbook
    if wb is None:
        raise RuntimeError("Нет активной книги Excel. Откройте маршрутный лист.")
    ws = excel.ActiveSheet
    return excel, wb, ws

def read_fields(ws):
    data = {}
    for name, cell in FIELDS.items():
        value = ws.Range(cell).Value
        data[name] = str(value).strip() if value is not None else ""
    return data

def make_qr(data_dict):
    # Можно здесь изменить формат QR — например, добавить ссылку
    text = "\n".join([f"{k}: {v}" for k, v in data_dict.items()])
    qr = qrcode.QRCode(version=1, box_size=1, border=1)
    qr.add_data(text)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white").convert("RGB")
    return img

def insert_qr(ws, img, cell):
    temp_path = os.path.abspath("qr_temp.png")
    img.save(temp_path)
    left = ws.Range(cell).Left
    top = ws.Range(cell).Top
    ws.Shapes.AddPicture(temp_path, False, True, left, top, img.width, img.height)
    os.remove(temp_path)

def main():
    print("Подключаюсь к Excel...")
    excel, wb, ws = get_active_excel()
    print("Читаю данные из маршрутного листа...")
    data = read_fields(ws)
    print("Генерирую QR-код...")
    img = make_qr(data)
    print("Вставляю QR-код на лист...")
    insert_qr(ws, img, QR_CELL)
    wb.Save()
    print("✅ Готово! QR-код вставлен и файл сохранён.")

if __name__ == "__main__":
    main()
