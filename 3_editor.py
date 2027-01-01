import json
import os
from moviepy.editor import ImageClip, AudioFileClip, concatenate_videoclips

def apply_zoom(clip, zoom_ratio=0.08):
    def effect(get_frame, t):
        img = get_frame(t)
        h, w = img.shape[:2]
        zoom = 1 + (zoom_ratio * (t / clip.duration))
        new_w, new_h = int(w / zoom), int(h / zoom)
        x1 = (w - new_w) // 2
        y1 = (h - new_h) // 2
        cropped = img[y1:y1+new_h, x1:x1+new_w]
        from PIL import Image
        import numpy as np
        resized = Image.fromarray(cropped).resize((w, h), Image.Resampling.LANCZOS)
        return np.array(resized)
    return clip.fl(effect)

def main():
    with open("build/project_ready.json", "r", encoding="utf-8") as f:
        data = json.load(f)
        
    clips = []
    for scene in data["scenes"]:
        audio = AudioFileClip(scene["audio_path"])
        duration = audio.duration
        
        img_clip = ImageClip(scene["image_path"]).set_duration(duration)
        img_clip = img_clip.resize((720, 1280))
        img_clip = apply_zoom(img_clip, zoom_ratio=0.07)
        img_clip = img_clip.crossfadein(0.4).set_audio(audio)
        
        clips.append(img_clip)
        
    final_video = concatenate_videoclips(clips, method="compose")
    output_path = "build/output.mp4"
    final_video.write_videofile(
        output_path,
        fps=24,
        codec="libx264",
        audio_codec="aac",
        threads=4,
        preset="medium"
    )
    print(f"🎬 تم إنتاج الفيديو النهائي بنجاح: {output_path}")

if __name__ == "__main__":
    main()
