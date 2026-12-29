"""Emotion detection using the Watson NLP library."""
import json
import requests

URL = (
    "https://sn-watson-emotion.labs.skills.network/v1/"
    "watson.runtime.nlp.v1/NlpService/EmotionPredict"
)
HEADERS = {
    "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"
}


def emotion_detector(text_to_analyze):
    """Return the emotion scores and dominant emotion for the given text."""
    payload = {"raw_document": {"text": text_to_analyze}}
    response = requests.post(URL, json=payload, headers=HEADERS, timeout=10)

    names = ["anger", "disgust", "fear", "joy", "sadness"]
    if response.status_code == 400:
        return {name: None for name in names + ["dominant_emotion"]}

    emotions = json.loads(response.text)["emotionPredictions"][0]["emotion"]
    result = {name: emotions[name] for name in names}
    result["dominant_emotion"] = max(result, key=result.get)
    return result
