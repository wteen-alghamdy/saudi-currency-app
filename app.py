import streamlit as st
from ultralytics import YOLO
from PIL import Image
import streamlit.components.v1 as components

# إعداد واجهة الصفحة
st.set_page_config(page_title="كاشف العملات السعودية", page_icon="💵")
st.title("💵 تطبيق التعرف على العملات السعودية بالنطق الصوتي")
st.write("قم برفع صورة العملة للتعرف عليها وسماع الفئة صوتياً.")

# تحميل النموذج المدرب
@st.cache_resource
def load_model():
    return YOLO("best.pt")

model = load_model()

# رفع الصورة
uploaded_file = st.file_uploader("اختر صورة عملة...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="الصورة المرفوعة", use_container_width=True)
    
    # التنبؤ بالعملة رفع عتبة الثقة إلى 50% لمنع التخمينات الخاطئة للفئات الأخرى
    results = model.predict(image, conf=0.50)
    res_plotted = results[0].plot()[:, :, ::-1]
    st.image(res_plotted, caption="نتيجة التعرف", use_container_width=True)
    
    # استخراج أسماء الكلاسات المكتشفة بدون تكرار
    detected_classes = list(set([model.names[int(c)] for c in results[0].boxes.cls]))
    
    if detected_classes:
        # قاموس ترجمة أسماء الكلاسات إلى نطق عربي واضح
        translations = {
            "one_hundred": "مئة ريال",
            "five_hundred": "خمس مئة ريال",
            "fifty": "خمسين ريال",
            "fiftee": "خمسين ريال",
            "ten": "عشرة ريال",
            "five": "خمسة ريال"
        }
        
        # استبدال الكلاس بالترجمة الصحيحة
        ar_names = [translations.get(cls, cls) for cls in detected_classes]
        text_to_speak = f"تم التعرف على {', '.join(ar_names)}"
        
        st.success(text_to_speak)
        
        # تشغيل الصوت تلقائياً عبر المتصفح دون مشاكل ملفات الصوت
        js_code = f"""
            <script>
                var msg = new SpeechSynthesisUtterance('{text_to_speak}');
                msg.lang = 'ar-SA';
                window.speechSynthesis.speak(msg);
            </script>
        """
        components.html(js_code, height=0)
    else:
        st.warning("لم يتم التعرف على أي عملة في الصورة.")