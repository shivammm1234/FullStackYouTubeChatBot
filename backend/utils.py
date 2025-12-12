from youtube_transcript_api import YouTubeTranscriptApi

def extract_transcript(video_url: str):
    try:
        video_id = video_url.split("v=")[-1].split("&")[0]
        fetched = YouTubeTranscriptApi().fetch(video_id=video_id, languages=["en"])
        text = " ".join([s.text for s in fetched.snippets])
        return text
    except Exception as e:
        return None
