# Expanded Experience — test sonuçları

- Chromium: 37 HTML sayfası, 99 viewport kontrolü; yatay taşma veya görünür kırık resim tespit edilmedi (harici görsel hata senaryosu).
- 1.317 yerel HTML bağlantı/kaynak kontrolü: eksik hedef yok.
- 0 yakalanan JavaScript çalışma zamanı hatası.
- Dört ana sayfada mobil menü, arşiv yılı/arama, üç demo penceresi, temiz sunum modu testleri geçti.
- 12 alt sayfada yıl/arama/sıfırlama filtreleri geçti (4× konuşmacı/program/video).
- Test yöntemi: HTML/CSS/JS doğrudan Chromium içine yüklendi. URL navigasyonu ortamda engellendi; harici görsel hatası simüle edildi. Bu test canlı Pages erişimini, gerçek fotoğraf yüklenmesini, tüm erişilebilirlik kriterlerini, Safari/fiziksel cihazları veya Lighthouse değerlerini doğrulamaz.
- Ham kayıt: TEST-RESULTS.json. Çalıştırma: python tools/test_frontend.py.
