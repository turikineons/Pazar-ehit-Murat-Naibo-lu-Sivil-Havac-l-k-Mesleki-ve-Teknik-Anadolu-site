# Pazar Şehit Murat Naiboğlu Sivil Havacılık MTAL — Türk İHA'ları

Okulumuz için hazırlanan eğitim amaçlı, ticari olmayan web sitesi.

## Yerel çalıştırma

```bash
python build.py
python -m http.server 5173 --bind 127.0.0.1 --directory public
```

Ardından http://127.0.0.1:5173 adresini açın.

## GitHub Pages ile yayınlama

1. GitHub'da yeni bir depo oluşturun (örn. `pazar-iha`).
2. Bu klasörü depoya gönderin:
   ```bash
   git init
   git add .
   git commit -m "İlk sürüm"
   git branch -M main
   git remote add origin https://github.com/KULLANICI_ADINIZ/pazar-iha.git
   git push -u origin main
   ```
3. Depo ayarlarında **Settings → Pages → Build and deployment → Source** seçeneğini **GitHub Actions** olarak değiştirin.
4. Birkaç dakika sonra site `https://KULLANICI_ADINIZ.github.io/pazar-iha/` adresinde yayında olur.

> Not: Site alt yolda (`/pazar-iha/`) açılacağı için görsel ve bağlantılar göreli (`assets/...`, `img/...`) yollarla yazıldığından sorunsuz çalışır.

İçerik güncellemek için `build.py` içindeki veriyi düzenleyip yeniden `python build.py` çalıştırın ve commit/push yapın.
