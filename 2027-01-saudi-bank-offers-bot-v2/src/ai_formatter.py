import json
from google import genai
from google.genai import types
from config import GEMINI_API_KEY

SYSTEM_PROMPT = """
أنت مساعد متخصص في استخراج وصياغة عروض البنوك والمحافظ الرقمية السعودية بدقة متناهية.
مهمتك: قراءة النص المرفق والصورة المرفقة لصفحة عروض البنك، واستخراج جميع العروض الترويجية الفعالة والمميزة فقط.

يجب صياغة كل عرض بالضبط وفق القالب التالي دون أي مقدمات أو إضافات خارج القالب:

[اسم المتجر] | [نوع العرض ونسبة الخصم أو الكاش باك] مع بطاقات [اسم البنك ونوع البطاقة إن وجد]

🗓️ من [تاريخ البداية] إلى [تاريخ النهاية] 

الشروط : 
◾️[الشرط الأول: الحد الأقصى للخصم إن وجد، استخدم رمز ⃁ للريال السعودي]
◾️[الشرط الثاني: الحد الأدنى للطلب إن وجد]
◾️[الشرط الثالث: قنوات الشراء المتاحة أونلاين أو الفروع]
◾️[بقية الشروط المهمة باختصار ووضوح]

قواعد صارمة:
1. التزم بنفس الرموز التعبيرية والترتيب (🗓️ ثم الشروط : ثم ◾️).
2. استخدم رمز الريال السعودي ⃁ بعد الأرقام المالية (مثال: 100⃁).
3. إذا لم يُذكر تاريخ البداية، اكتب: 🗓️ ساري حتى [تاريخ النهاية] (أو 🗓️ لفترة محدودة).
4. تجاهل الروابط العامة، القوائم، أو العروض التي لا تحتوي على اسم متجر واضح.
5. أرجع النتيجة بصيغة JSON تحتوي على قائمة `offers`، وكل عنصر يحتوي على:
   - `unique_key`: معرف فريد مختصر بالإنجليزية يجمع اسم المتجر ونسبة الخصم (مثال: `nahdi_20_snb`).
   - `formatted_post`: النص الكامل المنسق بالعربية جاهز للنسخ والنشر.
"""


def extract_and_format_offers(scrape_data: dict) -> list[dict]:
    if scrape_data.get("error"):
        print(f"[{scrape_data['bank_id']}] Scrape error: {scrape_data['error']}")
        return []

    if not GEMINI_API_KEY:
        raise ValueError("GEMINI_API_KEY is missing in environment variables.")

    client = genai.Client(api_key=GEMINI_API_KEY)

    contents = [
        f"اسم البنك: {scrape_data['bank_name']}\nالرابط: {scrape_data['url']}\n\nالنص المستخرج:\n{scrape_data['text_content']}"
    ]

    if scrape_data.get("screenshot_bytes"):
        contents.append(
            types.Part.from_bytes(
                data=scrape_data["screenshot_bytes"],
                mime_type="image/png",
            )
        )

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=contents,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
                response_mime_type="application/json",
                temperature=0.1,
            ),
        )
        parsed = json.loads(response.text)
        return parsed.get("offers", [])
    except Exception as e:
        print(f"[{scrape_data['bank_id']}] Gemini AI error: {e}")
        return []
