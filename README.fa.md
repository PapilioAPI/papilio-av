<div align="center" dir="rtl">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio AV">
  </picture>
  <h1>Papilio AV</h1>
  <p dir="ltr">
    <a href="https://github.com/PapilioAPI/papilio-av/blob/main/CHANGELOG.md"><img alt="Repository version 0.1.0" src="https://img.shields.io/badge/version-0.1.0-2458B8"></a>
    <a href="https://pypi.org/project/papilio-av/"><img alt="PyPI" src="https://img.shields.io/pypi/v/papilio-av?color=2458B8"></a>
    <a href="https://t.me/papilio_framework"><img alt="Papilio Telegram channel" src="https://img.shields.io/badge/Telegram-Papilio-26A5E4?logo=telegram&amp;logoColor=white"></a>
    <a href="https://pypi.org/project/papilio-av/"><img alt="Python 3.11+" src="https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&amp;logoColor=white"></a>
    <a href="https://github.com/PapilioAPI/papilio-av/blob/main/LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-7C3AED"></a>
  </p>
  <p>
    <a href="https://github.com/PapilioAPI/papilio-av/tree/main/docs">مستندات</a> ·
    <a href="https://github.com/PapilioAPI/papilio-av/releases">انتشارها</a> ·
    <a href="https://github.com/PapilioAPI/papilio-av/blob/main/CHANGELOG.md">تغییرات</a> ·
    <a href="https://github.com/PapilioAPI/papilio-av/blob/main/CONTRIBUTING.md">مشارکت</a> ·
    <a href="https://github.com/PapilioAPI/papilio-av/issues">گزارش مشکل</a> ·
    <a href="https://github.com/PapilioAPI/papilio-av/blob/main/README.md">English</a>
  </p>
</div>

<div dir="rtl">

خواندن مشخصات صوت و ویدیو، ویرایش و تبدیل با PyAV در همان پردازش.

کدک و کیفیت مقصد را تعیین کنید. تبدیل با PyAV انجام می‌شود و به پشتیبانی نسخهٔ نصب‌شده از کدک انتخابی نیاز دارد.

## نصب

<div dir="ltr">

```sh
python -m pip install papilio-av
```

</div>

## نمونهٔ استفاده

برای ساخت یک کلیپ کوتاه با H.264 مقدار CRF را انتخاب کنید. کاهش آن جزئیات و حجم فایل را بیشتر می‌کند. preset سرعت پردازش را تعیین می‌کند.

<div dir="ltr">

```python
from papilio_av.video import H264

settings = H264(crf=21, preset="medium")
assert settings.crf == 21
```

</div>

## امکانات اختیاری

`sound`, `all`

<div dir="ltr">

```sh
python -m pip install "papilio-av[sound]"
```

</div>

## راهنماهای کاربردی

- [Papilio AV](https://github.com/PapilioAPI/papilio-av/blob/main/docs/processing.md)
- [Media quality](https://github.com/PapilioAPI/papilio-av/blob/main/docs/quality.md)

## بسته‌های مرتبط

[`papilio-files`](https://github.com/PapilioAPI/papilio-files) · [`papilio-image`](https://github.com/PapilioAPI/papilio-image) · [همهٔ بسته‌های Papilio](https://github.com/PapilioAPI/papilio/blob/main/README.fa.md#ابزارهای-اکوسیستم)

## مجوز

کد این پروژه با [مجوز MIT](https://github.com/PapilioAPI/papilio-av/blob/main/LICENSE) منتشر می‌شود.

---

[معماری](https://github.com/PapilioAPI/papilio-av/blob/main/ARCHITECTURE.md) · [مشارکت](https://github.com/PapilioAPI/papilio-av/blob/main/CONTRIBUTING.md) · [امنیت](https://github.com/PapilioAPI/papilio-av/blob/main/SECURITY.md)

</div>
