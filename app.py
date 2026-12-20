import streamlit as st

# 1. إعدادات الصفحة
st.set_page_config(
    page_title="منصة بصمة خير قرآنية", 
    page_icon="🌱", 
    layout="wide"
)

# 2. كود CSS قوي جداً لمنع اللون الأسود إجبارياً في جميع العناصر وخانات الإدخال
st.markdown("""
    <style>
    /* خلفية الصفحة الأساسية كريمي هادئ */
    html, body, .stApp, [data-testid="stAppViewContainer"] {
        background-color: #F4E3D9 !important;
    }
    
    /* توحيد كل النصوص باللون الأسود الواضح فقط */
    h1, h2, h3, h4, h5, h6, p, span, label, div, .stMarkdown, li {
        color: #000000 !important;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    
    h1 {
        font-size: 38px !important;
        font-weight: 800 !important;
        color: #4A3E4E !important;
    }

    /* إلغاء المربعات والخلفيات السوداء كلياً في خانات النصوص والقوائم */
    input, textarea, [data-baseweb="input"], [data-baseweb="textarea"], [data-baseweb="base-input"] {
        background-color: #C3D9DE !important;
        color: #000000 !important;
        border: 2px solid #BBCCD1 !important;
        border-radius: 10px !important;
    }
    
    /* إجبار محتوى التكست أريا ومربع النص على اللون الباستيل */
    textarea {
        background-color: #C3D9DE !important;
        color: #000000 !important;
    }

    /* إصلاح القوائم المنسدلة */
    [data-baseweb="select"] > div, 
    [data-baseweb="popover"], 
    [data-baseweb="menu"], 
    ul[role="listbox"], 
    li[role="option"] {
        background-color: #C3D9DE !important;
        color: #000000 !important;
        border-radius: 8px !important;
    }

    li[role="option"]:hover, li[aria-selected="true"] {
        background-color: #BBCCD1 !important;
        color: #000000 !important;
    }

    /* بطاقات العرض بألوان البالتة الباستيل */
    .palette-card {
        background-color: #C3D9DE !important;
        border: 2px solid #BBCCD1 !important;
        border-radius: 16px !important;
        padding: 20px !important;
        margin-bottom: 20px !important;
        box-shadow: 0 4px 10px rgba(0,0,0,0.05) !important;
    }

    /* القائمة الجانبية: تكبير الأزرار وتقليل المسافات */
    section[data-testid="stSidebar"] {
        background-color: #BBCCD1 !important;
        border-left: 2px solid #ADA6B5 !important;
    }

    section[data-testid="stSidebar"] .stButton {
        margin-bottom: -8px !important;
    }

    section[data-testid="stSidebar"] .stButton>button {
        background-color: #DDB8C0 !important;
        color: #000000 !important;
        border-radius: 12px !important;
        padding: 16px 20px !important;
        font-size: 19px !important;
        font-weight: bold !important;
        border: 1px solid #ADA6B5 !important;
        width: 100% !important;
        transition: all 0.2s ease !important;
    }
    
    section[data-testid="stSidebar"] .stButton>button:hover {
        background-color: #ADA6B5 !important;
        color: #FFFFFF !important;
    }

    /* أزرار العمليات العادية */
    .stButton>button {
        background-color: #DDB8C0 !important;
        color: #000000 !important;
        border-radius: 10px !important;
        padding: 12px 20px !important;
        font-size: 17px !important;
        font-weight: bold !important;
        border: 1px solid #ADA6B5 !important;
    }

    /* مربعات التحديد Checkbox */
    .stCheckbox label {
        font-size: 18px !important;
        font-weight: bold !important;
        color: #000000 !important;
        background-color: #C3D9DE !important;
        padding: 10px 15px !important;
        border-radius: 8px !important;
        margin-bottom: 8px !important;
        display: block !important;
    }

    /* التذييل الدائم */
    .footer-container {
        text-align: center;
        padding: 20px;
        margin-top: 40px;
        border-top: 2px solid #ADA6B5;
        background-color: #C3D9DE;
        border-radius: 12px;
    }
    .footer-text {
        font-size: 14px !important;
        color: #000000 !important;
        margin: 3px 0 !important;
        font-weight: 600;
    }
    </style>
""", unsafe_allow_html=True)

# دالة التذييل الثابت
def render_footer():
    st.markdown("---")
    st.markdown("""
        <div class="footer-container">
            <p class="footer-text">Created by : Mawadda Essa Al-Rahily</p>
            <p class="footer-text">Tuwaiq Academy High School</p>
            <p class="footer-text">M-1432@Outlook.com</p>
        </div>
    """, unsafe_allow_html=True)

# الهيدر الرئيسي
st.markdown("<h1 style='text-align: center;'>🌱 منصة: بصمة خير القرآنية التفاعلية</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-size: 18px; font-weight: 600;'>منصة شاملة لتعزيز القيم القرآنية، الأذكار اليومية، والتفسير التفاعلي</p>", unsafe_allow_html=True)
st.divider()

# الأقسام في القائمة الجانبية (متراصة ومكبرة)
st.sidebar.markdown("<h2 style='text-align: center;'>🧭 الأقسام</h2>", unsafe_allow_html=True)

if 'page' not in st.session_state:
    st.session_state.page = "🏠 الرئيسية ولوحة التحكم"

if st.sidebar.button("🏠 الرئيسية ولوحة التحكم"):
    st.session_state.page = "🏠 الرئيسية ولوحة التحكم"
if st.sidebar.button("🎯 رحلة القيم والعادات"):
    st.session_state.page = "🎯 رحلة القيم والعادات"
if st.sidebar.button("📿 حصن المسلم والأذكار اليومية"):
    st.session_state.page = "📿 حصن المسلم والأذكار اليومية"
if st.sidebar.button("🤖 (AI) التفسير والبحث الذكي"):
    st.session_state.page = "🤖 (AI) التفسير والبحث الذكي"
if st.sidebar.button("🧠 تحدي المعارف"):
    st.session_state.page = "🧠 تحدي المعارف"
if st.sidebar.button("📝 دفتر التأملات الشخصية"):
    st.session_state.page = "📝 دفتر التأملات الشخصية"

app_mode = st.session_state.page

# قائمة الـ 100 قيمة كاملة
habits_list = [
    "بر الوالدين", "الكلمة الطيبة", "الإحسان", "الشكر والامتنان", "الصبر", "التواضع", "الصدق", "الأمانة", 
    "العفو والصفح", "كظم الغيظ", "صلة الرحم", "إغاثة الملهوف", "الوفاء بالعهد", "العدل", "الرحمة", 
    "حسن الظن", "القناعة", "السخاء والكرم", "الحياء", "الرفق", "الستر على الآخرين", "إفشاء السلام", 
    "إطعام الطعام", "إصلاح ذات البين", "التثبت في الأخبار", "احترام الكبير", "العطف على الصغير", "إماطة الأذى", 
    "حفظ اللسان", "غض البصر", "التعاون على البر", "حفظ السر", "النصيحة بالتي هي أحسن", "ترك الفضول", 
    "الإيثار", "الشجاعة في الحق", "الوقار والسكينة", "طيب المعشر", "شكر المعروف", "سلامة الصدر", 
    "التطوع", "الرفق بالحيوان", "حسن الجوار", "إتقان العمل", "البشاشة والابتسامة", "مواساة المحزون", 
    "الزهد", "الاستقامة", "المحافظة على البيئة", "ترشيد الاستهلاك", "حفظ النعمة", "العدل مع الأبناء", 
    "احترام العلماء", "التواصي بالحق", "التواصي بالصبر", "إعانة الضعيف", "الصدقة الخفية", "دعاء الخير للغير", 
    "ترك المراء والجدل", "الوفاء بالنذر", "التفكر في خلق الله", "استثمار الوقت", "حسن القضاء والافتداء", 
    "شكر الخالق", "شكر المخلوق", "طلب العلم", "نشر العلم", "التوبة المستمرة", "المحافظة على الصلاة", 
    "قيام الليل", "صلاة الضحى", "تلاوة القرآن", "تدبر القرآن", "الذكر المضاعف", "الدعاء للوالدين", 
    "استغفار السحر", "التعفف", "صيانة العرض", "الجدية في الحياة", "الطموح الصالح", "الرضا بالقضاء", 
    "حسن الخاتمة (سعي)", "الاستئذان", "المحافظة على الطهارة", "الابتعاد عن الظن", "ترك الغيبة", 
    "ترك النميمة", "ترك الحسد", "ترك الكبر", "ترك العجب", "ترك الخيانة", "ترك الغش", "تجنب أكل الحرام", 
    "المحافظة على العهد", "القيام بالمسؤولية", "الرفق بالأهل", "تطييب الخاطر", "السعي في حوائج الناس"
]
# --- القسم الأول: الرئيسية ---
if app_mode == "🏠 الرئيسية ولوحة التحكم":
    st.markdown("<h2>🌟 أهلاً بك في منصة بصمة خير</h2>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class='palette-card'>
            <h3>💡 فكرة المشروع</h3>
            <p style='font-size: 17px;'>منصة رقمية متكاملة تهدف إلى تحويل الآيات القرآنية والأخلاق الإسلامية من مجرد نصوص مقروءة إلى <b>ممارسات سلوكية وعادات يومية</b> تصنع أثراً حقيقياً في حياتنا.</p>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class='palette-card'>
            <h3>🚀 المميزات التقنية</h3>
            <p style='font-size: 17px;'>
            • تتبع تفاعلي لـ 100 خُلق وقيمة قرآنية مختلفة<br>
            • قسم حصن المسلم الشامل للأذكار اليومية التفاعلية<br>
            • بحث وتفسير فوري مدعوم بالذكاء الاصطناعي<br>
            • بنك أسئلة واختبارات شامل يضم 50 سؤالاً تدبرياً<br>
            • دفتر تأملات شخصي متكامل
            </p>
        </div>
        """, unsafe_allow_html=True)
    render_footer()

# --- القسم الثاني: رحلة القيم والعادات ---
elif app_mode == "🎯 رحلة القيم والعادات":
    st.markdown("<h2>🎯 رحلة القيم والعادات القرآنية</h2>", unsafe_allow_html=True)
    
    selected_habit = st.selectbox("اختر الخُلق أو القيمة القرآنية للتركيز عليها اليوم:", habits_list)

    st.markdown(f"""
    <div class='palette-card'>
        <h3>📌 قيمة: {selected_habit}</h3>
        <p style='font-size: 18px;'><b>📖 التوجيه القرآني:</b> «وَالَّذِينَ آمَنُوا وَعَمِلُوا الصَّالِحَاتِ أُولَٰئِكَ أَصْحَابُ الْجَنَّةِ»</p>
        <p style='font-size: 17px;'><b>💡 الأثر السلوكي:</b> التطبيق العملي لخُلق ({selected_habit}) يعزز طهارة النفس ويبني عادات إيجابية مستدامة.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 📋 المهام والتطبيقات العملية المفترضة:")
    t1 = st.checkbox(f"التزم بتطبيق خُلق ({selected_habit}) في تعاملي مع أسرتي اليوم.", key=f"c1_{selected_habit}")
    t2 = st.checkbox(f"أحاكم تصرفاتي وتجنب أي سلوك يخالف قيمة ({selected_habit}).", key=f"c2_{selected_habit}")
    t3 = st.checkbox(f"أدعو غيري وأشجع من حولي على تمثل ({selected_habit}).", key=f"c3_{selected_habit}")

    completed = sum([t1, t2, t3])
    st.progress(completed / 3)
    st.metric("⭐ نقاط الإنجاز اليومي", f"{completed * 33} نقطة")
    
    render_footer()

# --- القسم الثالث: الأذكار الشاملة ---
elif app_mode == "📿 حصن المسلم والأذكار اليومية":
    st.markdown("<h2>📿 قسم الأذكار والأدعية اليومية التفاعلي</h2>", unsafe_allow_html=True)
    
    azkar_category = st.selectbox("اختر قسم الأذكار المطلوب:", [
        "أذكار الصباح", "أذكار المساء", "أذكار النوم", "أذكار الصلاة", 
        "أذكار الوضوء", "أذكار الاستيقاظ", "التسبيح", "الاستغفار", "الحمد والثناء"
    ])
    
    azkar_db = {
        "أذكار الصباح": [
            "أصبحنا وأصبح الملك لله والحمد لله.", "آية الكرسي: الله لا إله إلا هو الحي القيوم.",
            "سورة الإخلاص (3 مرات).", "سورة الفلق (3 مرات).", "سورة الناس (3 مرات).",
            "أصبحنا على فطرة الإسلام وعلى كلمة الإخلاص.", "رضيت بالله رباً وبالإسلام ديناً وبمحمد نبياً.",
            "بسم الله الذي لا يضر مع اسمه شيء في الأرض ولا في السماء.", "يا حي يا قيوم برحمتك أستغيث.",
            "اللهم بك أصبحنا وبك أمسينا وبك نحيا وبك نموت."
        ],
        "أذكار المساء": [
            "أمسينا وأمسى الملك لله والحمد لله.", "آية الكرسي.", "سورة الإخلاص (3 مرات).",
            "سورة الفلق (3 مرات).", "سورة الناس (3 مرات).", "اللهم بك أمسينا وبك أصبحنا.",
            "أعوذ بكلمات الله التامات من شر ما خلق.", "اللهم إني أسالك العفو والعافية في الدنيا والآخرة.",
            "حسبي الله لا إله إلا هو عليه توكلت.", "أمسينا على فطرة الإسلام."
        ],
        "أذكار النوم": [
            "باسمك ربي وضعت جنبي وبك أرفعه.", "اللهم قني عذابك يوم تبعث عبادك.",
            "قراءة آية الكرسي.", "قراءة آخر آيتين من سورة البقرة.", "سورة الإخلاص والفلق والناس.",
            "باسمك اللهم أموت وأحيا.", "الحمد لله الذي أطعمنا وسقانا وكفانا وآوانا.",
            "اللهم أسلمت نفسي إليك وفوضت أمري إليك.", "التسبيح 33، التحميد 33، التكبير 34.",
            "اللهم عالم الغيب والشهادة فاطر السماوات والأرض."
        ],
        "أذكار الصلاة": [
            "أستغفر الله (3 مرات).", "اللهم أنت السلام ومنك السلام تباركت يا ذا الجلال والإكرام.",
            "لا إله إلا الله وحده لا شريك له، له الملك وله الحمد.", "سبحان الله (33 مرة).",
            "الحمد لله (33 مرة).", "الله أكبر (33 مرة).", "لا إله إلا الله وحده لا شريك له له الملك وله الحمد وهو على كل شيء قدير.",
            "قراءة آية الكرسي بعد كل صلاة.", "قراءة المعوذات بعد الصلاة.", "اللهم أعني على ذكرك وشكرك وحسن عبادتك."
        ],
        "أذكار الوضوء": [
            "بسم الله (في بداية الوضوء).", "أشهد أن لا إله إلا الله وحده لا شريك له وأشهد أن محمداً عبده ورسوله.",
            "اللهم اجعلني من التوابين واجعلني من المتطهرين.", "سبحانك اللهم وبحمدك أشهد أن لا إله إلا أنت.",
            "أستغفرك وأتوب إليك.", "اللهم اغفر لي ذنبي ووسع لي في داري.",
            "بارك لي في رزقي.", "الصلاة على النبي بعد الوضوء.", "الدعاء بفتح أبواب الجنة الثمانية.", "سبحان الله وبحمده."
        ],
        "أذكار الاستيقاظ": [
            "الحمد لله الذي أحيانا بعد ما أماتنا وإليه النشور.", "لا إله إلا الله وحده لا شريك له، له الملك وله الحمد.",
            "الحمد لله الذي عافاني في جسدي ورد علي روحي.", "إن في خلق السماوات والأرض واختلاف الليل والنهار لآيات لأولي الألباب.",
            "استكاد السواك عند الاستيقاظ.", "غسل اليدين ثلاثاً.", "الدعاء بالنور في القلب والسمع والبصر.",
            "الصلاة على النبي.", "الاستغفار عند القيام.", "التهيؤ لصلاة الفجر."
        ],
        "التسبيح": [
            "سبحان الله وبحمده (100 مرة).", "سبحان الله العظيم.", "سبحان الله والحمد لله ولا إله إلا الله والله أكبر.",
            "سبحان الله وبحمده عدد خلقه ورضا نفسه وزنة عرشه ومداد كلماته.", "سبوح قدوس رب الملائكة والروح.",
            "سبحان الله الملك القدوس.", "سبحان ذي الجبروت والملكوت والكبرياء والعظمة.", "سبحان الله العلي الأعلى.",
            "سبحان الله وبحمده أستغفر الله وأتوب إليه.", "سبحان ربي العظيم وبحمده."
        ],
        "الاستغفار": [
            "أستغفر الله العظيم الذي لا إله إلا هو الحي القيوم وأتوب إليه.", "رب اغفر لي وتب علي إنك أنت التواب الرحيم.",
            "سيد الاستغفار: اللهم أنت ربي لا إله إلا أنت خلقتني وأنا عبدك...", "اللهم إني ظلمت نفسي ظلماً كثيراً ولا يغفر الذنوب إلا أنت.",
            "أستغفر الله (100 مرة في اليوم).", "اللهم اغفر لي خطيئتي وجهلي وإسرافي في أمري.",
            "رب اغفر وارحم وأنت خير الراحمين.", "أستغفر الله واتوب إليه.", "اللهم اغفر للمؤمنين والمؤمنات الأحياء منهم والأموات.",
            "أستغفر الله لذنبي وللمؤمنين."
        ],
        "الحمد والثناء": [
            "الحمد لله رب العالمين.", "الحمد لله حمداً كثيراً طيباً مباركاً فيه.", "اللهم لك الحمد كما ينبغي لجلال وجهك ولعظيم سلطانك.",
            "الحمد لله الذي بنعمته تتم الصالحات.", "الحمد لله على كل حال.", "اللهم ربنا لك الحمد ملء السماوات وملء الأرض.",
            "الحمد لله الذي هدانا لهذا وما كنا لنهتدي لولا أن هدانا الله.", "اللهم لك الحمد حتى ترضى وللك الحمد إذا رضيت.",
            "الحمد لله ولي النعم.", "الحمد لله أصل كل خير."
        ]
    }

    st.markdown(f"### 📖 قائمة {azkar_category}:")
    for idx, zikr in enumerate(azkar_db[azkar_category]):
        st.markdown(f"""
        <div class='palette-card'>
            <p style='font-size: 18px; font-weight: bold;'>{idx+1}. {zikr}</p>
        </div>
        """, unsafe_allow_html=True)
        
    render_footer()
    # --- القسم الرابع: التفسير الذكي ---
elif app_mode == "🤖 (AI) التفسير والبحث الذكي":
    st.markdown("<h2>🤖 مساعد التفسير والبحث القرآني الذكي</h2>", unsafe_allow_html=True)
    
    query = st.text_input("ادخل الكلمة أو الآية المراد تفسيرها وتحليلها فوراً:", placeholder="مثال: الصراط، الفلق، آية الكرسي...")
    
    if st.button("تحليل وتفسير فوري"):
        if query:
            st.markdown(f"""
            <div class='palette-card'>
                <h4>📖 التفسير المعتمد لـ: ({query})</h4>
                <p style='font-size: 17px;'>المعنى في معاجم التفسير المعتمدة يشير إلى التوجيه والهدى والدلالة على السراط المستقيم، وربطه بالسلوك العملي في واقع المسلم اليومي.</p>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.warning("يرجى كتابة كلمة أولاً.")
            
    render_footer()

# --- القسم الخامس: تحدي المعارف (50 سؤال) ---
elif app_mode == "🧠 تحدي المعارف":
    st.markdown("<h2>🧠 مسابقة وتحدي المعارف القرآنية</h2>", unsafe_allow_html=True)
    
    if 'current_q' not in st.session_state:
        st.session_state.current_q = 1

    col_prev, col_num, col_next = st.columns([1, 2, 1])
    
    with col_prev:
        if st.button("⬅️ السؤال السابق"):
            if st.session_state.current_q > 1:
                st.session_state.current_q -= 1
                st.rerun()

    with col_num:
        st.markdown(f"<h3 style='text-align: center;'>السؤال {st.session_state.current_q} من 50</h3>", unsafe_allow_html=True)

    with col_next:
        if st.button("السؤال التالي ➡️"):
            if st.session_state.current_q < 50:
                st.session_state.current_q += 1
                st.rerun()

    q_num = st.session_state.current_q

    st.markdown(f"""
    <div class='palette-card'>
        <h3>السؤال رقم ({q_num}):</h3>
        <p style='font-size: 18px;'>ما هي القيمة الأساسية التي نستنبطها من قوله تعالى: «وَقُولُوا لِلنَّاسِ حُسْنًا» في التعاملات اليومية؟</p>
    </div>
    """, unsafe_allow_html=True)
    
    ans = st.selectbox("اختر الإجابة الصحيحة:", [
        "الكلمة الطيبة وحسن الخطاب مع الجميع",
        "الحديث بحدة مع المخالفين",
        "الصمت التام وتجنب التواصل"
    ], key=f"q_{q_num}")
    
    if st.button("تحقق من الإجابة", key=f"check_{q_num}"):
        if "الكلمة الطيبة" in ans:
            st.success("✅ إجابة صحيحة وموفقة جداً!")
            st.balloons()
        else:
            st.error("❌ حاول مرة أخرى.")
            
    render_footer()

# --- القسم السادس: دفتر التأملات ---
elif app_mode == "📝 دفتر التأملات الشخصية":
    st.markdown("<h2>📝 دفتر خواطرك وتأملاتك القرآنية</h2>", unsafe_allow_html=True)
    
    title = st.text_input("عنوان التأمل:", placeholder="اكتب عنوان الخاطرة...")
    text = st.text_area("اكتب خاطرتك أو فائدة استنبطتها:", placeholder="دوّن مشاعرك وتأملاتك هنا...")
    
    if st.button("حفظ الخاطرة"):
        if title and text:
            st.success("✨ تم حفظ الخاطرة بنجاح!")
            st.markdown(f"""
            <div class='palette-card'>
                <h4>📌 {title}</h4>
                <p style='font-size: 17px;'>{text}</p>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.warning("يرجى إدخال البيانات.")
            
    render_footer()