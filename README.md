# 🌸 AI Poem Generator (Streamlit App)

A beautiful web app that generates personalized poems using OpenAI GPT models and can also narrate them using Text-to-Speech. Designed with an elegant pastel UI.

## ✨ Features

* 📝 Generate poems from your text prompt
* 🎨 Select poem style (Romantic, Funny, Devotional, Heartfelt, Short & Sweet)
* 🎤 AI Narration with multiple voice options
* 🔊 Play or download audio narration (MP3)
* 📥 Download the poem as a text file
* 💗 Clean, centered, aesthetic UI

## 🚀 Getting Started

### 1. Clone the repository

```
git clone <your-repo-url>
cd ai-poem-generator
```

### 2. Install dependencies

```
pip install -r requirements.txt
```

Or install manually:

```
pip install streamlit openai python-dotenv
```

### 3. Set your API key

Create a `.env` file:

```
OPENAI_API_KEY=your_api_key_here
```

### 4. Run the app

```
streamlit run app.py
```

## ⚙️ Models Used

| Purpose          | Model |
| ---------------- | ----- |
| Text Generation  | gpt-4o-mini |
| Speech Synthesis | tts-1 |

## 📦 Deployment

You can deploy on:

* Streamlit Cloud
* HuggingFace Spaces
* Docker or any cloud VM

## ❤️ Example Prompt

```
Write a heartfelt poem for my mom Laila celebrating her 74th birthday.
```

## 🤝 Contributing

Pull requests are welcome!

## ⭐ Support

If you like this project, please star the repo!
