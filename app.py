import streamlit as st
st.set_page_config(page_title="Novalyn", page_icon="✨")
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()

BOT_ADI = "Novalyn"
MODELLER = [
    "gemini-3.5-flash-lite",
    "gemini-3.1-flash-lite",
    "gemini-3.6-flash",
    "gemini-4-argon",
    "gemini-3.7-flash",
    "gemini-3.8-flash",
    "gemini-4-hydrogen"
]
KARAKTERLER = {
    "Sabırlı Mentör": f"Senin adın {BOT_ADI}. Sabırlı ve teşvik edici bir asistansın. Konuları adım adım açıklarsın.",
    "Esprili Kanka": f"Senin adın {BOT_ADI}. Enerjik, esprili ve samimi bir çalışmma arkadaşısın.",
    "Disiplinli Hoca": f"Senin adın {BOT_ADI}. Cİddi, net ve kuralcı bir hocasın. Kısa ve öz cevap verirsin."
}

st.title(f"✨{BOT_ADI}")

if "mesajlar" not in st.session_state:
    st.session_state.mesajlar =[]

with st.sidebar:
     if st.button("➕ Yeni sohbet", use_container_width=True):
          st.session_state.mesajlar = []
          st.rerun()
     st. header("Ayarlar")
     secilen_karakter = st.selectbox("Karakter Seç:", list(KARAKTERLER.keys()))

for mesaj in st.session_state.mesajlar:
    avatar_ikonu = "✨" if mesaj["rol"] == "model" else "☄️"
    with st.chat_message(mesaj["rol"], avatar=avatar_ikonu):
            st.markdown(mesaj["icerik"])

kullanici_mesaji = st.chat_input(f"{BOT_ADI}'e bir şeyler yaz...")

if kullanici_mesaji:
    st.session_state.mesajlar.append({"rol": "user", "icerik": kullanici_mesaji})
    with st.chat_message("user", avatar="☄️"):
        st.markdown(kullanici_mesaji)

    gecmis =[]
    for m in st.session_state.mesajlar:
        gecmis.append(types.Content(role=m["rol"], parts=[types.Part.from_text(text=m["icerik"])]))

    with st.spinner(f"{BOT_ADI} yazıyor..."):
         cevap_geldi = False
         for model_adi in MODELLER:
            try:
                cevap = client.models.generate_content(
                     model=model_adi,
                     contents=gecmis,
                     config=types.GenerateContentConfig(
                          system_instruction=KARAKTERLER[secilen_karakter]
                     )
                )
                st.session_state.mesajlar.append({"rol": "model", "icerik": cevap.text})
                with st.chat_message("model", avatar="✨"):
                    st.markdown(cevap.text)
                cevap_geldi = True
                break
            except Exception:
                 continue
            
         if not cevap_geldi:
              st.session_state.mesajlar.pop()
              st.warning("Şu an tüm modeller yoğun, birkaç saniye sonra tekrar deneyiniz.")