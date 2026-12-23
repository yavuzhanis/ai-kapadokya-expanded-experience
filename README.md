# AI Kapadokya — Expanded Experience (1.0)

Kapadokya Üniversitesi için dört statik frontend alternatifi, 32 alt sayfa ve seçim merkezi (37 HTML dosyası). PHP/Node.js kurulumu gerektirmez.

## Başlatma

ZIP içeriğini bir dizine çıkartın. `python3 -m http.server 8080` komutunu bu dizinde çalıştırın ve `http://localhost:8080/` adresini açın. GitHub Pages için tüm dosyaları repository köküne yükleyin; Settings → Pages → Deploy from a branch → main → / (root). `.nojekyll` dahildir. Tasarım seçimi `index.html` üzerinden yapılır. Temiz görünüm düğmesi komite çubuğunu saklar; sağ alt köşeden geri açılır.

## İçerik ve dosya yapısı

- `01.html` Horizon, `02.html` Agora, `03.html` Nexus, `04.html` Manifesto.
- Her konsept: `-kurumsal`, `-program`, `-konusmacilar`, `-yarismalar`, `-haberler`, `-medya`, `-arsiv`, `-ziyaret` HTML sayfaları.
- `assets/site.css` ve `assets/site.js`: temel tasarım sistemi ve mevcut arayüz etkileşimleri.
- `assets/expanded.css` ve `assets/expanded.js`: yoğunluk, yeni içerik bileşenleri, filtreleme, görsel fallback ve temiz görünüm.
- `previews/`: tarayıcıda üretilen ön izlemeler (harici görsellerin yüklenemediği durum).

İçerik kaynağı: kullanıcının gönderdiği PHP arşivindeki `database/database.sqlite`, yalnızca `published=1` olan kamuya açık etkinlik içeriklerinden seçilen alanlar. 134 konuşmacı kaydı (2024: 50, 2025: 39, 2026: 45), 41 oturum, 17 video, 3 yarışma, 3 haber, 5 galeri, 7 paydaş ve 18 düzenleme kurulu ismi. Konuşmacı sayısı benzersiz kişi sayısı değildir. 2026 yarışma/paydaş listeleri geçmiş döneme aittir. 2027 tarihleri ve başvuruları teyit edilmemiştir; eski başvuru bağlantıları aktif kayıt olarak kullanılmaz.

## Görseller ve logo

Orijinal AI Kapadokya etkinlik logosu yerel dosyadır. Resmî KÜN logosu harici kaynaktan yüklenir; ortamın ağ kısıtlaması nedeniyle yerel dosya alınamadı. `python3 tools/install_logo.py` veya `python3 tools/install_logo.py /onayli/logo.png` ile yerelleştirilebilir. Konuşmacı ve arşiv görselleri yalnızca izin verilen resmî alan adlarından bağlanır; yüklenemeyen görselde isim baş harfleri veya arşiv etiketi gösterilir. Konsept görselleri gerçek etkinlik fotoğrafı değildir. Harici fotoğraf doğruluğu, erişim ve kullanım hakları komite öncesi kontrol edilmelidir.

## Test / güvenlik

`tools/test_frontend.py` için Python, Playwright, BeautifulSoup, Pillow ve Chromium gerekir. İsteğe bağlı `CHROMIUM_PATH` ile tarayıcı yolu tanımlanır. Test ortamında doğrudan URL navigasyonu engellendiği için kaynaklar inline yüklenir ve harici görsel hatası simüle edilir. Canlı kayıt, yapay zekâ, Smart Pass ve Networking servisleri bağlı değildir. Gerçek kullanıcı verisi toplanmaz. Mevcut PHP ve DB değişmedi. Yayın öncesi Safari, fiziksel cihaz, erişilebilirlik, harici kaynak ve Pages testi gerekir. Komite tasarımlarında noindex,nofollow korunmuştur.

Geri alma: bu paketi ayrı repo/branch üzerinde tutun; önceki Committee Edition ZIP'ini saklayın. Canlı PHP sistemine kopyalamayın.
