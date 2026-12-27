\# Subway Surfers Speedrun — Flask-страница (ДЗ 4)



\## Данные

\- \*\*Источник:\*\* Speedrun.com / Kaggle (Subway Surfers).

\- \*\*Период/срез:\*\* 1000 записей (raw), после очистки — 998 строк.

\- \*\*Смысл одной строки:\*\* один валидный забег (run) в таблице спидранa.

\- \*\*Ограничения:\*\* срез 1000 записей из 2827, выводы ограничены этим срезом; часть записей удалена при очистке (невалидное время).



\## Три столбца

\- `cat\_name` (X) — категория спидранa.

\- `time\_sec` (Y) — время забега, секунды.

\- `platform\_name` (фильтр) — платформа (android / ios / web / windows phone).



\## График и агрегация

\- Тип: `bar`.

\- Агрегация: `median` (медиана устойчивее среднего к длинным выбросам).

\- Заголовок: «Subway Surfers: медианное время забега по категориям».

\- Оси: X — категория спидранa, Y — медианное время забега, секунды.



\## Фильтр и категории

\- `all` — Все платформы.

\- `android` — Android.

\- `ios` — iOS.

\- `web` — Web.

\- `windows phone` — Windows Phone.

\- `DEFAULT\_FILTER = "all"`.



\## Команды запуска



\### Локально

python check\_setup.py

python app.py

Открыть: http://localhost:5000



\### Docker

docker compose up --build

Открыть: http://localhost:5000



\## Проверочные URL

1\. http://localhost:5000/

2\. http://localhost:5000/?platform\_name=android

3\. http://localhost:5000/?platform\_name=ios

4\. http://localhost:5000/chart.png?filter=android

5\. http://localhost:5000/chart.png?filter=invalid — ошибка 400





\## Скриншот

В папке проекта приложен файл screenshot.png — скриншот работающей страницы.

