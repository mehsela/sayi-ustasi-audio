# Sayı Ustası — ses paketi v1
Android paket kimliği: `com.mehselam.sayustas`.

Üç özgün sentezlenmiş enstrümantal döngü ve 15 kısa efekt. Dış müzik/sample kullanılmadı. APK'ya gömülerek çevrimdışı oynatılması hedeflenir; bu depo çalışma zamanında bir ses sunucusu olarak kullanılmamalıdır.
- `music/menu_music.mp3`: menü, profil, lig, ödüller (30 sn, 96 BPM)
- `music/classic_music.mp3`: klasik oyun, günlük meydan okuma, bulmaca (40 sn, 72 BPM)
- `music/timed_music.mp3`: zamana karşı (32 sn, 120 BPM)
- `effects/`: olay eşlemeleri `audio_manifest.json` içinde.
- `generate_audio.py`: deterministik üretim kaynağı (Python, numpy, ffmpeg).
- `FLUTTERFLOW_PROMPT.md`: reklam, veri güvenliği, ses entegrasyonu ve kabul testleri.

Dosyalar 32 kHz; müzik stereo MP3 80 kbps, efektler mono PCM WAV 16 bit. Parça sınırları döngü için dairesel sentezlendi; seçilen mobil ses oynatıcıda MP3 gapless döngü ve cihaz uyumluluğunu test edin. Teknik codec doğrulaması yapıldı, telefonda dinleme/entegrasyon testi henüz yapılmadı.

Bu herkese açık depo uygulama sahibinin FlutterFlow entegrasyonu için hazırlanmıştır. Haricî üçüncü taraf lisanslı kayıt veya örnek kullanılmamıştır; açık kaynak lisans verilmemiştir. APK, erişim anahtarı, kullanıcı verisi ve reklam üretim kimlikleri depoya yüklenmemiştir.
