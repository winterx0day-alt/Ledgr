import streamlit as st

# ==========================================
# 1. INITIAL APP CONFIGURATION
# ==========================================
st.set_page_config(
    page_title="เครื่องมือเช็กความพร้อมก่อนผ่อนสินค้า (เกณฑ์ 20%)",
    page_icon="💳",
    layout="wide"  
)

# ซ่อนแผงควบคุมและส่วนหัว/ท้ายดั้งเดิมของ Streamlit เพื่อความคลีนสูงสุด
st.markdown("""
    <style>
    #MainMenu, footer, header { visibility: hidden; }
    [data-testid="stAppViewContainer"] {
        padding: 0px !important;
        background: linear-gradient(135deg, #f0f4ff 0%, #e6eefc 100%) !important;
    }
    [data-testid="stMainBlockContainer"] {
        max-width: 1040px !important;
        margin: 0 auto !important;
        padding: 1rem !important;
    }
    iframe {
        border-radius: 24px;
    }
    </style>
""", unsafe_allow_html=True)


# ==========================================
# 2. PURE WEB CORE EMBEDDED IN PYTHON
# ==========================================
web_content = """
<!DOCTYPE html>
<html lang="th">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Thai:wght@300;400;500;600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
    
    <script src="https://cdn.tailwindcss.com"></script>
    
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">

    <style>
        body {
            font-family: 'Inter', 'IBM Plex Sans Thai', sans-serif;
            background: transparent;
        }
        .glass-card {
            background: rgba(255, 255, 255, 0.9);
            backdrop-filter: blur(8px);
            border: 1px solid rgba(255, 255, 255, 0.7);
        }
        input::-webkit-outer-spin-button,
        input::-webkit-inner-spin-button {
            -webkit-appearance: none;
            margin: 0;
        }
    </style>
</head>
<body class="text-[#1F2B6C] antialiased">

    <div class="max-w-[1000px] mx-auto px-1 py-4">
        
        <div class="flex flex-col md:flex-row justify-between items-center gap-8 mb-10">
            <div class="w-full md:w-3/5 text-left z-10">
                <h1 class="text-3xl md:text-4xl font-bold tracking-tight mb-2 text-[#1F2B6C] leading-tight">
                    เครื่องมือ<br>เช็กความพร้อม<br>ก่อนผ่อนสินค้า
                    <span class="inline-block bg-[#FFC533] text-[#1F2B6C] text-sm font-semibold px-3 py-1 rounded-full align-middle ml-2 shadow-sm">เกณฑ์ 20%</span>
                </h1>
                <p class="text-[#4F7CFF] text-base md:text-lg font-normal mt-4 mb-6">
                    คำนวณง่าย รู้ผลไว วางแผนการเงินได้อย่างมั่นใจ<br>สำหรับเด็กจบใหม่และมนุษย์เงินเดือน
                </p>
                <div class="inline-flex items-center gap-3 bg-white/70 border border-blue-100 rounded-xl px-4 py-2.5 text-xs text-blue-600 font-medium">
                    <span>💡</span>
                    <span><strong>เกณฑ์ปลอดภัย:</strong> ค่างวดรวมไม่เกิน 20% ของรายได้ต่อเดือน</span>
                </div>
            </div>
            
            <div class="w-full md:w-2/5 flex justify-center relative">
                <div class="absolute w-48 h-48 bg-blue-300/20 rounded-full blur-3xl -z-10"></div>
                <svg class="w-56 h-56 drop-shadow-xl" viewBox="0 0 200 200" fill="none" xmlns="http://www.w3.org/2000/svg">
                    <rect x="20" y="40" width="160" height="110" rx="12" fill="#1F2B6C" />
                    <rect x="30" y="55" width="140" height="85" rx="6" fill="#4F7CFF" />
                    <path d="M40 120 L70 90 L110 110 L160 70" stroke="#FFC533" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" />
                    <circle cx="160" cy="70" r="6" fill="#16C784" />
                    <circle cx="70" cy="90" r="4" fill="#FFF" />
                    <circle cx="110" cy="110" r="4" fill="#FFF" />
                    <rect x="50" y="160" width="100" height="10" rx="5" fill="#16C784" />
                    <circle cx="35" cy="165" r="12" fill="#FFC533" />
                    <text x="31" y="170" fill="#1F2B6C" font-family="Arial" font-size="14" font-weight="bold">$</text>
                </svg>
            </div>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-6 items-start mb-10">
            
            <div class="glass-card rounded-3xl p-6 md:p-8 shadow-xl shadow-blue-900/5">
                <div class="flex items-center gap-2 mb-6 border-b border-gray-100 pb-3">
                    <i class="fa-solid fa-user text-[#4F7CFF] text-lg"></i>
                    <h2 class="text-lg font-semibold text-[#1F2B6C]">ข้อมูลของคุณ</h2>
                </div>
                
                <div class="space-y-5">
                    <div>
                        <label class="block text-sm font-medium text-[#1F2B6C] mb-2">รายได้ต่อเดือน (บาท)</label>
                        <div class="relative flex items-center">
                            <input type="number" id="inputIncome" value="18000" class="w-full bg-white border border-gray-200 rounded-xl px-4 py-3 text-sm focus:outline-none focus:border-[#4F7CFF] focus:ring-2 focus:ring-blue-100 transition-all text-[#1F2B6C] font-medium">
                            <i class="fa-solid fa-id-card absolute right-4 text-blue-400"></i>
                        </div>
                    </div>
                    
                    <div>
                        <label class="block text-sm font-medium text-[#1F2B6C] mb-2">ราคาเต็มของสินค้า (บาท)</label>
                        <div class="relative flex items-center">
                            <input type="number" id="inputPrice" value="25000" class="w-full bg-white border border-gray-200 rounded-xl px-4 py-3 text-sm focus:outline-none focus:border-[#4F7CFF] focus:ring-2 focus:ring-blue-100 transition-all text-[#1F2B6C] font-medium">
                            <i class="fa-solid fa-tag absolute right-4 text-blue-400"></i>
                        </div>
                    </div>
                    
                    <div>
                        <label class="block text-sm font-medium text-[#1F2B6C] mb-2">ภาระผ่อนที่มีอยู่ต่อเดือน (บาท)</label>
                        <div class="relative flex items-center">
                            <input type="number" id="inputExisting" value="0" class="w-full bg-white border border-gray-200 rounded-xl px-4 py-3 text-sm focus:outline-none focus:border-[#4F7CFF] focus:ring-2 focus:ring-blue-100 transition-all text-[#1F2B6C] font-medium">
                            <i class="fa-solid fa-chart-pie absolute right-4 text-blue-400"></i>
                        </div>
                    </div>
                    
                    <div>
                        <label class="block text-sm font-medium text-[#1F2B6C] mb-2">จำนวนเดือนที่ต้องการผ่อน</label>
                        <select id="inputMonths" class="w-full bg-white border border-gray-200 rounded-xl px-4 py-3 text-sm focus:outline-none focus:border-[#4F7CFF] focus:ring-2 focus:ring-blue-100 transition-all text-[#1F2B6C] font-medium appearance-none">
                            <option value="3">3 เดือน</option>
                            <option value="6">6 เดือน</option>
                            <option value="10" selected>10 เดือน</option>
                            <option value="12">12 เดือน</option>
                            <option value="18">18 เดือน</option>
                            <option value="24">24 เดือน</option>
                            <option value="36">36 เดือน</option>
                        </select>
                    </div>

                    <button id="calcBtn" class="w-full bg-[#1F2B6C] hover:bg-[#151e4b] text-white py-3.5 rounded-xl font-medium transition-all shadow-md shadow-blue-900/10 flex items-center justify-center gap-2 mt-2 cursor-pointer">
                        <i class="fa-solid fa-calculator"></i> คำนวณความพร้อม
                    </button>
                    
                    <div class="bg-blue-50/50 border border-blue-100/50 rounded-xl p-3 flex items-center gap-3 text-xs text-blue-500">
                        <i class="fa-regular fa-circle-check text-sm"></i>
                        <span>การคำนวณนี้เป็นการผ่อนแบบ 0% เพื่อใช้ประเมินเบื้องต้นเท่านั้น</span>
                    </div>
                </div>
            </div>

            <div class="glass-card rounded-3xl p-6 md:p-8 shadow-xl shadow-blue-900/5 flex flex-col justify-between h-full min-h-[515px]">
                <div>
                    <div class="flex items-center gap-2 mb-6 border-b border-gray-100 pb-3">
                        <i class="fa-solid fa-chart-simple text-[#4F7CFF] text-lg"></i>
                        <h2 class="text-lg font-semibold text-[#1F2B6C]">ผลการประเมิน</h2>
                    </div>

                    <div id="statusBox" class="bg-[#E6F9F0] border border-[#16C784]/30 rounded-2xl p-4 flex items-center gap-4 mb-6">
                        <div id="statusIcon" class="w-12 h-12 bg-[#16C784] text-white rounded-full flex items-center justify-center text-xl shrink-0">
                            <i class="fa-solid fa-check"></i>
                        </div>
                        <div>
                            <h3 id="statusTitle" class="text-lg font-bold text-[#16C784]">ปลอดภัย!</h3>
                            <p id="statusDesc" class="text-xs text-gray-500 font-medium">คุณสามารถผ่อนชิ้นนี้ได้</p>
                        </div>
                    </div>

                    <div class="space-y-4 mb-6">
                        <div class="flex items-center gap-4 border-b border-gray-50 pb-3">
                            <div class="w-10 h-10 bg-amber-50 text-amber-500 rounded-xl flex items-center justify-center text-lg"><i class="fa-solid fa-credit-card"></i></div>
                            <div>
                                <span class="block text-xs text-gray-400 font-medium">ค่างวดต่อเดือน (เฉพาะสินค้าชิ้นนี้)</span>
                                <span id="resNewInstallment" class="text-lg font-bold text-[#1F2B6C]">฿2,500.00</span>
                            </div>
                        </div>
                        <div class="flex items-center gap-4 border-b border-gray-50 pb-3">
                            <div class="w-10 h-10 bg-blue-50 text-blue-500 rounded-xl flex items-center justify-center text-lg"><i class="fa-solid fa-chart-pie"></i></div>
                            <div>
                                <span class="block text-xs text-gray-400 font-medium">ภาระผ่อนรวมทั้งหมดต่อเดือน</span>
                                <span id="resTotalBurden" class="text-lg font-bold text-[#1F2B6C]">฿2,500.00</span>
                            </div>
                        </div>
                        <div class="flex items-center gap-4">
                            <div class="w-10 h-10 bg-emerald-50 text-emerald-500 rounded-xl flex items-center justify-center text-lg"><i class="fa-solid fa-percent"></i></div>
                            <div>
                                <span class="block text-xs text-gray-400 font-medium">คิดเป็นสัดส่วน</span>
                                <span id="resRatio" class="text-lg font-bold text-[#16C784]">13.89%</span>
                                <span class="text-xs text-gray-400 ml-1">ของรายได้ต่อเดือน</span>
                            </div>
                        </div>
                    </div>

                    <div class="relative pt-4 pb-2">
                        <div class="h-2 bg-gray-100 rounded-full w-full overflow-hidden relative">
                            <div id="progressBarFill" class="h-full bg-[#16C784] transition-all duration-500" style="width: 13.89%;"></div>
                        </div>
                        <div class="absolute top-2 left-[20%] -translate-x-1/2 flex flex-col items-center">
                            <div class="w-1.5 h-4 bg-gray-300 rounded-full z-10"></div>
                            <span class="text-[10px] text-gray-400 font-semibold mt-1">20% เกณฑ์ปลอดภัย</span>
                        </div>
                        <div class="flex justify-between text-[10px] text-gray-400 font-medium mt-2">
                            <span>0%</span>
                            <span>100%</span>
                        </div>
                    </div>
                </div>

                <div class="bg-amber-50 border border-amber-200/60 rounded-xl p-3.5 flex items-start gap-3 text-xs text-amber-700 mt-4">
                    <i class="fa-solid fa-triangle-exclamation text-base mt-0.5 text-amber-500 shrink-0"></i>
                    <p class="leading-relaxed"><strong>คำแนะนำ:</strong> มนุษย์เงินเดือนมือใหม่ไม่ควรมีภาระผ่อนสินค้าฟุ่มเฟือยรวมกันเกิน 20% ของรายได้ต่อเดือน</p>
                </div>
            </div>
        </div>

        <div class="mb-10">
            <div class="flex items-center gap-2 mb-4">
                <i class="fa-solid fa-star text-amber-400"></i>
                <h3 class="text-base font-semibold text-[#1F2B6C]">เคล็ดลับการผ่อนอย่างชาญฉลาด</h3>
            </div>
            
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
                <div class="bg-[#E6F9F0] border border-[#16C784]/10 rounded-2xl p-4 flex gap-3 items-start shadow-sm">
                    <div class="w-10 h-10 bg-[#16C784] text-white rounded-xl flex items-center justify-center shrink-0 text-base shadow-sm"><i class="fa-solid fa-wallet"></i></div>
                    <div>
                        <h4 class="text-sm font-bold text-[#1F2B6C] mb-1">ผ่อนให้น้อย</h4>
                        <p class="text-[11px] text-gray-500 leading-normal">พยายามให้ค่างวดรวมไม่เกิน 20% ของรายได้ต่อเดือน</p>
                    </div>
                </div>
                <div class="bg-[#EBF3FF] border border-blue-100/40 rounded-2xl p-4 flex gap-3 items-start shadow-sm">
                    <div class="w-10 h-10 bg-[#4F7CFF] text-white rounded-xl flex items-center justify-center shrink-0 text-base shadow-sm"><i class="fa-solid fa-calendar-days"></i></div>
                    <div>
                        <h4 class="text-sm font-bold text-[#1F2B6C] mb-1">เลือกผ่อนนานขึ้น</h4>
                        <p class="text-[11px] text-gray-500 leading-normal">การผ่อนนานขึ้นจะช่วยลดค่างวดต่อเดือนให้น้อยลงได้</p>
                    </div>
                </div>
                <div class="bg-[#FFF9E6] border border-amber-100/40 rounded-2xl p-4 flex gap-3 items-start shadow-sm">
                    <div class="w-10 h-10 bg-[#FFC533] text-[#1F2B6C] rounded-xl flex items-center justify-center shrink-0 text-base shadow-sm"><i class="fa-solid fa-coins"></i></div>
                    <div>
                        <h4 class="text-sm font-bold text-[#1F2B6C] mb-1">เก็บเงินดาวน์เพิ่ม</h4>
                        <p class="text-[11px] text-gray-500 leading-normal">การมีเงินดาวน์ช่วยลดภาระผ่อนและดอกเบี้ยในอนาคต</p>
                    </div>
                </div>
                <div class="bg-[#FFF0F0] border border-red-100/40 rounded-2xl p-4 flex gap-3 items-start shadow-sm">
                    <div class="w-10 h-10 bg-[#FF4D4D] text-white rounded-xl flex items-center justify-center shrink-0 text-base shadow-sm"><i class="fa-solid fa-bullseye"></i></div>
                    <div>
                        <h4 class="text-sm font-bold text-[#1F2B6C] mb-1">ซื้อเท่าที่จำเป็น</h4>
                        <p class="text-[11px] text-gray-500 leading-normal">ซื้อเฉพาะสิ่งที่จำเป็น ไม่สร้างภาระให้ตัวเองในอนาคต</p>
                    </div>
                </div>
            </div>
        </div>

        <footer class="border-t border-blue-100/50 pt-4 mt-8 flex flex-col sm:flex-row items-center justify-between gap-4 text-xs text-blue-500/80 font-medium">
            <div class="flex items-center gap-2">
                <i class="fa-solid fa-circle-info"></i>
                <span>วางแผนการเงินวันนี้ เพื่ออนาคตที่มั่นคงของคุณ</span>
            </div>
            <div class="flex gap-2">
                <div class="w-8 h-4 bg-[#FFC533] rounded-sm"></div>
                <div class="w-8 h-4 bg-[#16C784] rounded-sm"></div>
                <div class="w-8 h-4 bg-[#4F7CFF] rounded-sm"></div>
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
                statusBox.className = "bg-[#E6F9F0] border border-[#16C784]/30 rounded-2xl p-4 flex items-center gap-4 mb-6";
                statusIcon.className = "w-12 h-12 bg-[#16C784] text-white rounded-full flex items-center justify-center text-xl shrink-0";
                statusIcon.innerHTML = '<i class="fa-solid fa-check"></i>';
                statusTitle.innerText = "ปลอดภัย!";
                statusTitle.className = "text-lg font-bold text-[#16C784]";
                statusDesc.innerText = "คุณสามารถผ่อนชิ้นนี้ได้";
                resRatio.className = "text-lg font-bold text-[#16C784]";
                progressBarFill.className = "h-full bg-[#16C784] transition-all duration-500";
            } else {
                statusBox.className = "bg-[#FFF0F0] border border-[#FF4D4D]/30 rounded-2xl p-4 flex items-center gap-4 mb-6";
                statusIcon.className = "w-12 h-12 bg-[#FF4D4D] text-white rounded-full flex items-center justify-center text-xl shrink-0";
                statusIcon.innerHTML = '<i class="fa-solid fa-xmark"></i>';
                statusTitle.innerText = "อันตราย!";
                statusTitle.className = "text-lg font-bold text-[#FF4D4D]";
                statusDesc.innerText = "ค่างวดสูงเกินเกณฑ์ 20% แนะนำให้เก็บเงินดาวน์เพิ่ม";
                resRatio.className = "text-lg font-bold text-[#FF4D4D]";
                progressBarFill.className = "h-full bg-[#FF4D4D] transition-all duration-500";
            }
        }

        // ใช้ EventListener มัดรวมเพื่อให้ทำงานร่วมกับ Tailwind และ Iframe ของ Streamlit ได้อย่างราบรื่น
        document.addEventListener("DOMContentLoaded", function() {
            // ผูกฟังก์ชันเข้ากับปุ่มกดและช่องรับแรงกดอินพุตแบบไร้รอยต่อ
            document.getElementById('inputIncome').addEventListener('input', calculateFintech);
            document.getElementById('inputPrice').addEventListener('input', calculateFintech);
            document.getElementById('inputExisting').addEventListener('input', calculateFintech);
            document.getElementById('inputMonths').addEventListener('change', calculateFintech);
            document.getElementById('calcBtn').addEventListener('click', calculateFintech);
            
            // สั่งคำนวณทันทีเมื่อโหลดเสร็จ
            calculateFintech();
        });
    </script>
</body>
</html>
"""

# ==========================================
# 3. STREAMLIT HTML RENDER CONTAINER
# ==========================================
# แก้ไขจาก scroller=False เป็น scrolling=False เพื่อป้องกันบั๊กคำสั่งพารามิเตอร์ของ Streamlit
st.components.v1.html(web_content, height=1050, scrolling=False)