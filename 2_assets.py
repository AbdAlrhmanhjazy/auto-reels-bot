import asyncio
import json
import os
import urllib.request
import time
import edge_tts
from moviepy.editor import AudioFileClip
from PIL import Image

def create_fallback_image(output_path, width=720, height=1280):
    # ينشئ صورة خلفية داكنة أنيقة في حال تعذر تحميل الصورة من الموقع
    img = Image.new("RGB", (width, height), (18, 22, 34))
    img.save(output_path, "JPEG")
    print(f"⚠️ تم إنشاء صورة احتياطية بديلة: {output_path}")

def download_image(prompt, output_path, retries=4):
    encoded_prompt = urllib.request.quote(prompt)
    url = f"https://image.pollinations.ai/prompt/{encoded_prompt}?width=720&height=1280&nologo=true&enhance=true"
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
    
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=60) as response, open(output_path, 'wb') as out_file:
                out_file.write(response.read())
            if os.path.exists(output_path) and os.path.getsize(output_path) > 1000:
                print(f"✅ تم تحميل الصورة: {output_path}")
                return True
        except Exception as e:
            print(f"⚠️ فشل تحميل الصورة (محاولة {attempt+1}): {e}")
            time.sleep(5)
            
    # إذا فشلت كل المحاولات، ننشئ صورة احتياطية عشان البوت ما يوقف
    create_fallback_image(output_path)
    return False

async def generate_audio(text, voice, output_path):
    communicate = edge_tts.Communicate(text, voice)
    await communicate.save(output_path)
    audio = AudioFileClip(output_path)
    duration = audio.duration
    audio.close()
    print(f"✅ تم توليد الصوت: {output_path} ({duration:.2f} ثانية)")
    return duration

async def main():
    os.makedirs("build/images", exist_ok=True)
    os.makedirs("build/audio", exist_ok=True)
    
    with open("build/project.json", "r", encoding="utf-8") as f:
        data = json.load(f)
        
    voice = data.get("voice", "ar-SA-HamedNeural")
    scenes = data["scenes"]
    
    for i, scene in enumerate(scenes):
        audio_path = f"build/audio/scene_{i}.mp3"
        img_path = f"build/images/scene_{i}.jpg"
        
        duration = await generate_audio(scene["text"], voice, audio_path)
        scene["audio_path"] = audio_path
        scene["duration"] = duration
        
        download_image(scene["image_prompt"], img_path)
        scene["image_path"] = img_path
        time.sleep(2)  # فاصل بسيط بين كل طلب صورة
        
    with open("build/project_ready.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print("✅ تم تجهيز جميع الصور والأصوات بنجاح!")

if __name__ == "__main__":
    asyncio.run(main())
