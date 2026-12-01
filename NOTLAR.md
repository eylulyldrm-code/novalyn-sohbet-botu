# Proje Geliştirme Notları - Novalyn

## Neler Öğrendim?
- API anahtarını koda yazmak yerine ".env" dosyasında saklamayı ve ".gitignore" ile gizlemeyi öğrendim.
- system_instruction kısmına yazdığım talimatlarla bota rol verebildiğimi ve karaktere göre konuşma tarzının değiştiğini öğrendim.
- Streamlit'te her işlem yapıldığında kodun en baştan çalıştığını, bu yüzden mesajların sıfırlanmaması için st.session_state kodunu kullanmayı öğrendim.
- st.sidebar ile sol gizlenebilir menü oluşturmayı, st.chat_message ile sohbet baloncuklarına özel avatarlar eklemeyi ve st.spinner ile bekleme göstergesi koymayı öğrendim.

## Nerede Takıldım?
- Tek bir Gemini modeli kullandığımda sunucuda yoğunluk olduğu için bot hata verip duruyordu.
- Cevap gelip gelmediğini kontrol eden cevap_geldi = True satırını yanlışlıkla break komutunun altına yazdığım için kod o satırı atlıyordu ve gelen cevap ekrandan geri siliniyordu.

## Nasıl Çözdüm?
- Tek model yerine birden fazla modelden oluşan yedek bi liste yaptım ve "try-except" döngüsü kurdum. Böylece bir model yğunluk hatası verdiğinde uygulama çökmeden otomatik olarak sıradaki modele geçebildi.
- Kodun akışını sırayla kontrol edip "cevap_geldi = True" satırını break komutunun üstüne aldım ve gelen cevap ekrandan silinmedi.