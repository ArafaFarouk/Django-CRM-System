# نظام CRM بسيط (Django)

مشروع إدارة سجلات العملاء مبني على Django، يتضمن تسجيل/تسجيل دخول المستخدمين ولوحة تحكم لعرض السجلات وإنشائها وتحديثها وحذفها، بالإضافة إلى البحث.

## المزايا
- تسجيل مستخدم جديد وتسجيل الدخول والخروج.
- لوحة تحكم لعرض السجلات.
- إنشاء/عرض/تعديل/حذف سجل.
- بحث في السجلات بالاسم الأول أو رقم السجل.
- صفحات قوالب جاهزة مع `crispy-forms` و `bootstrap4`.

## التقنية المستخدمة
- Python
- Django 6.0.1
- django-crispy-forms + crispy-bootstrap4
- قاعدة بيانات SQLite (افتراضيًا)

## هيكلة مختصرة
- التطبيق الرئيسي: `webapp`
- إعدادات المشروع: `main_crm/settings.py`
- المسارات: `main_crm/urls.py` و `webapp/urls.py`
- القوالب: `templates/`

## التشغيل المحلي
1. أنشئ بيئة افتراضية:
```bash
python -m venv .venv
```
2. فعّل البيئة الافتراضية:
```bash
.venv\\Scripts\\activate
```
3. ثبّت المتطلبات:
```bash
pip install -r requirment.txt
```
4. نفّذ الهجرات:
```bash
python manage.py migrate
```
5. (اختياري) أنشئ مستخدمًا إداريًا:
```bash
python manage.py createsuperuser
```
6. شغّل الخادم:
```bash
python manage.py runserver
```

## ملاحظات
- الإعداد `DEBUG` مضبوط على `False` في `main_crm/settings.py`. للاستخدام التطويري يمكن تغييره إلى `True`.
- قاعدة البيانات الافتراضية `db.sqlite3`.

