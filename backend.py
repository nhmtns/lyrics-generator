import stable_whisper
from aksharamukha import transliterate
from unidecode import unidecode
import os

def create_lyric_file(audio_path):
    # 1. Setup paths
    base_name = os.path.splitext(audio_path)[0]
    output_lrc_path = f"{base_name}.lrc"
    
    print(f"--- Processing: {audio_path} ---")

    # 2. Load Model
    # 'large-v3' is heavy but required for accurate Indian language detection
    print("Loading AI model (Whisper Large-v3)...")
    model = stable_whisper.load_model('large-v3')

    # 3. Transcribe (Audio -> Native Script)
    # regroup=True merges fragmented words into singable lines
    print("Transcribing audio to native script...")
    result = model.transcribe(audio_path, regroup=True)
    
    # 4. Transliterate (Native Script -> English Letters)
    print("Converting to English characters...")
    for segment in result.segments:
        native_text = segment.text
        
        # Step A: Convert Native (e.g., Telugu) to Roman ISO
        # 'Auto' automatically detects if the text is Hindi, Telugu, Tamil, etc.
        roman_iso = transliterate.process('Auto', 'ISO', native_text)
        
        # Step B: Clean up (Remove diacritics)
        # Converts "baṇṭu rīti" -> "bantu riti"
        # If you prefer strict academic spelling, remove this step.
        clean_text = unidecode(roman_iso)
        
        # Strip whitespace and update the segment
        segment.text = clean_text.strip()

    # 5. Save to LRC
    result.to_lrc(output_lrc_path)
    print(f"✅ Success! Lyrics saved to: {output_lrc_path}")
    return output_lrc_path

# --- Usage Example ---
# Replace 'song.mp3' with your file
if __name__ == "__main__":
    # You can pass Telugu, Hindi, Tamil, etc. It auto-detects.
    create_lyric_file("input_song.mp3")