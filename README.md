# سایت آموزش تایپ ده‌انگشتی

آموزش مرحله‌به‌مرحله‌ی تایپ فارسی و انگلیسی (PWA). ساخت با Python، تست با Node.

## ساختار
- `src/lessons.json` درس‌ها · `src/articles.json` مقاله‌ها · `src/learn.template.html` اپ تمرین
- `src/site.css` ظاهر صفحه‌های معرفی · `src/static/` فونت، آیکن‌ها، manifest، og.png
- `build.py` ساخت سایت در `dist/` · `tests/` تست‌ها · `.github/workflows/ci.yml` تست و انتشار خودکار

## اجرای محلی
```
npm ci
npm test          # ساخت + همه‌ی تست‌ها
SITE_URL=http://localhost:8000 python3 build.py && cd dist && python3 -m http.server 8000
```

## گذاشتن روی GitHub
```
git init -b main
git add . && git commit -m "نسخه‌ی اولیه"
git remote add origin https://github.com/USER/REPO.git
git push -u origin main
```
سپس در مخزن: **Settings ← Pages ← Source: GitHub Actions**. با هر push روی `main` تست‌ها اجرا می‌شود و اگر موفق بود سایت منتشر می‌شود.
نتیجه‌ی تست‌ها در تب **Actions** دیده می‌شود. روی Pull Request فقط تست اجرا می‌شود.

آدرس سایت: `https://USER.github.io/REPO/` (اگر مخزن `USER.github.io` نام داشته باشد، آدرس ریشه است و باید `SITE_URL` را در ci.yml دستی بگذارید).

## افزودن محتوا
مقاله: یک آیتم به `src/articles.json`. درس: به `src/lessons.json` (قالب هر درس: `[مرحله، حروف فارسی، حروف انگلیسی، عنوان، راهنما، نوع، زبان‌اختصاصی]`). سپس `npm test`.

## نکته‌ها
- پیشرفت کاربران فقط در مرورگر خودشان ذخیره می‌شود.
- مجوز (LICENSE) هنوز انتخاب نشده؛ تا انتخاب نکنید، همه‌ی حقوق محفوظ است.

## انتشار روی GitHub Pages
**روش خودکار:** کل این پوشه (با `.github/workflows/pages.yml`) را در ریپازیتوری بگذارید و در Settings ← Pages، Source را روی «GitHub Actions» بگذارید. آدرس سایت خودکار ساخته می‌شود.
**روش ساده:** فقط محتوای پوشه‌ی `dist` را به ریشه‌ی ریپازیتوری آپلود کنید و Source را روی «Deploy from a branch» (main، پوشه‌ی root) بگذارید.
