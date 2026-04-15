# Pitch Visualizer – AI Storyboard Generator

## Overview

Pitch Visualizer is a web-based application that converts narrative text into a visual storyboard. The system processes user input, breaks it into meaningful scenes, enhances each scene using a language model, and generates corresponding images using a text-to-image model.

The goal of this project is to demonstrate how Natural Language Processing and Generative AI can be combined to automate storytelling and visual content creation.

---

## Demo / UI

<!-- Add screenshots below -->

![UI Screenshot](C:\Users\ASUS\Desktop\Darvix_ai\pitch_visualizer\UI_Screenshot\Screenshot 2026-04-15 223758.png)

---

## Features

* Converts text into a sequence of visual scenes
* Automatically segments narrative into meaningful parts
* Uses LLM-based prompt engineering for better image generation
* Generates images using OpenAI image models
* Displays results as a structured storyboard
* Allows users to select different visual styles:

  * Realistic
  * Anime
  * Sketch
* Maintains visual consistency across scenes
* Provides loading feedback during generation
* Includes option to download generated images

---

## How It Works

1. The user enters a short story or narrative
2. The text is split into sentences using NLP techniques
3. Each sentence is converted into a detailed visual prompt
4. The prompt is passed to an image generation model
5. Generated images are displayed along with their corresponding text

---

## Tech Stack

* **Language:** Python
* **Framework:** Flask
* **NLP:** NLTK
* **AI Models:** OpenAI (LLM + Image Generation)
* **Frontend:** HTML, CSS (Jinja templates)

---

## Project Structure

```
pitch_visualizer/
│
├── app.py
├── prompt_engine.py
├── image_generator.py
│
├── templates/
│   └── index.html
│
├── static/
│   └── images/
│
└── README.md
```

---

## Setup Instructions

### 1. Clone the Repository

```
git clone <your-repo-link>
cd pitch_visualizer
```

### 2. Create Virtual Environment

```
python -m venv venv
venv\Scripts\activate   # Windows
```

### 3. Install Dependencies

```
pip install -r requirements.txt
```

### 4. Add API Key

Create a `.env` file and add:

```
OPENAI_API_KEY=your_api_key_here
```

### 5. Run the Application

```
python app.py
```

Open your browser and go to:

```
http://127.0.0.1:5000/
```

---

## Design Decisions

* Used sentence-level segmentation for simplicity and clarity
* Applied LLM-based prompt enhancement to improve visual quality
* Integrated style selection at prompt level to control output
* Stored images locally to simplify rendering in Flask

---

## Future Improvements

* Real-time streaming of generated results
* Better character consistency across scenes
* Support for longer narratives
* Improved UI with animations and transitions

---

## Conclusion

This project demonstrates how combining NLP and generative models can transform text into meaningful visual content. It highlights practical applications of AI in storytelling, presentations, and content creation.
