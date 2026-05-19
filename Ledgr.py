import streamlit as st

# ==========================================
# 1. INITIAL APP CONFIGURATION
# ==========================================
st.set_page_config(
    page_title="เครื่องมือเช็กความพร้อมก่อนผ่อนสินค้า (เกณฑ์ 20%)",
    page_icon="💳",
    layout="centered"  
)

# คาถา CSS ชุดใหญ่: ลบทุกอย่างที่เป็นของ Streamlit ออกให้เกลี้ยงหน้าจอ 
st.markdown("""
    <style>
    /* 1. ซ่อน Element พื้นฐานทั้งหมด */
    #MainMenu {visibility: hidden !important;}
    footer {visibility: hidden !important; display: none !important;}
    header {visibility: hidden !important; display: none !important;}
    
    /* 2. ดักซ่อนคลาสกล่องเครื่องมือ, โลโก้ และปุ่มรายงานบั๊กของ Streamlit ทุกเวอร์ชัน */
    div[data-testid="stToolbar"] {display: none !important;}
    div[data-testid="stDecoration"] {display: none !important;}
    div[data-testid="stStatusWidget"] {display: none !important;}
    div[data-testid="stFooter"] {display: none !important; visibility: hidden !important;}
    div[class^="st-emotion-cache"] footer {display: none !important;}
    .viewerBadge_container__1QSob {display: none !important;}
    
    /* 3. จัดการระยะขอบของ Container หลักให้ชิดขอบพอดี */
    [data-testid="stAppViewContainer"] {
        padding: 0px !important;
        background: linear-gradient(135deg, #f0f4ff 0%, #e6eefc 100%) !important;
    }
    [data-testid="stMainBlockContainer"] {
        max-width: 100% !important;
        margin: 0 auto !important;
        padding: 0px !important;
    }
    
    /* 4. ลบ padding และ margin ของ element ชั้นในเพื่อไม่ให้เหลือพื้นที่ว่างให้โลโก้โผล่ */
    [data-testid="stVerticalBlock"] {
        gap: 0rem !important;
        padding: 0px !important;
    }
    
    iframe {
        border: none !important;
        width: 100% !important;
        margin-bottom: -50px !important; /* ดึงขอบล่างขึ้นเพื่อถมพื้นที่ทับโลโก้ดั้งเดิม */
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
                        <input type="number" id="inputExisting" value="0" class="w-full bg-white border border-gray-200 rounded-xl px-3 py-2.5 text-sm font-medium text-[#1F2B6C] focus:outline-none focus:border-[#4F7CFF] focus:ring-2 focus:ring-blue-100 transition-all">
                        <i class="fa-solid fa-chart-pie absolute right-3.5 text-blue-400 text-sm"></i>
                    </div>
                </div>
                
                <div>
                    <label class="block text-xs font-semibold text-[#1F2B6C] mb-1.5">จำนวนเดือนที่ต้องการผ่อน</label>
                    <div class="relative flex items-center">
                        <select id="inputMonths" class="w-full bg-white border border-gray-200 rounded-xl px-3 py-2.5 text-sm font-medium text-[#1F2B6C] focus:outline-none focus:border-[#4F7CFF] focus:ring-2 focus:ring-blue-100 transition-all appearance-none pr-10">
                            <option value="3">3 เดือน</option>
                            <option value="6">6 เดือน</option>
                            <option value="10" selected>10 เดือน</option>
                            <option value="12">12 เดือน</option>
                            <option value="18">18 เดือน</option>
                            <option value="24">24 เดือน</option>
                            <option value="36">36 เดือน</option>
                        </select>
                        <i class="fa-solid fa-chevron-down absolute right-3.5 text-blue-400 text-xs pointer-events-none"></i>
                    </div>
                </div>

                <button id="calcBtn" class="w-full bg-[#1F2B6C] active:bg-[#151e4b] text-white py-3 rounded-xl text-sm font-bold transition-all shadow-md flex items-center justify-center gap-2 mt-2 cursor-pointer">
                    <i class="fa-solid fa-calculator"></i> คำนวณความพร้อม
                </button>
                
                <div class="bg-blue-50/50 border border-blue-100/50 rounded-xl p-2.5 flex items-center gap-2 text-[10px] text-blue-500">
                    <i class="fa-regular fa-circle-check text-xs shrink-0"></i>
                    <span>การคำนวณนี้เป็นการผ่อนแบบ 0% เพื่อใช้ประเมินเบื้องต้นเท่านั้น</span>
                </div>
            </div>
        </div>

        <div class="glass-card rounded-2xl p-5 shadow-lg shadow-blue-900/5">
            <div class="flex items-center gap-2 mb-4 border-b border-gray-100 pb-2">
                <i class="fa-solid fa-chart-simple text-[#4F7CFF] text-base"></i>
                <h2 class="text-base font-bold text-[#1F2B6C]">ผลการประเมิน</h2>
            </div>

            <div id="statusBox" class="bg-[#E6F9F0] border border-[#16C784]/30 rounded-xl p-3 flex items-center gap-3 mb-4">
                <div id="statusIcon" class="w-9 h-9 bg-[#16C784] text-white rounded-full flex items-center justify-center text-base shrink-0">
                    <i class="fa-solid fa-check"></i>
                </div>
                <div>
                    <h3 id="statusTitle" class="text-sm font-bold text-[#16C784]">ปลอดภัย!</h3>
                    <p id="statusDesc" class="text-[11px] text-gray-500 font-medium">คุณสามารถผ่อนชิ้นนี้ได้</p>
                </div>
            </div>

            <div class="space-y-3 mb-4">
                <div class="flex items-center gap-3 border-b border-gray-50 pb-2.5">
                    <div class="w-8 h-8 bg-amber-50 text-amber-500 rounded-lg flex items-center justify-center text-sm shrink-0"><i class="fa-solid fa-credit-card"></i></div>
                    <div>
                        <span class="block text-[10px] text-gray-400 font-semibold">ค่างวดต่อเดือน (เฉพาะสินค้าชิ้นนี้)</span>
                        <span id="resNewInstallment" class="text-base font-bold text-[#1F2B6C]">฿2,500.00</span>
                    </div>
                </div>
                <div class="flex items-center gap-3 border-b border-gray-50 pb-2.5">
                    <div class="w-8 h-8 bg-blue-50 text-blue-500 rounded-lg flex items-center justify-center text-sm shrink-0"><i class="fa-solid fa-chart-pie"></i></div>
                    <div>
                        <span class="block text-[10px] text-gray-400 font-semibold">ภาระผ่อนรวมทั้งหมดต่อเดือน</span>
                        <span id="resTotalBurden" class="text-base font-bold text-[#1F2B6C]">฿2,500.00</span>
                    </div>
                </div>
                <div class="flex items-center gap-3">
                    <div class="w-8 h-8 bg-emerald-50 text-emerald-500 rounded-lg flex items-center justify-center text-sm shrink-0"><i class="fa-solid fa-percent"></i></div>
                    <div>
                        <span class="block text-[10px] text-gray-400 font-semibold">คิดเป็นสัดส่วน</span>
                        <div class="flex items-baseline gap-1">
                            <span id="resRatio" class="text-base font-bold text-[#16C784]">13.89%</span>
                            <span class="text-[10px] text-gray-400">ของรายได้ต่อเดือน</span>
                        </div>
                    </div>
                </div>
            </div>

            <div class="relative pt-2 pb-2 border-t border-gray-100 pt-3">
                <div class="h-2 bg-gray-100 rounded-full w-full overflow-hidden relative">
                    <div id="progressBarFill" class="h-full bg-[#16C784] transition-all duration-500" style="width: 13.89%;"></div>
                </div>
                <div class="absolute top-4 left-[20%] -translate-x-1/2 flex flex-col items-center">
                    <div class="w-1 h-2 bg-gray-300 rounded-full z-10"></div>
                    <span class="text-[9px] text-gray-400 font-bold mt-0.5 whitespace-nowrap">20% เกณฑ์ปลอดภัย</span>
                </div>
                <div class="flex justify-between text-[9px] text-gray-400 font-medium mt-1">
                    <span>0%</span>
                    <span>100%</span>
                </div>
            </div>

            <div class="bg-amber-50 border border-amber-200/60 rounded-xl p-3 flex items-start gap-2 text-[11px] text-amber-700 mt-4">
                <i class="fa-solid fa-triangle-exclamation text-sm mt-0.5 text-amber-500 shrink-0"></i>
                <p class="leading-relaxed"><strong>คำแนะนำ:</strong> มนุษย์เงินเดือนมือใหม่ไม่ควรมีภาระผ่อนสินค้าฟุ่มเฟือยรวมกันเกิน 20% ของรายได้ต่อเดือน</p>
            </div>
        </div>

        <div>
            <div class="flex items-center gap-2 mb-3 px-1">
                <i class="fa-solid fa-star text-amber-400 text-sm"></i>
                <h3 class="text-sm font-bold text-[#1F2B6C]">เคล็ดลับการผ่อนอย่างชาญฉลาด</h3>
            </div>
            
            <div class="flex flex-col gap-2.5">
                <div class="bg-[#E6F9F0] border border-[#16C784]/10 rounded-xl p-3 flex gap-3 items-center shadow-xs">
                    <div class="w-9 h-9 bg-[#16C784] text-white rounded-lg flex items-center justify-center shrink-0 text-sm shadow-xs"><i class="fa-solid fa-wallet"></i></div>
                    <div>
                        <h4 class="text-xs font-bold text-[#1F2B6C]">ผ่อนให้น้อย</h4>
                        <p class="text-[10px] text-gray-500 mt-0.5">พยายามให้ค่างวดรวมไม่เกิน 20% ของรายได้ต่อเดือน</p>
                    </div>
                </div>
                <div class="bg-[#EBF3FF] border border-blue-100/40 rounded-xl p-3 flex gap-3 items-center shadow-xs">
                    <div class="w-9 h-9 bg-[#4F7CFF] text-white rounded-lg flex items-center justify-center shrink-0 text-sm shadow-xs"><i class="fa-solid fa-calendar-days"></i></div>
                    <div>
                        <h4 class="text-xs font-bold text-[#1F2B6C]">เลือกผ่อนนานขึ้น</h4>
                        <p class="text-[10px] text-gray-500 mt-0.5">การผ่อนนานขึ้นจะช่วยลดค่างวดต่อเดือนให้น้อยลงได้</p>
                    </div>
                </div>
                <div class="bg-[#FFF9E6] border border-amber-100/40 rounded-xl p-3 flex gap-3 items-center shadow-xs">
                    <div class="w-9 h-9 bg-[#FFC533] text-[#1F2B6C] rounded-lg flex items-center justify-center shrink-0 text-sm shadow-xs"><i class="fa-solid fa-coins"></i></div>
                    <div>
                        <h4 class="text-xs font-bold text-[#1F2B6C]">เก็บเงินดาวน์เพิ่ม</h4>
                        <p class="text-[10px] text-gray-500 mt-0.5">การมีเงินดาวน์ช่วยลดภาระผ่อนและดอกเบี้ยในอนาคต</p>
                    </div>
                </div>
                <div class="bg-[#FFF0F0] border border-red-100/40 rounded-xl p-3 flex gap-3 items-center shadow-xs">
                    <div class="w-9 h-9 bg-[#FF4D4D] text-white rounded-lg flex items-center justify-center shrink-0 text-sm shadow-xs"><i class="fa-solid fa-bullseye"></i></div>
                    <div>
                        <h4 class="text-xs font-bold text-[#1F2B6C]">ซื้อเท่าที่จำเป็น</h4>
                        <p class="text-[10px] text-gray-500 mt-0.5">ซื้อเฉพาะสิ่งที่จำเป็น ไม่สร้างภาระให้ตัวเองในอนาคต</p>
                    </div>
                </div>
            </div>
        </div>

        <footer class="border-t border-blue-100/60 pt-3 pb-2 flex items-center justify-between text-[10px] text-blue-500/80 font-medium px-1">
            <div class="flex items-center gap-1.5">
                <i class="fa-solid fa-circle-info"></i>
                <span>วางแผนการเงินวันนี้ เพื่ออนาคตที่มั่นคง</span>
            </div>
            <div class="flex gap-1">
                <div class="w-5 h-2.5 bg-[#FFC533] rounded-xs"></div>
                <div class="w-5 h-2.5 bg-[#16C784] rounded-xs"></div>
                <div class="w-5 h-2.5 bg-[#4F7CFF] rounded-xs"></div>
            </div>
        </footer>

    </div>

    <script>
        function calculateFintech() {
            const income = parseFloat(document.getElementById('inputIncome').value) || 0;
            const price = parseFloat(document.getElementById('inputPrice').value) || 0;
            const existing = parseFloat(document.getElementById('inputExisting').value) || 0;
            const months = parseInt(document.getElementById('inputMonths').value) || 10;

            if (income <= 0) return;

            const newInstallment = price / months;
            const totalBurden = existing + newInstallment;
            const ratio = (totalBurden / income) * 100;

            document.getElementById('resNewInstallment').innerText = '฿' + newInstallment.toLocaleString('th-TH', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
            document.getElementById('resTotalBurden').innerText = '฿' + totalBurden.toLocaleString('th-TH', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
            document.getElementById('resRatio').innerText = ratio.toFixed(2) + '%';

            const statusBox = document.getElementById('statusBox');
            const statusIcon = document.getElementById('statusIcon');
            const statusTitle = document.getElementById('statusTitle');
            const statusDesc = document.getElementById('statusDesc');
            const resRatio = document.getElementById('resRatio');
            const progressBarFill = document.getElementById('progressBarFill');

            progressBarFill.style.width = Math.min(ratio, 100) + '%';

            if (ratio <= 20) {
                statusBox.className = "bg-[#E6F9F0] border border-[#16C784]/30 rounded-xl p-3 flex items-center gap-3 mb-4";
                statusIcon.className = "w-9 h-9 bg-[#16C784] text-white rounded-full flex items-center justify-center text-base shrink-0";
                statusIcon.innerHTML = '<i class="fa-solid fa-check"></i>';
                statusTitle.innerText = "ปลอดภัย!";
                statusTitle.className = "text-sm font-bold text-[#16C784]";
                statusDesc.innerText = "คุณสามารถผ่อนชิ้นนี้ได้";
                resRatio.className = "text-base font-bold text-[#16C784]";
                progressBarFill.className = "h-full bg-[#16C784] transition-all duration-500";
            } else {
                statusBox.className = "bg-[#FFF0F0] border border-[#FF4D4D]/30 rounded-xl p-3 flex items-center gap-3 mb-4";
                statusIcon.className = "w-9 h-9 bg-[#FF4D4D] text-white rounded-full flex items-center justify-center text-base shrink-0";
                statusIcon.innerHTML = '<i class="fa-solid fa-xmark"></i>';
                statusTitle.innerText = "อันตราย!";
                statusTitle.className = "text-sm font-bold text-[#FF4D4D]";
                statusDesc.innerText = "ค่างวดสูงเกินเกณฑ์ 20% แนะนำให้เก็บเงินดาวน์เพิ่ม";
                resRatio.className = "text-base font-bold text-[#FF4D4D]";
                progressBarFill.className = "h-full bg-[#FF4D4D] transition-all duration-500";
            }
        }

        document.addEventListener("DOMContentLoaded", function() {
            document.getElementById('inputIncome').addEventListener('input', calculateFintech);
            document.getElementById('inputPrice').addEventListener('input', calculateFintech);
            document.getElementById('inputExisting').addEventListener('input', calculateFintech);
            document.getElementById('inputMonths').addEventListener('change', calculateFintech);
            document.getElementById('calcBtn').addEventListener('click', calculateFintech);
            
            calculateFintech();
        });
    </script>
</body>
</html>
"""

# ==========================================
# 3. STREAMLIT HTML RENDER CONTAINER
# ==========================================
# ตั้งค่าความสูงให้พอดี และเปิดระบบ Scrolling เผื่อหน้าจอมือถือเล็กพิเศษ
st.components.v1.html(web_content, height=1140, scrolling=True)
