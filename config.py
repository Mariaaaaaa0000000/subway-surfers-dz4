"""НАСТРОЙКИ ПРОЕКТА SUBWAY SURFERS — ДЗ 4.

Настроено под очищенный датасет data/clean.csv (998 забегов).
"""
import os

# 1. ОТКУДА ЧИТАТЬ ДАННЫЕ
CSV_PATH = os.getenv("DATA_FILE", "data/clean.csv")

# 2. ТРИ СТОЛБЦА ДЛЯ ГРАФИКА
X_COLUMN = "cat_name"
Y_COLUMN = "time_sec"
FILTER_COLUMN = "platform_name"

# 3. КНОПКИ ФИЛЬТРА
FILTER_OPTIONS = {
    "all": "Все платформы",
    "android": "Android",
    "ios": "iOS",
    "web": "Web",
    "windows phone": "Windows Phone",
}

DEFAULT_FILTER = "all"

# 4. ТИП ГРАФИКА И АГРЕГАЦИЯ
CHART_TYPE = "bar"
AGGREGATION = "median"
X_IS_DATE = False

# 5. ТЕКСТЫ НА СТРАНИЦЕ
PAGE_TITLE = "Subway Surfers: медианное время забега по категориям"
PAGE_SUBTITLE = "Данные Speedrun.com · 998 забегов после очистки"
FILTER_LABEL = "Выберите платформу"
X_LABEL = "Категория спидранa"
Y_LABEL = "Медианное время забега, секунды"

SOURCE_NOTE = (
    "Источник: Speedrun.com / Kaggle (Subway Surfers), "
    "срез 1000 записей, после очистки 998 строк"
)