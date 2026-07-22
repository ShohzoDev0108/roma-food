# PythonAnywhere'ga Deploy Qilish Qo'llanmasi

## 1. Kodni yuklash

PythonAnywhere Bash konsolida:

```bash
git clone https://github.com/<username>/<repo>.git
cd <repo>
```

Agar loyiha allaqachon serverda bo'lsa, yangilash uchun:

```bash
cd <repo>
git pull
```

## 2. Virtual muhit yaratish

```bash
python3.11 -m venv venv
source venv/bin/activate
```

## 3. Paketlarni o'rnatish

```bash
pip install -r requirements.txt
```

## 4. .env faylini yaratish

Loyiha ildizida `.env` faylini qo'lda yarating (bu fayl git'ga yuklanmaydi,
shuning uchun serverda alohida yaratish kerak):

```bash
nano .env
```

`.env.example` namunasiga asoslanib, haqiqiy qiymatlarni kiriting:

```
SECRET_KEY=<yangi-tasodifiy-maxfiy-kalit>
DEBUG=False
ALLOWED_HOSTS=<username>.pythonanywhere.com
CSRF_TRUSTED_ORIGINS=https://<username>.pythonanywhere.com
```

Yangi SECRET_KEY generatsiya qilish uchun:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

## 5. Migratsiyalarni bajarish

```bash
python manage.py migrate
```

## 6. Statik fayllarni yig'ish

```bash
python manage.py collectstatic
```

Bu barcha statik fayllarni `staticfiles/` papkasiga yig'adi.

## 7. Web App sozlash (PythonAnywhere Dashboard)

1. **Web** bo'limiga o'ting va yangi web app yarating (Manual configuration,
   Python 3.11).
2. **Virtualenv** qismida venv yo'lini ko'rsating:
   `/home/<username>/<repo>/venv`
3. **Static files** qismida quyidagini qo'shing:
   - URL: `/static/` → Directory: `/home/<username>/<repo>/staticfiles`
   - URL: `/media/` → Directory: `/home/<username>/<repo>/media`

## 8. WSGI faylini sozlash

**Web** bo'limida WSGI configuration file havolasini oching va mazmunini
quyidagicha tahrirlang (loyiha nomi va yo'lni o'zingizga moslang):

```python
import os
import sys

path = '/home/<username>/<repo>'
if path not in sys.path:
    sys.path.append(path)

os.environ['DJANGO_SETTINGS_MODULE'] = 'fastfood_project.settings'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

## 9. Qayta ishga tushirish

**Web** bo'limida **Reload** tugmasini bosing va saytni brauzerda tekshiring.

## Har bir yangilanishdan keyin

```bash
git pull
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py collectstatic
```

va **Web** bo'limida **Reload** tugmasini bosing.
