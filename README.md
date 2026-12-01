# ✨ Novalyn

Python, Streamlit ve Google Gemini API kullanarak geliştirdiğim web tabanlı yapay zekâ sohbet botu.

## Neler Yapabiliyor?
- **Karakter Seçimi:** Sol menüden *Sabırlı Mentör*, *Esprili Kanka* ve *Disiplinli Hoca* modları arasında geçiş yapılabiliyor. Seçilen karaktere göre botun konuşma tarzı (`system_instruction`) değişiyor.
- **Konuşma Hafızası:** Sohbet boyunca yazılan önceki mesajları hatırlıyor (`st.session_state`). İstenildiğinde **Yeni sohbet** butonuyla geçmiş temizlenip sıfırdan başlanabiliyor.
- **Yedek Model Desteği:** Kullanılan Gemini modelinde yoğunluk veya hata olursa uygulama çökmüyor; otomatik olarak listedeki diğer modellere geçip cevap üretmeye devam ediyor.
- **API Anahtarı Gizliliği:** API anahtarı koda açık yazılmak yerine `.env` dosyasından okunuyor.

## Bilgisayarda Nasıl Çalıştırılır?

1. Proje klasörüne girin, sanal ortamı oluşturup aktif edin:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

2. Gerekli kütüphaneleri yükleyin:
   ```bash
   pip install -r requirements.txt
   ```

3. Proje klasöründe `.env` adında bir dosya oluşturup kendi Gemini API anahtarınızı içine yazın:
   ```env
   GEMINI_API_KEY=buraya_api_anahtarinizi_yazin
   ```

4. Uygulamayı başlatın:
   ```bash
   streamlit run app.py
   ```