# Final project: Emotion Detection Application

An AI-based web application that detects the emotions in a piece
of text, built with the Watson NLP library and Flask.

It returns scores for anger, disgust, fear, joy and sadness, along with the
dominant emotion.

## Run

The Watson NLP endpoint is available from the Skills Network lab environment.

```bash
python3 -m pip install flask requests
python3 server.py
```

Then open port 5000.

## Test

```bash
python3 test_emotion_detection.py
```
