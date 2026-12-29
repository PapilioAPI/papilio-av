<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="1120" alt="Papilio AV">
  </picture>
  <h1>Papilio AV</h1>
</div>

[English](README.md) · [راهنما](docs/README.md) · [معماری](ARCHITECTURE.md) · [مشارکت](CONTRIBUTING.md) · [امنیت](SECURITY.md) · [MIT](LICENSE)

خواندن مشخصات صوت و ویدیو، ویرایش و تبدیل با PyAV در همان پردازش.

کدک و کیفیت مقصد را تعیین کنید. تبدیل با PyAV انجام می‌شود و به پشتیبانی نسخهٔ نصب‌شده از کدک انتخابی نیاز دارد.

## نصب از کد محلی

پایتون >=3.11 · دستور را از ریشهٔ مخزن در یک محیط مجازی اجرا کنید.

```sh
python -m pip install "papilio-files @ git+https://github.com/PapilioAPI/papilio-files.git@main" .
```

وابستگی‌های خانواده از شاخهٔ اصلی دریافت می‌شوند. برای نصب تکرارپذیر، شناسهٔ کامیت را جایگزین `main` کنید.

## نمونه

```python
from papilio_av.video import H264

settings = H264(crf=21, preset="medium")
assert settings.crf == 21
```

## امکانات اختیاری

`sound`, `all`

نمونهٔ نصب

```sh
python -m pip install "papilio-files @ git+https://github.com/PapilioAPI/papilio-files.git@main" ".[sound]"
```

## بسته‌های مرتبط

[`papilio-files`](https://github.com/PapilioAPI/papilio-files) · [`papilio-image`](https://github.com/PapilioAPI/papilio-image) · [همهٔ بسته‌های Papilio](https://github.com/PapilioAPI/papilio/blob/main/README.fa.md#ابزارهای-اکوسیستم)

[راهنمای استفاده و تنظیمات](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-av/issues)
