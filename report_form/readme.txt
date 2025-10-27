REPORT FORM - быстрое развёртывание на GitHub Pages и Google Sheets
Prepared for: https://github.com/Maximus1505
Author: assistant (prepared assets)

Содержание архива:
- index.html
- script.js
- style.css
- readme.txt (этот файл)

=== ШАГ 1: Создайте Google Таблицу ===
1. Войдите в Google (аккаунт: ilikerainday@google.com).
2. Создайте новую Google Таблицу и назовите её exactly: Отчеты
3. В первой строке таблицы создайте заголовки (по порядку):
   Дата | № Заказа | Исполнитель | Рабочий центр | Шифр | Наименование | Операции | Количество | № маршрутного листа | Норма времени | Выработка

=== ШАГ 2: Вставьте Apps Script (приёмник данных) ===
1. В Google Таблице: Расширения → Apps Script
2. Создайте новый проект и вставьте следующий код в Code.gs:

function doPost(e) {
  try {
    var ss = SpreadsheetApp.getActiveSpreadsheet();
    var sheet = ss.getSheets()[0]; // лист Отчеты
    var data = JSON.parse(e.postData.contents);

    // Подготовим строку в том же порядке, что и заголовки
    var row = [
      data.date || new Date(),
      data.order_number || '',
      data.executor || '',
      data.work_center || '',
      data.code || '',
      data.part_name || '',
      data.operation || '',
      data.quantity || '',
      data.ml_number || '',
      data.time_norm || '',
      data.total_output || ''
    ];
    sheet.appendRow(row);

    return ContentService.createTextOutput(JSON.stringify({result:'success'})).setMimeType(ContentService.MimeType.JSON);
  } catch (err) {
    return ContentService.createTextOutput(JSON.stringify({result:'error', message: err.toString()})).setMimeType(ContentService.MimeType.JSON);
  }
}

3. Сохраните проект (например, ReportReceiver).
4. Deploy → New deployment → Web app
   - Execute as: Me (ваш аккаунт ilikerainday@google.com)
   - Who has access: Anyone (even anonymous)
5. Нажмите Deploy и скопируйте Web app URL (это SCRIPT_URL).

=== ШАГ 3: Подключите URL в script.js ===
1. Откройте script.js и замените переменную SCRIPT_URL (первая строка) на полученный Web app URL в кавычках.
   Пример:
   const SCRIPT_URL = "https://script.google.com/macros/s/AKfycbxyz.../exec";

=== ШАГ 4: Разверните на GitHub Pages ===
1. Создайте репозиторий на GitHub: report-form (или любое другое имя).
2. Загрузите файлы index.html, script.js, style.css в репозиторий (в корень).
3. В GitHub: Settings → Pages → Source → Branch: main (root) → Save.
4. GitHub Pages через минуту выдаст URL:
   https://Maximus1505.github.io/<repo>/
   (в нашем случае для простоты: https://Maximus1505.github.io/report-form/)

=== ШАГ 5: Генерация QR-кодов ===
Генерируйте QR с URL, например:
https://Maximus1505.github.io/report-form/?ml_number=ML-2975&order_number=1&code=UD.ZKA.00.006&part_name=%D0%92%D1%82%D1%83%D0%BB%D0%BA%D0%B0%20%D0%BE%D0%BF%D0%BE%D1%80%D0%BD%D0%B0%D1%8F&blanks_qty=4&details_qty=50&length=27&start_date=2025-10-16&material=%D0%A1%D1%82%D0%B0%D0%BB%D1%8C%2035&section=%C3%9850

=== Тестирование ===
1. Откройте ссылку на телефоне — форма должна загрузиться, показывать камеру и подставлять данные, если QR содержит ссылку или JSON.
2. Заполните исполнитель/операция/количество и нажмите Отправить — в вашей Google Таблице появится новая строка.

=== Примечания ===
- Если вы используете GitHub Pages с HTTPS, камера в браузере будет работать корректно.
- Если хотите, могу помочь с заливкой репозитория и финальной проверкой.
- Для безопасности: убедитесь, что Web app в Apps Script настроен на "Anyone, even anonymous" только если это соответствует политике вашего предприятия.
