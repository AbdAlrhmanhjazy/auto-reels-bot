import json
import os

project_data = {
    "title": "الرجل الذي أخرس إمبراطوراً بكلمة واحدة!",
    "voice": "ar-SA-HamedNeural",
    "scenes": [
        {
            "text": "في قلب بلاط الإمبراطور، وقف سفير مسلم أعزل، وأمامه جيش مدجج بالسلاح.",
            "image_prompt": "Cinematic wide shot of a grand ancient Persian palace hall, dark moody lighting, sunbeams piercing through dust, guards in ancient armor standing in rows, a humble Arab envoy in simple white and brown robes standing calmly facing the throne, ultra-detailed, digital painting style, vertical 9:16, no text"
        },
        {
            "text": "أراد الإمبراطور أن يهينه ويسخر من دينه، فقال له بغرور: لماذا جئتم إلينا؟ ألا تكتفون بصحرائكم القاحلة؟",
            "image_prompt": "Close up of an arrogant ancient emperor sitting on a golden throne, dramatic shadows, dark royal robes, looking down proudly, cinematic lighting, realistic historical art style, vertical 9:16, no text"
        },
        {
            "text": "لم يغضب السفير، ولم يرتجف، بل ابتسم بهدوء ونظر في عيني الإمبراطور.",
            "image_prompt": "Close up of a calm wise Arab man silhouette in desert robes, back view, standing strong against a grand hall, warm golden light shining around him, dignified atmosphere, epic historical illustration, vertical 9:16, no text"
        },
        {
            "text": "وقال له جملة واحدة سجلها التاريخ: جئنا لنخرج العباد من عبادة العباد، إلى عبادة رب العباد، ومن ضيق الدنيا إلى سعة الدنيا والآخرة.",
            "image_prompt": "Dramatic light shining through high arches of an ancient hall, majestic atmosphere, golden dust particles in the air, cinematic historical art, vertical 9:16, no text"
        },
        {
            "text": "ساد الصمت في القاعة، وأدرك الإمبراطور أن هذا الجيش لا يقاتل من أجل المال، بل من أجل عقيدة لا تُهزم. اشترك لتصلك القصة القادمة.",
            "image_prompt": "Epic sunrise over endless desert dunes, birds flying in the bright sky, feeling of freedom and vastness, warm golden and blue tones, cinematic nature photography style, vertical 9:16, no text"
        }
    ],
    "publish": {
        "youtube_title": "الرجل الذي أخرس إمبراطوراً بكلمة واحدة! #قصص #تاريخ",
        "youtube_desc": "موقف عظيم من التاريخ الإسلامي لربعي بن عامر أمام رستم. اشترك في القناة ليصلك المزيد من القصص التاريخية والعبر.\n\n#قصص_تاريخية #التاريخ_الإسلامي #عبرة #حكمة #shorts",
        "fb_ig_caption": "عندما تتحدث العزة واليقين... كلمة واحدة أخرست إمبراطوراً في قصره! ⏳\n\nاكتب 'سبحان الله' في التعليقات وتابع الصفحة ليصلك الجديد يومياً.\n#قصص #تاريخ #معلومات #حكم #reels #أثر_وحكاية",
        "tiktok_caption": "كلمة واحدة هزّت عرش الإمبراطور! 🔥 #قصص #تاريخ #إسلاميات #معلومات #اكسبلور #fyp"
    }
}

def main():
    os.makedirs("build", exist_ok=True)
    with open("build/project.json", "w", encoding="utf-8") as f:
        json.dump(project_data, f, ensure_ascii=False, indent=2)
    
    pub = project_data["publish"]
    pack_text = f"""========================================
📦 حزمة النشر الجاهزة للمنصات الأربع
========================================

🔴 [1] YouTube Shorts
العنوان: {pub['youtube_title']}
الوصف:
{pub['youtube_desc']}

----------------------------------------
🔵 [2] Facebook & Instagram Reels
الكابشن:
{pub['fb_ig_caption']}

----------------------------------------
⚫ [3] TikTok
الكابشن:
{pub['tiktok_caption']}
========================================
"""
    with open("build/publish_pack.txt", "w", encoding="utf-8") as f:
        f.write(pack_text)
    print("✅ تم تجهيز السيناريو وحزمة النشر بنجاح!")

if __name__ == "__main__":
    main()
