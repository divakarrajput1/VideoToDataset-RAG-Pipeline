from youtube_transcript_api import YouTubeTranscriptApi

def fetch_transcript(video_id):
    api = YouTubeTranscriptApi()
    try:
        # Try English first
        transcript = api.fetch(video_id, languages=['en'])
    except:
        # Fallback to Hindi
        transcript = api.fetch(video_id, languages=['hi'])


    return [
        {
            "text": t.text,
            "start": t.start,
            "duration": t.duration
        }
        for t in transcript
    ]