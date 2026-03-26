def clean_transcript(transcript):
    cleaned = []
    for t in transcript:
        text = t["text"].replace("\n", " ").strip()
        if text:
            cleaned.append({**t, "text": text})
    return cleaned