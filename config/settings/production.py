from .base import *
import os

# 1. ОТКЛЮЧАЕМ РЕЖИМ ОТЛАДКИ (обязательно для безопасности!)
DEBUG = False

# 2. РАЗРЕШАЕМ ДОСТУП ТОЛЬКО С ВАШЕГО БУДУЩЕГО ДОМЕНА
# Замените 'yourusername' на ваш логин на PythonAnywhere
ALLOWED_HOSTS = ['yourusername.pythonanywhere.com']

# 3. УКАЗЫВАЕМ ПУТЬ ДЛЯ СТАТИКИ
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')
STATIC_URL = '/static/'

# 4. (Опционально) Защита на будущее для HTTPS
# CSRF_COOKIE_SECURE = True
# SESSION_COOKIE_SECURE = True