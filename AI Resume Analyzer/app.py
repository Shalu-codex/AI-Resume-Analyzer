from flask import Flask, render_template, request
import os
import PyPDF2

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


def extract_text_from_pdf(filepath):
    text = ""
    try:
        with open(filepath, "rb") as file:
            reader = PyPDF2.PdfReader(file)
            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text
    except:
        return ""

    return text


def analyze_resume(text):

    skills_found = []

    skills_database = [
        "python", "java", "html", "css", "sql",
        "machine learning", "data analysis",
        "javascript", "c", "c++"
    ]

    for skill in skills_database:
        if skill in text.lower():
            skills_found.append(skill)

    jobs = []

    if "python" in skills_found:
        jobs.append("Python Developer")

    if "java" in skills_found:
        jobs.append("Java Developer")

    if "html" in skills_found or "css" in skills_found:
        jobs.append("Web Developer")

    if "sql" in skills_found or "data analysis" in skills_found:
        jobs.append("Data Analyst")

    if "machine learning" in skills_found:
        jobs.append("Machine Learning Engineer")

    return skills_found, jobs


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload_resume():

    file = request.files["resume"]

    if file.filename == "":
        return "No file selected"

    filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
    file.save(filepath)

    text = extract_text_from_pdf(filepath)

    if text == "":
        return "Could not read the PDF. Please upload a valid resume."

    skills, jobs = analyze_resume(text)

    # 🔥 AI FEEDBACK LOGIC (NEW)
    feedback = []

    if "python" in skills:
        feedback.append("Strong in Python development")

    if "machine learning" in skills:
        feedback.append("Good knowledge of Machine Learning")

    if "html" in skills or "css" in skills:
        feedback.append("Has front-end development skills")

    if len(skills) < 4:
        feedback.append("Add more technical skills to improve your profile")

    if "sql" not in skills:
        feedback.append("Learning SQL can improve job opportunities")

    if "projects" not in text.lower():
        feedback.append("Include projects to strengthen your resume")

    if "internship" not in text.lower():
        feedback.append("Adding internship experience can boost your resume")

    # ✅ PASS feedback to HTML
    return render_template("result.html", skills=skills, jobs=jobs, feedback=feedback)


if __name__ == "__main__":
    app.run(debug=True)