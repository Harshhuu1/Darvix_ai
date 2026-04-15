import nltk
from flask import Flask, request, render_template
from prompt_engine import enhance_prompt
from image_generator import generate_image

app = Flask(__name__)
def split_text(text):
    sentences = nltk.sent_tokenize(text)
    return sentences

@app.route("/", methods=["GET", "POST"])
def index():
    results = []  # always defined
    if request.method == "POST":
        print("🔥 POST request received")

    if request.method == "POST":
        try:
            user_text = request.form["text"]
            scenes = split_text(user_text)

            for sentence in scenes:
                if not sentence.strip():
                    continue
                print("\nProcessing:", sentence)

                style = request.form["style"]
                enhanced = enhance_prompt(sentence, style)

                if not enhanced:
                    enhanced = sentence

                # 👇 ADD THIS LINE
                consistency = "same character, same outfit, consistent appearance across scenes"

                enhanced = enhanced + ", " + consistency + ", cinematic, ultra-realistic"

                image_path = generate_image(enhanced)

                if not image_path:
                    image_path = "static/images/output.png"  # fallback

                filename = image_path.split("/")[-1]
                results.append((sentence, filename))

        except Exception as e:
            print("🔥 ERROR:", e)

    # ✅ ALWAYS RETURN
    return render_template("index.html", results=results)

if __name__ == "__main__":
    app.run(debug=True)