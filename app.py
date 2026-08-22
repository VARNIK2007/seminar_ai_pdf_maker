import os
from flask import Flask, render_template, request, jsonify
from google import genai

app = Flask(__name__)

# Get Gemini API key from Render Environment Variables
api_key = os.environ.get("GEMINI_API_KEY")

print("GEMINI API KEY PRESENT:", bool(api_key))

if not api_key:
    raise RuntimeError("GEMINI_API_KEY is missing from Render Environment Variables")

client = genai.Client(api_key=api_key)




@app.route("/")
def home():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():

    data = request.get_json()

    student_name = data.get("studentName")
    roll_number = data.get("rollNumber")
    branch = data.get("branch")
    semester = data.get("semester")

    topic = data.get("topic")
    academic_year = data.get("academicYear")

    supervisor_name = data.get("supervisorName")
    supervisor_designation = data.get("supervisorDesignation")

    coordinator_name = data.get("coordinatorName")
    coordinator_designation = data.get("coordinatorDesignation")

    hod_name = data.get("hodName")
    hod_designation = data.get("hodDesignation")

    # Prompt for Gemini
    prompt = f"""
You are an academic seminar report writer.

Generate academic content for a college seminar report.

IMPORTANT:
- The seminar topic is: {topic}
- Do NOT change the topic.
- Do NOT generate student/faculty details.
- Do NOT create a different report structure.
- Generate only the requested academic content.
- Use formal but easy-to-understand college-level English.
- Avoid unnecessary repetition.
- Do not invent personal information.

Generate the following sections:

1. ABSTRACT

2. CHAPTER 1 - INTRODUCTION
1.1 Introduction
1.2 Objectives

3. CHAPTER 2
2.1 Literature Survey
2.2 Methodology

4. CHAPTER 3
3.1 Merits
3.2 Demerits
3.3 Conclusions
3.4 Future Scope of Work

5. REFERENCES

The content must be specifically related to the topic:
{topic}

Make each section detailed enough for a college seminar report.
"""

    try:

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        generated_content = response.text

        print("\n========== AI REPORT GENERATED ==========")
        print(generated_content)
        print("=========================================\n")

        return jsonify({
            "success": True,
            "message": "AI report content generated successfully!",
            "content": generated_content
        })

    except Exception as e:

        print("AI ERROR:", str(e))

        return jsonify({
            "success": False,
            "message": "AI generation failed.",
            "error": str(e)
        }), 500


if __name__ == "__main__":
    app.run(debug=True)
