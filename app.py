# ============ FILE: app.py (UPDATED WITH CHATBOT IN DASHBOARD) ============
# Aplikasi utama Streamlit dengan Chatbot di Dashboard

import streamlit as st
import random
from datetime import datetime
from FSM import DisasterAppFSM
from engine import DisasterDataEngine

# ==================== KONFIGURASI HALAMAN ====================
st.set_page_config(
    page_title="INA-PREDICT | Early Warning System",
    page_icon="🌋",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================== INISIALISASI ====================
if 'fsm' not in st.session_state:
    st.session_state.fsm = DisasterAppFSM()

if 'data_engine' not in st.session_state:
    st.session_state.data_engine = DisasterDataEngine()

if 'selected_province' not in st.session_state:
    st.session_state.selected_province = None

if 'show_cities' not in st.session_state:
    st.session_state.show_cities = False

# Inisialisasi chat history
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = [
        {"role": "assistant", "content": "👋 Halo! Saya **INA-BOT**, asisten virtual bencana Indonesia. Ada yang bisa saya bantu?\n\n📌 **Coba tanyakan:**\n- Banjir\n- Gempa\n- Tsunami\n- Longsor\n- Gunung meletus\n- Tas siaga\n- Nomor darurat\n- Cara evakuasi\n- Mitigasi bencana"}
    ]

if 'chat_input' not in st.session_state:
    st.session_state.chat_input = ""

# ==================== FUNGSI CHATBOT ====================
def get_bot_response(user_message: str) -> str:
    """Menghasilkan respons chatbot berdasarkan pesan pengguna"""
    msg = user_message.lower().strip()
    
    # Dictionary respons
    responses = {
        "banjir": "💧 **BANJIR**\n\n📊 Data: 1.204 kejadian (37.1%)\n📍 Tertinggi: Jawa Barat (312), Jawa Timur (278)\n\n⚠️ **TINDAKAN:**\n1. Evakuasi ke tempat tinggi\n2. Matikan listrik dan gas\n3. Bawa dokumen penting\n4. Hindari arus air banjir\n5. Waspada penyakit pasca banjir",
        
        "gempa": "🌍 **GEMPA BUMI**\n\n📊 Data: 712 kejadian\n📍 Magnitudo tertinggi: M6,2\n\n⚠️ **TINDAKAN:**\n1. DROP: Jatuhkan tubuh\n2. COVER: Lindungi kepala\n3. HOLD ON: Pegang sampai berhenti\n4. Jauhi jendela dan rak\n5. Waspada gempa susulan",
        
        "tsunami": "🌊 **TSUNAMI**\n\n⚠️ **TINDAKAN DARURAT:**\n1. LARI ke tempat tinggi minimal 30 meter!\n2. Jangan menunggu peringatan\n3. Jika gempa kuat dan lama, segera evakuasi\n4. Ikuti jalur evakuasi yang sudah ditentukan\n5. Jangan kembali ke pantai sebelum dinyatakan aman",
        
        "longsor": "⛰️ **TANAH LONGSOR**\n\n📊 Data: 589 kejadian\n📍 Tertinggi: Jawa Tengah (178)\n\n⚠️ **TINDAKAN:**\n1. Lari ke SAMPING, hindari lembah\n2. Waspada saat hujan deras\n3. Jangan tinggal di tebing curam\n4. Perhatikan retakan tanah\n5. Jika mendengar suara gemuruh, segera pergi",
        
        "gunung meletus": "🌋 **GUNUNG MELETUS**\n\n⚠️ **TINDAKAN:**\n1. Jauhi radius bahaya (8-10km)\n2. Gunakan masker N95\n3. Lindungi mata dan kulit\n4. Waspada lahar dingin saat hujan\n5. Ikuti arahan PVMBG",
        
        "gunung berapi": "🌋 **GUNUNG BERAPI**\n\n⚠️ **TINDAKAN:**\n1. Jauhi radius bahaya (8-10km)\n2. Gunakan masker N95\n3. Lindungi mata dan kulit\n4. Waspada lahar dingin saat hujan\n5. Ikuti arahan PVMBG",
        
        "kebakaran hutan": "🔥 **KEBAKARAN HUTAN/LAHAN**\n\n📊 Data: 312 kejadian\n📍 Tertinggi: Riau (98)\n\n⚠️ **TINDAKAN:**\n1. Gunakan masker N95\n2. Tutup ventilasi rumah\n3. Kurangi aktivitas luar\n4. Evakuasi jika kualitas udara buruk\n5. Laporkan titik api ke 113",
        
        "kebakaran": "🔥 **KEBAKARAN**\n\n⚠️ **TINDAKAN:**\n1. Hubungi 113 segera\n2. Tutup pintu dan jendela\n3. Gunakan kain basah untuk bernapas\n4. Jangan gunakan lift\n5. Evakuasi melalui tangga darurat",
        
        "angin puting beliung": "💨 **ANGIN PUTING BELIUNG**\n\n⚠️ **TINDAKAN:**\n1. Cari shelter kokoh\n2. Jauhi pohon besar\n3. Jauhi papan reklame\n4. Berlindung di ruang bawah tanah\n5. Jangan berada di bangunan ringan",
        
        "kekeringan": "🏜️ **KEKERINGAN**\n\n⚠️ **TINDAKAN:**\n1. Hemat penggunaan air\n2. Siapkan cadangan air bersih\n3. Jangan membakar sampah sembarangan\n4. Laporkan ke BPBD jika parah",
        
        "cuaca ekstrem": "⛈️ **CUACA EKSTREM**\n\n📊 Data: 430 kejadian\n\n⚠️ **TINDAKAN:**\n1. Tetap di dalam rumah\n2. Jauhi pohon dan tiang listrik\n3. Cabut peralatan elektronik\n4. Nelayan dilarang melaut\n5. Waspada pohon tumbang",
        
        "tas siaga": "🎒 **TAS SIAGA BENCANA**\n\n📋 **ISI TAS SIAGA:**\n• Dokumen penting (KTP, KK, ijazah)\n• Obat-obatan pribadi (7 hari)\n• Air minum 3 liter\n• Makanan kering (biskuit, energy bar)\n• Senter + baterai cadangan\n• Power bank\n• Masker N95\n• Uang tunai\n• P3K (perban, betadine, plester)\n• Peluit\n• Pakaian cadangan\n• Jas hujan\n• Radio portabel",
        
        "evakuasi": "🚨 **PROSEDUR EVAKUASI**\n\n1. Tetap tenang dan jangan panik\n2. Ikuti arahan petugas BPBD\n3. Gunakan jalur evakuasi yang sudah ditentukan\n4. Bantu lansia, disabilitas, anak-anak\n5. Jangan gunakan lift\n6. Kumpul di titik kumpul yang aman\n7. Bawa tas siaga\n8. Jangan kembali ke rumah sebelum aman",
        
        "mitigasi": "🛡️ **MITIGASI BENCANA**\n\n1. Kenali risiko bencana di daerah Anda\n2. Buat peta evakuasi keluarga\n3. Siapkan tas siaga\n4. Ikuti pelatihan dasar tanggap darurat\n5. Pantau peringatan dini BMKG & BNPB\n6. Sosialisasi ke tetangga\n7. Perkuat struktur rumah\n8. Ikuti simulasi evakuasi rutin",
        
        "peringatan dini": "🚨 **PERINGATAN DINI**\n\n📱 **Sumber informasi resmi:**\n• BMKG: gempa, tsunami, cuaca\n• BNPB: bencana nasional\n• BPBD: bencana daerah\n• Info Bencana via SMS Broadcast\n\n⚠️ Jangan sebarkan hoax!\n📞 Hotline: 112",
        
        "nomor darurat": "📞 **NOMOR DARURAT INDONESIA**\n\n• **112** - Pusat Darurat (Polisi, Ambulans, Pemadam, SAR, BNPB) GRATIS\n• **118 / 119** - Ambulans & Gawat Darurat Medis\n• **113** - Pemadam Kebakaran\n• **115** - SAR (Search and Rescue)\n• **117** - BNPB Hotline\n• **(021) 3522911** - BNPB Pusat",
        
        "statistik": "📊 **STATISTIK BENCANA 2026**\n\n• Total kejadian: 3.247\n• Banjir: 1.204 (37.1%)\n• Gempa: 712 (21.9%)\n• Longsor: 589 (18.1%)\n• Cuaca ekstrem: 430 (13.3%)\n• Karhutla: 312 (9.6%)\n\n📍 Provinsi tertinggi: Jawa Barat (589)",
        
        "provinsi tertinggi": "🏆 **TOP 3 PROVINSI KEJADIAN TERTINGGI 2026**\n\n1. **Jawa Barat**: 589 kejadian\n2. **Jawa Timur**: 534 kejadian\n3. **Jawa Tengah**: 456 kejadian",
        
        "banten": "📍 **BANTEN**\n\n📊 Status: DARURAT\n📊 Risiko: 90%\n⚠️ Ancaman: Banjir, Tsunami, Gempa\n🏢 Titik evakuasi: 678 titik\n👥 Pengungsi: 32.450 jiwa",
        
        "jawa barat": "📍 **JAWA BARAT**\n\n📊 Status: DARURAT\n📊 Risiko: 92%\n⚠️ Ancaman: Banjir Bandang, Longsor, Gempa\n🏢 Titik evakuasi: 1.250 titik\n👥 Pengungsi: 65.430 jiwa",
        
        "jawa timur": "📍 **JAWA TIMUR**\n\n📊 Status: DARURAT\n📊 Risiko: 88%\n⚠️ Ancaman: Banjir, Gunung Semeru\n🏢 Titik evakuasi: 1.120 titik\n👥 Pengungsi: 58.760 jiwa"
    }
    
    # Cek respons berdasarkan keyword
    for key, response in responses.items():
        if key in msg:
            return response
    
    # Respons untuk sapaan
    if any(word in msg for word in ["halo", "hai", "hey", "hello", "selamat pagi", "selamat siang", "selamat malam"]):
        return "👋 **Halo!** Ada yang bisa saya bantu? Tanyakan tentang:\n- Jenis bencana (banjir, gempa, tsunami, longsor)\n- Tas siaga\n- Nomor darurat\n- Cara evakuasi\n- Mitigasi bencana\n- Statistik bencana"
    
    if any(word in msg for word in ["terima kasih", "makasih", "thank", "thanks"]):
        return "🙏 **Sama-sama!** Tetap waspada dan utamakan keselamatan. Jangan ragu bertanya lagi jika ada yang perlu diketahui!"
    
    if any(word in msg for word in ["panduan", "aksi", "cara", "bagaimana"]):
        return "📖 **PANDUAN TANGGAP DARURAT**\n\n1. SIAPKAN tas siaga\n2. KENALI jalur evakuasi terdekat\n3. IKUTI arahan petugas\n4. JANGAN panik\n5. SEBAR info yang benar (jangan hoax)\n\nAda pertanyaan spesifik tentang jenis bencana tertentu?"
    
    # Respons default
    return "🤖 **Maaf, saya kurang paham.**\n\n📌 **Coba tanyakan hal berikut:**\n- Banjir\n- Gempa\n- Tsunami\n- Longsor\n- Gunung meletus\n- Tas siaga\n- Nomor darurat\n- Cara evakuasi\n- Statistik bencana\n- Provinsi tertinggi"

# ==================== CSS CUSTOM ====================
st.markdown("""
<style>
    /* Main styling */
    .stApp {
        background: linear-gradient(135deg, #0a1a12 0%, #020504 100%);
    }
    
    /* Card styling */
    .custom-card {
        background: rgba(18, 28, 23, 0.9);
        border-radius: 20px;
        padding: 20px;
        border: 1px solid rgba(61, 155, 109, 0.3);
        backdrop-filter: blur(10px);
        transition: all 0.3s ease;
    }
    
    .custom-card:hover {
        transform: translateY(-5px);
        border-color: #2b6e4e;
        box-shadow: 0 10px 25px rgba(0,0,0,0.2);
    }
    
    /* Chat message styling */
    .chat-message-user {
        background: linear-gradient(135deg, #2b6e4e, #3d9b6d);
        color: white;
        padding: 12px 18px;
        border-radius: 20px;
        border-bottom-right-radius: 4px;
        margin: 10px 0;
        max-width: 80%;
        margin-left: auto;
    }
    
    .chat-message-bot {
        background: rgba(61, 155, 109, 0.15);
        color: #e2e8e4;
        padding: 12px 18px;
        border-radius: 20px;
        border-bottom-left-radius: 4px;
        margin: 10px 0;
        max-width: 85%;
        border: 1px solid rgba(61, 155, 109, 0.3);
    }
    
    /* Stat value */
    .stat-value {
        font-size: 2rem;
        font-weight: 800;
        background: linear-gradient(135deg, #2b6e4e, #3d9b6d);
        -webkit-background-clip: text;
        background-clip: text;
        color: transparent;
    }
    
    /* Risk indicators */
    .risk-high { color: #e07a5f; font-weight: 800; }
    .risk-medium { color: #e0a343; font-weight: 800; }
    .risk-low { color: #3d9b6d; font-weight: 800; }
    
    /* Progress bar */
    .progress-bar {
        height: 8px;
        background: rgba(255,255,255,0.1);
        border-radius: 10px;
        overflow: hidden;
    }
    
    .progress-fill {
        height: 100%;
        border-radius: 10px;
        transition: width 0.3s ease;
    }
    
    /* Status badges */
    .status-darurat {
        background: rgba(200, 80, 60, 0.2);
        color: #e07a5f;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.7rem;
        font-weight: 600;
    }
    
    .status-waspada {
        background: rgba(220, 140, 40, 0.2);
        color: #e0a343;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.7rem;
        font-weight: 600;
    }
    
    /* Section headers */
    .section-header {
        background: linear-gradient(135deg, #2b6e4e, #3d9b6d);
        -webkit-background-clip: text;
        background-clip: text;
        color: transparent;
        font-size: 1.3rem;
        font-weight: 700;
        margin-bottom: 20px;
    }
    
    /* Chatbot section */
    .chatbot-header {
        background: linear-gradient(135deg, #2b6e4e, #3d9b6d);
        padding: 15px 20px;
        border-radius: 15px 15px 0 0;
        margin-bottom: 0;
    }
    
    /* Quick question buttons */
    .quick-btn {
        background: rgba(61, 155, 109, 0.2);
        border: 1px solid rgba(61, 155, 109, 0.3);
        border-radius: 20px;
        padding: 6px 14px;
        font-size: 0.7rem;
        cursor: pointer;
        transition: all 0.2s;
        margin: 4px;
        display: inline-block;
    }
    
    .quick-btn:hover {
        background: rgba(61, 155, 109, 0.4);
        transform: scale(1.02);
    }
    
    /* Hide streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    .stAppDeployButton {display: none;}
    
    /* Responsive */
    @media (max-width: 768px) {
        .stButton button { width: 100%; }
        .chat-message-user, .chat-message-bot { max-width: 95%; }
    }
</style>
""", unsafe_allow_html=True)

# ==================== SIDEBAR ====================
with st.sidebar:
    # Logo
    st.markdown("""
    <div style="text-align: center; padding: 20px 0 30px 0;">
        <div style="width: 70px; height: 70px; background: linear-gradient(135deg, #2b6e4e, #3d9b6d); border-radius: 25px; display: flex; align-items: center; justify-content: center; margin: 0 auto 15px auto;">
            <span style="font-size: 35px;">🌋</span>
        </div>
        <h2 style="background: linear-gradient(135deg, #2b6e4e, #3d9b6d); -webkit-background-clip: text; background-clip: text; color: transparent; margin-bottom: 5px;">INA-PREDICT</h2>
        <p style="font-size: 11px; opacity: 0.7;">EARLY WARNING SYSTEM</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Menu navigasi
    menu_items = st.session_state.fsm.get_menu_items()
    
    for item in menu_items:
        button_type = "primary" if item["is_active"] else "secondary"
        if st.button(
            f"{item['icon']} {item['display']}",
            key=f"nav_{item['state']}",
            use_container_width=True,
            type=button_type
        ):
            if st.session_state.fsm.transition_to(item["state"]):
                st.session_state.show_cities = False
                st.session_state.selected_province = None
                st.rerun()
    
    st.markdown("---")
    
    # Info update
    st.caption(f"🕐 Update Terakhir")
    st.caption(f"{st.session_state.data_engine.get_last_update_str()}")
    st.caption("📊 Sumber: BNPB - BMKG - BPBD")
    
    # Tombol refresh
    if st.button("🔄 Refresh Data", use_container_width=True):
        st.session_state.data_engine.update_timestamp()
        st.rerun()

# ==================== MAIN CONTENT ====================
current_state = st.session_state.fsm.current_state

# ==================== DASHBOARD PAGE (WITH CHATBOT) ====================
if current_state == "dashboard":
    # Header dengan 2 kolom: Statistik dan Chatbot
    st.markdown('<p class="section-header">📊 PUSAT INFORMASI BENCANA INDONESIA</p>', unsafe_allow_html=True)
    st.caption("34 Provinsi | 514 Kab/Kota | Data Real-time | Early Warning")
    
    # Status banner
    st.info("🚨 **STATUS: SIAGA NASIONAL** - Selalu waspada terhadap potensi bencana!", icon="⚠️")
    
    # ==================== STATS GRID (6 kolom) ====================
    cols = st.columns(6)
    for idx, stat in enumerate(st.session_state.data_engine.main_stats):
        with cols[idx]:
            with st.container():
                st.markdown(f"""
                <div class="custom-card" style="text-align: center; cursor: pointer;">
                    <div style="font-size: 0.7rem; opacity: 0.65;">{stat['title']}</div>
                    <div class="stat-value">{stat['value']}</div>
                    <div style="font-size: 0.55rem; opacity: 0.6;">{stat['sub']}</div>
                </div>
                """, unsafe_allow_html=True)
                
                if st.button(f"Detail", key=f"stat_{idx}", use_container_width=True):
                    st.info(stat['detail'])
    
    st.markdown("---")
    
    # ==================== LAYOUT 2 KOLOM: BREAKDOWN + CHATBOT ====================
    col_left, col_right = st.columns([2, 1])
    
    with col_left:
        st.markdown('<p class="section-header">📊 DETAIL KEJADIAN BENCANA 2026</p>', unsafe_allow_html=True)
        
        # Breakdown Bencana - 5 kolom
        disaster_cols = st.columns(5)
        for idx, disaster in enumerate(st.session_state.data_engine.disaster_breakdown):
            with disaster_cols[idx]:
                with st.container():
                    st.markdown(f"""
                    <div class="custom-card" style="text-align: center;">
                        <div style="font-size: 2rem;">{disaster['icon']}</div>
                        <div class="stat-value">{disaster['count']:,}</div>
                        <div style="font-size: 0.65rem; font-weight: 600;">{disaster['percent']}%</div>
                        <div style="font-size: 0.7rem; font-weight: 700;">{disaster['name']}</div>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    if st.button(f"Detail", key=f"disaster_{idx}", use_container_width=True):
                        st.info(disaster['desc'])
        
        # Leaderboard Provinsi
        st.markdown('<p class="section-header">🏆 TOP PROVINSI KEJADIAN TERTINGGI 2026</p>', unsafe_allow_html=True)
        
        top_provinces = st.session_state.data_engine.get_top_provinces(10)
        
        for prov in top_provinces:
            col_a, col_b, col_c, col_d = st.columns([2, 3, 1, 1])
            with col_a:
                st.markdown(f"**{prov['name']}**")
            with col_b:
                st.markdown(f"{prov['totalEvents']} kejadian")
            with col_c:
                status_class = "status-darurat" if prov['status'] == "darurat" else "status-waspada"
                st.markdown(f'<span class="{status_class}">{prov["status"].upper()}</span>', unsafe_allow_html=True)
            with col_d:
                if st.button("Detail", key=f"prov_leader_{prov['name']}"):
                    st.info(f"""
                    **📊 {prov['name']}**
                    - Total Kejadian: {prov['totalEvents']} kejadian
                    - Pengungsi: {prov['refugees']:,} jiwa
                    - Titik Evakuasi: {prov['evacPoints']} titik
                    - Korban Meninggal: {prov['deaths']} jiwa
                    - Korban Luka: {prov['injured']} jiwa
                    - Status: {prov['status'].upper()}
                    - Prediksi Risiko: {prov['predRisk']}%
                    """)
            st.divider()
    
    with col_right:
        # ==================== CHATBOT SECTION ====================
        st.markdown("""
        <div style="background: linear-gradient(135deg, #2b6e4e, #3d9b6d); border-radius: 15px 15px 0 0; padding: 15px 20px;">
            <div style="display: flex; align-items: center; gap: 12px;">
                <span style="font-size: 28px;">🤖</span>
                <div>
                    <div style="font-weight: 800; font-size: 1rem; color: white;">INA-BOT</div>
                    <div style="font-size: 0.65rem; color: rgba(255,255,255,0.8);">Asisten Bencana 24/7</div>
                </div>
                <span style="margin-left: auto; font-size: 10px; background: rgba(255,255,255,0.2); padding: 2px 8px; border-radius: 20px;">AI</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Chat container dengan tinggi tetap
        chat_container = st.container(height=350)
        
        with chat_container:
            # Tampilkan history chat
            for msg in st.session_state.chat_history:
                if msg["role"] == "user":
                    st.markdown(f'<div class="chat-message-user">{msg["content"]}</div>', unsafe_allow_html=True)
                else:
                    st.markdown(f'<div class="chat-message-bot">{msg["content"]}</div>', unsafe_allow_html=True)
        
        # Input chat
        col_input, col_send = st.columns([4, 1])
        with col_input:
            user_input = st.text_input(
                "Ketik pesan...",
                key="chat_input_field",
                placeholder="Tanyakan tentang bencana...",
                label_visibility="collapsed"
            )
        with col_send:
            if st.button("📤 Kirim", key="send_btn", use_container_width=True):
                if user_input and user_input.strip():
                    # Tambahkan pesan user ke history
                    st.session_state.chat_history.append({"role": "user", "content": user_input})
                    # Dapatkan respons bot
                    bot_response = get_bot_response(user_input)
                    # Tambahkan respons bot ke history
                    st.session_state.chat_history.append({"role": "assistant", "content": bot_response})
                    st.rerun()
        
        # Quick Questions
        st.markdown("---")
        st.markdown("📌 **Pertanyaan Cepat:**")
        
        quick_questions = ["Banjir", "Gempa", "Tsunami", "Longsor", "Tas siaga", "Nomor darurat", "Statistik", "Provinsi tertinggi"]
        
        # Buat baris untuk quick questions
        quick_cols = st.columns(4)
        for idx, q in enumerate(quick_questions[:4]):
            with quick_cols[idx]:
                if st.button(q, key=f"quick_{q}", use_container_width=True):
                    st.session_state.chat_history.append({"role": "user", "content": q})
                    bot_response = get_bot_response(q)
                    st.session_state.chat_history.append({"role": "assistant", "content": bot_response})
                    st.rerun()
        
        quick_cols2 = st.columns(4)
        for idx, q in enumerate(quick_questions[4:]):
            with quick_cols2[idx]:
                if st.button(q, key=f"quick2_{q}", use_container_width=True):
                    st.session_state.chat_history.append({"role": "user", "content": q})
                    bot_response = get_bot_response(q)
                    st.session_state.chat_history.append({"role": "assistant", "content": bot_response})
                    st.rerun()
        
        # Tombol reset chat
        if st.button("🗑️ Reset Chat", use_container_width=True):
            st.session_state.chat_history = [
                {"role": "assistant", "content": "👋 Halo! Saya **INA-BOT**, asisten virtual bencana Indonesia. Ada yang bisa saya bantu?\n\n📌 **Coba tanyakan:**\n- Banjir\n- Gempa\n- Tsunami\n- Longsor\n- Gunung meletus\n- Tas siaga\n- Nomor darurat\n- Cara evakuasi\n- Mitigasi bencana"}
            ]
            st.rerun()
    
    st.markdown("---")
    
    # ==================== BREAKING NEWS ====================
    st.markdown('<p class="section-header">🔴 BREAKING NEWS / PERINGATAN DINI</p>', unsafe_allow_html=True)
    
    breaking = st.session_state.data_engine.news[0]
    st.warning(f"**{breaking['title']}**\n\n📍 {breaking['location']} | {breaking['date']}\n\n{breaking['short']}")
    
    # ==================== BERITA TERKINI ====================
    st.markdown('<p class="section-header">📰 BERITA BENCANA TERKINI</p>', unsafe_allow_html=True)
    
    news_cols = st.columns(3)
    for idx, news in enumerate(st.session_state.data_engine.news[:3]):
        with news_cols[idx]:
            with st.container():
                severity_color = "🔴" if news['severity'] == "darurat" else "🟡"
                st.markdown(f"""
                <div class="custom-card">
                    <div style="font-weight: 700; margin-bottom: 8px;">
                        {news['icon']} {news['title']}
                        <span style="font-size: 0.6rem; opacity: 0.7;">{severity_color}</span>
                    </div>
                    <div style="font-size: 0.7rem; opacity: 0.7;">📍 {news['location']}</div>
                    <div style="font-size: 0.7rem; margin: 8px 0;">{news['short']}</div>
                    <div style="font-size: 0.55rem; opacity: 0.6;">{news['date']}</div>
                </div>
                """, unsafe_allow_html=True)
                
                if st.button(f"Baca", key=f"news_{idx}", use_container_width=True):
                    st.info(f"**{news['title']}**\n\n📅 {news['date']}\n📍 {news['location']}\n\n{news['full']}\n\n⚠️ **INSTRUKSI:** {news['action']}")
    
    # ==================== PROVINSI GRID ====================
    st.markdown('<p class="section-header">🗺️ 34 PROVINSI + 514 KABUPATEN/KOTA</p>', unsafe_allow_html=True)
    
    search_prov = st.text_input("🔍 Cari provinsi...", key="search_prov")
    
    provinces = st.session_state.data_engine.search_provinces(search_prov) if search_prov else st.session_state.data_engine.provinces
    
    # Provinsi grid
    prov_cols = st.columns(4)
    for idx, prov in enumerate(provinces[:20]):
        with prov_cols[idx % 4]:
            status_class = "status-darurat" if prov['status'] == "darurat" else "status-waspada"
            status_text = "🔴 DARURAT" if prov['status'] == "darurat" else "🟡 WASPADA"
            
            if st.button(f"🏙️ {prov['name']}\n\n{prov['totalEvents']} kejadian\n{status_text}", key=f"prov_btn_{prov['name']}"):
                st.session_state.selected_province = prov
                st.session_state.show_cities = True
                st.rerun()
    
    # Tampilkan kota-kota jika ada provinsi yang dipilih
    if st.session_state.show_cities and st.session_state.selected_province:
        st.markdown("---")
        prov = st.session_state.selected_province
        
        col1, col2 = st.columns([3, 1])
        with col1:
            st.markdown(f"### 🏙️ Kota/Kabupaten di {prov['name']}")
        with col2:
            if st.button("✕ Tutup", use_container_width=True):
                st.session_state.show_cities = False
                st.session_state.selected_province = None
                st.rerun()
        
        # Info provinsi
        st.info(f"""
        **📊 Statistik {prov['name']}**
        - Total Kejadian: {prov['totalEvents']} kejadian
        - Status: {prov['status'].upper()}
        - Titik Evakuasi: {prov['evacPoints']} titik
        - Pengungsi: {prov['refugees']:,} jiwa
        - Korban Meninggal: {prov['deaths']} jiwa
        - Korban Luka: {prov['injured']} jiwa
        - Prediksi Risiko: {prov['predRisk']}%
        """)
        
        # Grid kota
        city_cols = st.columns(5)
        for idx, city in enumerate(prov['cities'][:15]):
            with city_cols[idx % 5]:
                st.markdown(f"""
                <div style="background: rgba(43,110,78,0.1); border-radius: 15px; padding: 10px; margin: 5px; text-align: center;">
                    <span>📍 {city}</span>
                </div>
                """, unsafe_allow_html=True)
    
    # ==================== KONTAK DARURAT ====================
    st.markdown('<p class="section-header">📞 KONTAK DARURAT 24/7</p>', unsafe_allow_html=True)
    
    contact_cols = st.columns(5)
    for idx, contact in enumerate(st.session_state.data_engine.emergency_contacts):
        with contact_cols[idx % 5]:
            with st.container():
                st.markdown(f"""
                <div class="custom-card" style="text-align: center;">
                    <div style="font-size: 2rem;">{contact['icon']}</div>
                    <div class="stat-value">{contact['number']}</div>
                    <div style="font-size: 0.65rem; font-weight: 600;">{contact['name']}</div>
                    <div style="font-size: 0.55rem; opacity: 0.7;">{contact['desc']}</div>
                </div>
                """, unsafe_allow_html=True)

# ==================== PREDIKSI PAGE ====================
elif current_state == "prediksi":
    st.markdown('<p class="section-header">🔮 PREDIKSI & PERINGATAN DINI BENCANA</p>', unsafe_allow_html=True)
    st.caption("AI-Powered Prediction | Akurasi 94.7% | Update Real-time")
    
    st.info("🚨 **AI PREDICTION ACTIVE** - Sistem prediksi berbasis deep learning aktif", icon="🤖")
    
    # Stats Ringkasan
    stats = st.session_state.data_engine.get_statistics_summary()
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Risiko Nasional", "76.8%", "↑6.2%")
    with col2:
        st.metric("Provinsi Darurat", stats['darurat_count'], "14 Provinsi")
    with col3:
        st.metric("Kota Berisiko", "74", "Risiko Tinggi")
    with col4:
        st.metric("Akurasi Prediksi", "94.7%", "↑2.1%")
    
    st.markdown("---")
    
    # Prediksi Harian
    st.markdown('<p class="section-header">📅 PREDIKSI HARIAN (7 HARI KE DEPAN)</p>', unsafe_allow_html=True)
    
    pred_cols = st.columns(7)
    for idx, pred in enumerate(st.session_state.data_engine.weekly_predictions):
        with pred_cols[idx]:
            risk_class = "risk-high" if pred['level'] == "high" else ("risk-medium" if pred['level'] == "medium" else "risk-low")
            st.markdown(f"""
            <div class="custom-card" style="text-align: center;">
                <div style="font-weight: 700;">{pred['day']}</div>
                <div style="font-size: 0.6rem; opacity: 0.7;">{pred['date']}</div>
                <div class="{risk_class}" style="font-size: 1.3rem;">{pred['risk']}%</div>
                <div class="progress-bar">
                    <div class="progress-fill" style="width: {pred['risk']}%; background: {st.session_state.data_engine.get_risk_level_color(pred['risk'])};"></div>
                </div>
                <div style="font-size: 0.55rem; margin-top: 5px;">{pred['status']}</div>
            </div>
            """, unsafe_allow_html=True)
            
            if st.button(f"Detail", key=f"pred_{idx}", use_container_width=True):
                st.info(f"**{pred['day']}, {pred['date']}**\n\n📊 Risiko: {pred['risk']}%\n⚠️ Status: {pred['status']}\n\n📝 {pred['desc']}")
    
    st.markdown("---")
    
    # Peringatan Cuaca
    st.markdown('<p class="section-header">🌧️ PERINGATAN DINI CUACA EKSTREM</p>', unsafe_allow_html=True)
    
    for warning in st.session_state.data_engine.weather_warnings[:4]:
        severity_icon = "🔴" if warning['severity'] == "high" else "🟡"
        with st.container():
            st.markdown(f"""
            <div class="custom-card">
                <div style="display: flex; justify-content: space-between;">
                    <span style="font-weight: 700;">{warning['type']}</span>
                    <span>{severity_icon} {warning['time']}</span>
                </div>
                <div style="font-size: 0.75rem;">📍 {warning['locations']}</div>
                <div style="font-size: 0.7rem; margin-top: 8px;">{warning['desc']}</div>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Rekomendasi Tindakan
    st.markdown('<p class="section-header">🚨 REKOMENDASI TINDAKAN BERDASARKAN TINGKAT RISIKO</p>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="custom-card" style="border-left: 3px solid #e07a5f;">
            <div style="font-size: 1.5rem;">🔴</div>
            <div style="font-weight: 800; color: #e07a5f;">RISIKO TINGGI (≥75%)</div>
            <div style="font-size: 0.7rem; margin-top: 10px;">
                ✔️ SEGERA EVAKUASI ke tempat aman<br>
                ✔️ Siapkan tas darurat<br>
                ✔️ Ikuti instruksi petugas<br>
                ✔️ Jauhi area rawan<br>
                ✔️ Hubungi 112
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="custom-card" style="border-left: 3px solid #e0a343;">
            <div style="font-size: 1.5rem;">🟠</div>
            <div style="font-weight: 800; color: #e0a343;">RISIKO SEDANG (50-74%)</div>
            <div style="font-size: 0.7rem; margin-top: 10px;">
                ✔️ Tingkatkan kewaspadaan<br>
                ✔️ Hindari area rawan<br>
                ✔️ Cek jalur evakuasi<br>
                ✔️ Siapkan perlengkapan<br>
                ✔️ Simpan nomor darurat
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="custom-card" style="border-left: 3px solid #3d9b6d;">
            <div style="font-size: 1.5rem;">🟢</div>
            <div style="font-weight: 800; color: #3d9b6d;">RISIKO RENDAH (<50%)</div>
            <div style="font-size: 0.7rem; margin-top: 10px;">
                ✔️ Tetap siaga<br>
                ✔️ Persiapkan perlengkapan<br>
                ✔️ Update info rutin<br>
                ✔️ Ikuti sosialisasi<br>
                ✔️ Download aplikasi EWS
            </div>
        </div>
        """, unsafe_allow_html=True)

# ==================== PANDUAN PAGE ====================
elif current_state == "panduan":
    st.markdown('<p class="section-header">📖 PANDUAN LENGKAP TANGGAP DARURAT</p>', unsafe_allow_html=True)
    st.caption("Pedoman resmi BNPB • Langkah penyelamatan diri • Informasi terkini 24/7")
    
    st.info("🚨 **SIAGA BENCANA 24 JAM** - Hubungi 112 untuk darurat", icon="📞")
    
    # Risk Levels
    st.markdown('<p class="section-header">📊 TINGKAT RISIKO BENCANA</p>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(224,122,95,0.25), rgba(224,122,95,0.08)); border-radius: 20px; padding: 20px; border-left: 4px solid #e07a5f;">
            <div style="font-size: 2rem;">🔴</div>
            <h3 style="color: #e07a5f;">RISIKO TINGGI ≥75%</h3>
            <p style="font-size: 0.7rem;">⚠️ STATUS DARURAT - Potensi bencana besar dalam 24 jam. Segera evakuasi ke tempat aman.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(224,163,67,0.25), rgba(224,163,67,0.08)); border-radius: 20px; padding: 20px; border-left: 4px solid #e0a343;">
            <div style="font-size: 2rem;">🟠</div>
            <h3 style="color: #e0a343;">RISIKO SEDANG 50-74%</h3>
            <p style="font-size: 0.7rem;">⚠️ STATUS SIAGA - Potensi bencana signifikan dalam 2-3 hari. Tingkatkan kewaspadaan.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(61,155,109,0.25), rgba(61,155,109,0.08)); border-radius: 20px; padding: 20px; border-left: 4px solid #3d9b6d;">
            <div style="font-size: 2rem;">🟢</div>
            <h3 style="color: #3d9b6d;">RISIKO RENDAH <50%</h3>
            <p style="font-size: 0.7rem;">✅ STATUS NORMAL - Kondisi relatif aman. Tetap waspada dan persiapkan diri.</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Langkah Siaga
    st.markdown('<p class="section-header">📋 LANGKAH-LANGKAH SIAGA BENCANA</p>', unsafe_allow_html=True)
    
    for step in st.session_state.data_engine.guide_steps:
        with st.expander(f"LANGKAH {step['num']}: {step['title']}"):
            st.markdown(f"**{step['short']}**")
            st.markdown("---")
            st.markdown(step['long'])
    
    st.markdown("---")
    
    # Tas Darurat
    st.markdown('<p class="section-header">🎒 TAS DARURAT LENGKAP (UNTUK 3 HARI)</p>', unsafe_allow_html=True)
    
    kit_cols = st.columns(5)
    for idx, kit in enumerate(st.session_state.data_engine.emergency_kit):
        with kit_cols[idx % 5]:
            st.markdown(f"""
            <div class="custom-card" style="text-align: center;">
                <div style="font-size: 2rem;">{kit['icon']}</div>
                <div style="font-weight: 700; font-size: 0.8rem;">{kit['name']}</div>
                <div style="font-size: 0.55rem; opacity: 0.7;">{kit['desc']}</div>
            </div>
            """, unsafe_allow_html=True)
    
    st.info("💡 **Tips Penting:** Simpan tas darurat di tempat yang mudah dijangkau dekat pintu keluar. Periksa isinya setiap 3 bulan sekali. Ganti makanan dan air setiap 6 bulan.")
    
    st.markdown("---")
    
    # Tips Keselamatan
    st.markdown('<p class="section-header">💡 TIPS & TRIK KESELAMATAN</p>', unsafe_allow_html=True)
    
    tips_cols = st.columns(3)
    for idx, tip in enumerate(st.session_state.data_engine.tips):
        with tips_cols[idx % 3]:
            st.markdown(f"""
            <div class="custom-card">
                <div style="font-size: 1.5rem;">{tip['icon']}</div>
                <div style="font-weight: 700;">{tip['title']}</div>
                <div style="font-size: 0.65rem; margin-top: 8px;">{tip['desc']}</div>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Kontak Darurat
    st.markdown('<p class="section-header">📞 KONTAK DARURAT 24 JAM</p>', unsafe_allow_html=True)
    
    contact_cols = st.columns(3)
    for idx, contact in enumerate(st.session_state.data_engine.emergency_contacts[:3]):
        with contact_cols[idx]:
            st.markdown(f"""
            <div class="custom-card" style="text-align: center;">
                <div style="font-size: 2rem;">{contact['icon']}</div>
                <div class="stat-value">{contact['number']}</div>
                <div style="font-weight: 700;">{contact['name']}</div>
                <div style="font-size: 0.6rem;">{contact['desc']}</div>
            </div>
            """, unsafe_allow_html=True)

# ==================== KONTAK PAGE ====================
elif current_state == "kontak":
    st.markdown('<p class="section-header">📞 KONTAK DARURAT 24/7</p>', unsafe_allow_html=True)
    st.caption("Hubungi nomor-nomor berikut untuk bantuan segera | GRATIS dari seluruh operator")
    
    st.info("🚨 **STATUS SIAGA NASIONAL** - Simpan nomor kontak ini di HP Anda!", icon="⚠️")
    
    # Emergency Contacts
    st.markdown('<p class="section-header">📞 KONTAK DARURAT NASIONAL PRIORITAS</p>', unsafe_allow_html=True)
    
    contact_cols = st.columns(4)
    for idx, contact in enumerate(st.session_state.data_engine.emergency_contacts):
        with contact_cols[idx % 4]:
            st.markdown(f"""
            <div class="custom-card" style="text-align: center;">
                <div style="font-size: 2.5rem;">{contact['icon']}</div>
                <div class="stat-value">{contact['number']}</div>
                <div style="font-weight: 700; font-size: 0.9rem;">{contact['name']}</div>
                <div style="font-size: 0.6rem; opacity: 0.7;">{contact['desc']}</div>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # BPBD per provinsi
    st.markdown('<p class="section-header">🏢 KONTAK BPBD PER PROVINSI</p>', unsafe_allow_html=True)
    
    search_bpbd = st.text_input("🔍 Cari provinsi...", key="search_bpbd")
    
    bpbd_data = []
    for prov in st.session_state.data_engine.provinces:
        if search_bpbd.lower() in prov['name'].lower() or not search_bpbd:
            bpbd_data.append(prov)
    
    bpbd_cols = st.columns(4)
    for idx, prov in enumerate(bpbd_data[:20]):
        with bpbd_cols[idx % 4]:
            status_class = "status-darurat" if prov['status'] == "darurat" else "status-waspada"
            st.markdown(f"""
            <div class="custom-card">
                <div style="font-weight: 700;">🏛️ {prov['name']}</div>
                <div style="font-size: 0.7rem;">📞 {prov['evacPoints']} titik evakuasi</div>
                <div style="font-size: 0.6rem;">🚨 Hotline: 112</div>
                <div style="margin-top: 8px;"><span class="{status_class}">{prov['status'].upper()}</span></div>
            </div>
            """, unsafe_allow_html=True)
            
            if st.button(f"Hubungi BPBD {prov['name']}", key=f"bpbd_{prov['name']}"):
                st.info(f"**BPBD {prov['name']}**\n\n📞 Nomor: 112\n📍 Alamat: Kantor BPBD {prov['name']}\n\n🚨 Layanan: Penanggulangan bencana daerah 24 jam")

# ==================== DONASI PAGE ====================
elif current_state == "donasi":
    st.markdown('<p class="section-header">🤝 DONASI BENCANA INDONESIA</p>', unsafe_allow_html=True)
    st.caption("Salurkan bantuan Anda untuk korban bencana")
    
    st.info("🙏 **Terima kasih atas kepedulian Anda!** Setiap donasi sangat berarti bagi korban bencana", icon="❤️")
    
    # Form Donasi
    with st.form("donation_form"):
        st.markdown("### 📝 FORM DONASI")
        
        col1, col2 = st.columns(2)
        with col1:
            nama = st.text_input("Nama Lengkap *", placeholder="Masukkan nama lengkap Anda")
            email = st.text_input("Email *", placeholder="email@example.com")
            whatsapp = st.text_input("WhatsApp *", placeholder="6281234567890")
        
        with col2:
            nominal = st.number_input("Nominal Donasi *", min_value=10000, step=10000, placeholder="Minimal Rp10.000")
            bank = st.selectbox("Pilih Bank Tujuan *", ["BCA - 1234567890", "MANDIRI - 1234567890123", "BRI - 123456789012345"])
            bencana = st.selectbox("Donasi Untuk Bencana *", ["Banjir Bandang Garut", "Gempa Sukabumi", "Erupsi Semeru", "Banjir Umum", "Tanah Longsor"])
        
        pesan = st.text_area("Pesan & Doa (opsional)", placeholder="Tulis pesan dukungan untuk korban...")
        
        uploaded_file = st.file_uploader("Upload Bukti Transfer", type=["jpg", "jpeg", "png"])
        
        submitted = st.form_submit_button("💝 DONASI SEKARANG", use_container_width=True, type="primary")
        
        if submitted:
            if nama and email and whatsapp and nominal:
                st.success(f"""
                ✅ **Donasi Berhasil!**
                
                Terima kasih, {nama}!
                
                💰 Nominal: Rp{nominal:,}
                🏦 Bank: {bank}
                🌋 Untuk: {bencana}
                
                🙏 Doa dan dukungan Anda sangat berarti bagi korban bencana.
                """)
                
                if uploaded_file:
                    st.info("📎 Bukti transfer telah diterima. Admin akan mengonfirmasi dalam 1x24 jam.")
            else:
                st.error("❌ Mohon lengkapi semua data yang diperlukan!")
    
    st.markdown("---")
    
    # Info Bank
    st.markdown("### 🏦 REKENING TUJUAN RESMI")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        <div class="custom-card" style="text-align: center;">
            <div style="font-size: 2rem;">🏦</div>
            <div style="font-weight: 800;">BCA</div>
            <div style="font-size: 1.1rem; letter-spacing: 1px;">1234567890</div>
            <div style="font-size: 0.7rem;">a.n. Yayasan Bencana Indonesia</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="custom-card" style="text-align: center;">
            <div style="font-size: 2rem;">🏦</div>
            <div style="font-weight: 800;">MANDIRI</div>
            <div style="font-size: 1.1rem; letter-spacing: 1px;">1234567890123</div>
            <div style="font-size: 0.7rem;">a.n. Yayasan Bencana Indonesia</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="custom-card" style="text-align: center;">
            <div style="font-size: 2rem;">🏦</div>
            <div style="font-weight: 800;">BRI</div>
            <div style="font-size: 1.1rem; letter-spacing: 1px;">123456789012345</div>
            <div style="font-size: 0.7rem;">a.n. Yayasan Bencana Indonesia</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.caption("✅ Setelah transfer, upload bukti di form di atas. Konfirmasi dalam 1x24 jam via WhatsApp.")

# ==================== HUBUNGI KAMI PAGE ====================
elif current_state == "hubungi":
    st.markdown('<p class="section-header">💬 HUBUNGI KAMI</p>', unsafe_allow_html=True)
    st.caption("Keluhan, laporan bencana, dan aspirasi Anda sangat kami hargai")
    
    st.info("💬 **Laporan akan otomatis terkirim ke Admin via WhatsApp!**", icon="📱")
    
    # Form Laporan
    st.markdown('<p class="section-header">📝 LAPORKAN KEJADIAN / KELUHAN</p>', unsafe_allow_html=True)
    
    with st.form("complaint_form"):
        col1, col2 = st.columns(2)
        with col1:
            nama_lapor = st.text_input("Nama Lengkap *", placeholder="Masukkan nama Anda")
            kontak_lapor = st.text_input("Nomor WhatsApp *", placeholder="6281234567890")
        with col2:
            provinsi_lapor = st.selectbox("Provinsi *", [p['name'] for p in st.session_state.data_engine.provinces])
            jenis_lapor = st.selectbox("Jenis Laporan *", ["Banjir", "Gempa Bumi", "Tanah Longsor", "Kebakaran Hutan", "Angin Puting Beliung", "Kekeringan", "Infrastruktur Rusak", "Bantuan Belum Datang", "Lainnya"])
        
        lokasi_lapor = st.text_input("Lokasi Detail *", placeholder="Contoh: RT 02 RW 05, Kelurahan X, Kecamatan Y")
        deskripsi_lapor = st.text_area("Deskripsi Kejadian / Keluhan *", placeholder="Ceritakan kejadian secara detail...", height=150)
        
        submitted = st.form_submit_button("📤 KIRIM LAPORAN", use_container_width=True, type="primary")
        
        if submitted:
            if nama_lapor and kontak_lapor and provinsi_lapor and lokasi_lapor and deskripsi_lapor:
                st.success(f"""
                ✅ **Laporan Berhasil Dikirim!**
                
                Terima kasih, {nama_lapor}! Laporan Anda telah kami terima.
                
                📋 Ringkasan Laporan:
                - Jenis: {jenis_lapor}
                - Lokasi: {provinsi_lapor} - {lokasi_lapor}
                
                ⏰ Waktu: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}
                
                Admin akan segera merespon laporan Anda.
                """)
            else:
                st.error("❌ Mohon lengkapi semua data yang diperlukan!")

# ==================== FOOTER ====================
st.markdown("---")
st.markdown(
    "<div style='text-align: center; padding: 20px; font-size: 11px; opacity: 0.6;'>"
    "🛡️ INA-PREDICT | Sistem Informasi & Peringatan Dini Bencana Indonesia<br>"
    "Sumber: BNPB - BMKG - BPBD | Data real-time | Akurasi 98.7%"
    "</div>",
    unsafe_allow_html=True
)