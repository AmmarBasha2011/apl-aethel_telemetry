# مكتبة aethel_telemetry للغة APL

مكتبة aethel للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `aethel`.

## التثبيت

```
عمار مكتبة تحميل aethel_telemetry
```

أو من داخل مشروعك:

```apl
استورد aethel
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `aethel`، فلازم تكون متسطبة:

```
pip install aethel-telemetry
```

## الكلمات اللي بتضيفها

**24 عنصراً عربياً** (الدوال: 20، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ايثيل_تراك_تراسيد` | `aethel.trace.traced` | دالة |
| `ايثيل_تراك_تراك_كونتيكست` | `aethel.trace.TraceContext` | دالة |
| `ايثيل_تراك_جينيرات_يد` | `aethel.trace.generate_id` | دالة |
| `ايثيل_تراك_كورينت_تراك_يد` | `aethel.trace.current_trace_id` | دالة |
| `ايثيل_تراك_كورينت_سبان_يد` | `aethel.trace.current_span_id` | دالة |
| `ايثيل_تسجيل_ستروكتوريد_لوجير` | `aethel.logging.StructuredLogger` | دالة |
| `ايثيل_تسجيل_ستروكتوريد_لوجير_خطأ` | `aethel.logging.StructuredLogger.error` | دالة |
| `ايثيل_تسجيل_ستروكتوريد_لوجير_ديبوج` | `aethel.logging.StructuredLogger.debug` | دالة |
| `ايثيل_تسجيل_ستروكتوريد_لوجير_معلومات` | `aethel.logging.StructuredLogger.info` | دالة |
| `ايثيل_تسجيل_ستروكتوريد_لوجير_وارن` | `aethel.logging.StructuredLogger.warn` | دالة |
| `ايثيل_تسجيل_سجل_ليفيل` | `aethel.logging.LogLevel` | دالة |
| `ايثيل_كلي_مين` | `aethel.cli.main` | دالة |
| `ايثيل_ميتريكس_جاوج` | `aethel.metrics.Gauge` | دالة |
| `ايثيل_ميتريكس_جاوج_ضبط` | `aethel.metrics.Gauge.set` | دالة |
| `ايثيل_ميتريكس_كاونتير` | `aethel.metrics.Counter` | دالة |
| `ايثيل_ميتريكس_كاونتير_ينك` | `aethel.metrics.Counter.inc` | دالة |
| `ايثيل_ميتريكس_ميتريكس_ريجيستري` | `aethel.metrics.MetricsRegistry` | دالة |
| `ايثيل_ميتريكس_ميتريكس_ريجيستري_جاوج` | `aethel.metrics.MetricsRegistry.gauge` | دالة |
| `ايثيل_ميتريكس_ميتريكس_ريجيستري_سنابشوت` | `aethel.metrics.MetricsRegistry.snapshot` | دالة |
| `ايثيل_ميتريكس_ميتريكس_ريجيستري_كاونتير` | `aethel.metrics.MetricsRegistry.counter` | دالة |
| `ايثيل_تسجيل_سجل_ليفيل_DEBUG` | `aethel.logging.LogLevel.DEBUG` | ثابت |
| `ايثيل_تسجيل_سجل_ليفيل_ERROR` | `aethel.logging.LogLevel.ERROR` | ثابت |
| `ايثيل_تسجيل_سجل_ليفيل_INFO` | `aethel.logging.LogLevel.INFO` | ثابت |
| `ايثيل_تسجيل_سجل_ليفيل_WARN` | `aethel.logging.LogLevel.WARN` | ثابت |
