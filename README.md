Last updated: 2026-12-06

# مكتبة logentries للغة APL

مكتبة logentries للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `logentries`.

## التثبيت

```
عمار مكتبة تحميل logentries
```

أو من داخل مشروعك:

```apl
استورد logentries
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `logentries`، فلازم تكون متسطبة:

```
pip install Logentries
```

## الكلمات اللي بتضيفها

**28 عنصراً عربياً** (الدوال: 18، الثوابت: 10).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `لوجينتريس_هيلبيرس_إلى_ونيكود` | `logentries.helpers.to_unicode` | دالة |
| `لوجينتريس_هيلبيرس_إنشاء_كويوي` | `logentries.helpers.create_queue` | دالة |
| `لوجينتريس_هيلبيرس_إنشاء_ونيكود` | `logentries.helpers.create_unicode` | دالة |
| `لوجينتريس_هيلبيرس_تشيك_توكين` | `logentries.helpers.check_token` | دالة |
| `لوجينتريس_هيلبيرس_هل_ونيكود` | `logentries.helpers.is_unicode` | دالة |
| `لوجينتريس_وتيلس_TLS_سوكيت_ابيندير` | `logentries.utils.TLSSocketAppender` | دالة |
| `لوجينتريس_وتيلس_TLS_سوكيت_ابيندير_افتح_كونيكتيون` | `logentries.utils.TLSSocketAppender.open_connection` | دالة |
| `لوجينتريس_وتيلس_بلين_نص_سوكيت_ابيندير` | `logentries.utils.PlainTextSocketAppender` | دالة |
| `لوجينتريس_وتيلس_بلين_نص_سوكيت_ابيندير_أغلق_كونيكتيون` | `logentries.utils.PlainTextSocketAppender.close_connection` | دالة |
| `لوجينتريس_وتيلس_بلين_نص_سوكيت_ابيندير_افتح_كونيكتيون` | `logentries.utils.PlainTextSocketAppender.open_connection` | دالة |
| `لوجينتريس_وتيلس_بلين_نص_سوكيت_ابيندير_ريوبين_كونيكتيون` | `logentries.utils.PlainTextSocketAppender.reopen_connection` | دالة |
| `لوجينتريس_وتيلس_بلين_نص_سوكيت_ابيندير_شغّل` | `logentries.utils.PlainTextSocketAppender.run` | دالة |
| `لوجينتريس_وتيلس_بلين_نص_سوكيت_ابيندير_يمبتي` | `logentries.utils.PlainTextSocketAppender.empty` | دالة |
| `لوجينتريس_وتيلس_دبج` | `logentries.utils.dbg` | دالة |
| `لوجينتريس_وتيلس_لوجينتريس_هاندلير` | `logentries.utils.LogentriesHandler` | دالة |
| `لوجينتريس_وتيلس_لوجينتريس_هاندلير_أغلق` | `logentries.utils.LogentriesHandler.close` | دالة |
| `لوجينتريس_وتيلس_لوجينتريس_هاندلير_فلوش` | `logentries.utils.LogentriesHandler.flush` | دالة |
| `لوجينتريس_وتيلس_لوجينتريس_هاندلير_يميت` | `logentries.utils.LogentriesHandler.emit` | دالة |
| `لوجينتريس_وتيلس_LE` | `logentries.utils.LE` | ثابت |
| `لوجينتريس_وتيلس_LE_API_افتراضي` | `logentries.utils.LE_API_DEFAULT` | ثابت |
| `لوجينتريس_وتيلس_LE_PORT_افتراضي` | `logentries.utils.LE_PORT_DEFAULT` | ثابت |
| `لوجينتريس_وتيلس_LE_TLS_PORT_افتراضي` | `logentries.utils.LE_TLS_PORT_DEFAULT` | ثابت |
| `لوجينتريس_وتيلس_LINE_SEP` | `logentries.utils.LINE_SEP` | ثابت |
| `لوجينتريس_وتيلس_MAX_DELAY` | `logentries.utils.MAX_DELAY` | ثابت |
| `لوجينتريس_وتيلس_MIN_DELAY` | `logentries.utils.MIN_DELAY` | ثابت |
| `لوجينتريس_وتيلس_QUEUE_SIZE` | `logentries.utils.QUEUE_SIZE` | ثابت |
| `لوجينتريس_وتيلس_فيرسيون` | `logentries.utils.VERSION` | ثابت |
| `لوجينتريس_وتيلس_ينفاليد_TOKEN` | `logentries.utils.INVALID_TOKEN` | ثابت |
