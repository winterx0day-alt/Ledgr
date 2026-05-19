import streamlit as st

# ==========================================
# 1. INITIAL APP CONFIGURATION
# ==========================================
st.set_page_config(
    page_title="เครื่องมือเช็กความพร้อมก่อนผ่อนสินค้า (เกณฑ์ 20%)",
    page_icon="💳",
    layout="centered"  
)

# จัดการซ่อนแผงควบคุม, ฟุตเตอร์, ปุ่ม และโลโก้ "Made with Streamlit" ออกทั้งหมดเพื่อความคลีนบนมือถือ
st.markdown("""
    <style>
    /* ซ่อนแผงควบคุมหลัก เมนู และฟุตเตอร์ของ Streamlit แบบเบ็ดเสร็จ */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* สั่งซ่อนปุ่มและโลโก้ Streamlit ที่ชอบโผล่มาตรงมุมขวาล่างหรือส่วนท้ายบนมือถือ */
    div[data-testid="stToolbar"] {display: none !important;}
    div[data-testid="stDecoration"] {display: none !important;}
    div[data-testid="stStatusWidget"] {display: none !important;}
    #styled-link-icon {display: none !important;}
    
    /* ปรับแต่ง Container หลักไม่ให้มีระยะขอบที่กว้างเกินไปบนจอมือถือ */
    [data-testid="stAppViewContainer"] {
        padding: 0px !important;
        background: linear-gradient(135deg, #f0f4ff 0%, #e6eefc 100%) !important;
    }
    [data-testid="stMainBlockContainer"] {
        max-width: 100% !important;
        margin: 0 auto !important;
        padding: 0px !important; /* ลบ padding ออกเพื่อให้ iframe ชิดขอบจอพอดี */
    }
    iframe {
        border: none !important;
        width: 100% !important;
    }
    </style>
""", unsafe_allow_html=True)


# ==========================================
# 2. PURE WEB CORE EMBEDDED IN PYTHON (MOBILE-FIRST)
# ==========================================
web_content = """
<!DOCTYPE html>
<html lang="th">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Thai:wght@300;400;500;600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
    
    <script src="https://cdn.tailwindcss.com"></script>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">

    <style>
        body {
            font-family: 'Inter', 'IBM Plex Sans Thai', sans-serif;
            background: transparent;
            -webkit-tap-highlight-color: transparent;
        }
        .glass-card {
            background: rgba(255, 255, 255, 0.95);
            backdrop-filter: blur(8px);
            border: 1px solid rgba(255, 255, 255, 0.7);
        }
        input::-webkit-outer-spin-button,
        input::-webkit-inner-spin-button {
            -webkit-appearance: none;
            margin: 0;
        }
        input, select {
            font-size: 16px !important;
        }
    </style>
</head>
<body class="text-[#1F2B6C] antialiased">

    <div class="w-full max-w-[480px] mx-auto px-3 py-4 flex flex-col gap-4">
        
        <div class="bg-white/40 rounded-2xl p-4 border border-white/60 shadow-sm flex flex-col gap-3 relative overflow-hidden">
            <div class="z-10">
                <span class="inline-block bg-[#FFC533] text-[#1F2B6C] text-xs font-bold px-2.5 py-1 rounded-full mb-2 shadow-xs">เกณฑ์ 20% ของรายได้</span>
                <h1 class="text-2xl font-bold tracking-tight text-[#1F2B6C] leading-tight">
                    เครื่องมือเช็กความพร้อม<br>ก่อนผ่อนสินค้า
                </h1>
                <p class="text-[#4F7CFF] text-xs font-medium mt-1.5">
                    คำนวณง่าย รู้ผลไว วางแผนการเงินได้อย่างมั่นใจสำหรับเด็กจบใหม่และมนุษย์เงินเดือน
                </p>
            </div>
            
            <div class="flex items-center gap-2 bg-blue-50/80 border border-blue-100 rounded-xl px-3 py-2 text-[11px] text-blue-600 font-semibold w-full">
                <span>💡</span>
                <span>เกณฑ์ปลอดภัย: ค่างวดรวมไม่เกิน 20% ของรายได้ต่อเดือน</span>
            </div>
        </div>

        <div class="glass-card rounded-2xl p-5 shadow-lg shadow-blue-900/5">
            <div class="flex items-center gap-2 mb-4 border-b border-gray-100 pb-2">
                <i class="fa-solid fa-user text-[#4F7CFF] text-base"></i>
                <h2 class="text-base font-bold text-[#1F2B6C]">ข้อมูลของคุณ</h2>
            </div>
            
            <div class="space-y-4">
                <div>
                    <label class="block text-xs font-semibold text-[#1F2B6C] mb-1.5">รายได้ต่อเดือน (บาท)</label>
                    <div class="relative flex items-center">
                        <input type="number" id="inputIncome" value="18000" class="w-full bg-white border border-gray-200 rounded-xl px-3 py-2.5 text-sm font-medium text-[#1F2B6C] focus:outline-none focus:border-[#4F7CFF] focus:ring-2 focus:ring-blue-100 transition-all">
                        <i class="fa-solid fa-id-card absolute right-3.5 text-blue-400 text-sm"></i>
                    </div>
                </div>
                
                <div>
                    <label class="block text-xs font-semibold text-[#1F2B6C] mb-1.5">ราคาเต็มของสินค้า (บาท)</label>
                    <div class="relative flex items-center">
                        <input type="number" id="inputPrice" value="25000" class="w-full bg-white border border-gray-200 rounded-xl px-3 py-2.5 text-sm font-medium text-[#1F2B6C] focus:outline-none focus:border-[#4F7CFF] focus:ring-2 focus:ring-blue-100 transition-all">
                        <i class="fa-solid fa-tag absolute right-3.5 text-blue-400 text-sm"></i>
                    </div>
                </div>
                
                <div>
                    <label class="block text-xs font-semibold text-[#1F2B6C] mb-1.5">ภาระผ่อนที่มีอยู่ต่อเดือน (บาท)</label>
                    <div class="relative flex items-center">
                        <input type="number" id="inputExisting" value="0" class="w-full bg-white border border-gray-200 rounded-xl px-3
