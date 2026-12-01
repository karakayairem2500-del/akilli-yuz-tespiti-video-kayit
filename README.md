# Akıllı Yüz Tespiti ve Bölge Bazlı Otomatik Video Kayıt Sistemi

Python, OpenCV ve Dlib kullanılarak gerçek zamanlı yüz tespiti yapan; kullanıcının yüzü ekranın merkezindeki hedef alana (ROI) girdiğinde video kaydını otomatik başlatan, alandan çıktığında kaydı durduran bilgisayarlı görü uygulaması.

## Özellikler
- Dlib HOG tabanlı gerçek zamanlı yüz algılama
- Hedef bölge (ROI) merkez kontrolü ile otomatik video kayıt tetikleme
- Kamera ekranında anlık durum göstergesi (`KAYIT AKTIF`)

## Kullanılan Teknolojiler
- **Dil:** Python 3
- **Kütüphaneler:** OpenCV, Dlib, NumPy

## Kurulum ve Çalıştırma
```bash
git clone [https://github.com/karakayairem2500-del/akilli-yuz-tespiti-video-kayit.git](https://github.com/karakayairem2500-del/akilli-yuz-tespiti-video-kayit.git)
cd akilli-yuz-tespiti-video-kayit
pip install -r requirements.txt
python yuz_bolge_kaydedici.py
