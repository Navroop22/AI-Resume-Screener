
from flask import Flask, request, send_file
from pypdf import PdfReader
import os
from werkzeug.utils import secure_filename
from skills import extract_skills, compare_skills
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from io import BytesIO
app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/download")
def download_report():
    buffer = BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=letter)

    pdf.setFont("Helvetica-Bold", 18)
    pdf.drawString(50, 750, "AI Resume Screening Report")

    pdf.setFont("Helvetica", 12)
    pdf.drawString(50, 710, "Resume Match Score: " + str(app.config.get("match_score", "N/A")) + "%")

    pdf.drawString(50, 680, "Matching Skills:")
    y = 655
    for skill in app.config.get("matching_skills", []):
        pdf.drawString(70, y, "- " + skill)
        y -= 20

    y -= 15
    pdf.drawString(50, y, "Missing Skills:")
    y -= 25

    for skill in app.config.get("missing_skills", []):
        pdf.drawString(70, y, "- " + skill)
        y -= 20

    pdf.save()
    buffer.seek(0)

    return send_file(
        buffer,
        as_attachment=True,
        download_name="Resume_Screening_Report.pdf",
        mimetype="application/pdf"
    )
@app.route("/")
def home():
    return """
<!DOCTYPE html>
<html>
<head>
    <title>AI Resume Screener</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

<style>
    * {
        box-sizing: border-box;
    }

    body {
        font-family: Arial, sans-serif;
        margin: 0;
        padding: 30px 20px;
        min-height: 100vh;
        background: linear-gradient(135deg, #0f172a, #1e3a8a, #312e81);
        color: white;
    }

    .header {
        max-width: 950px;
        margin: auto;
        display: flex;
        align-items: center;
        gap: 12px;
    }

    .logo {
        background: #2563eb;
        padding: 12px;
        border-radius: 12px;
        font-size: 25px;
    }

    .header h2 {
        margin: 0;
        color: white;
    }

    .hero {
        text-align: center;
        max-width: 700px;
        margin: 60px auto 35px;
    }

    .hero h1 {
        font-size: 42px;
        line-height: 1.2;
        margin-bottom: 15px;
    }

    .hero h1 span {
        color: #60a5fa;
    }

    .hero p {
        color: #cbd5e1;
        font-size: 17px;
        line-height: 1.6;
    }

    .form-container {
        background: white;
        color: #1e293b;
        max-width: 650px;
        margin: auto;
        padding: 35px;
        border-radius: 18px;
        box-shadow: 0 15px 40px rgba(0,0,0,0.25);
    }

    .form-container h2 {
        text-align: center;
        margin-top: 0;
        margin-bottom: 25px;
        color: #1e293b;
    }

    .upload-box {
        border: 2px dashed #93c5fd;
        background: #eff6ff;
        border-radius: 12px;
        padding: 25px 15px;
        text-align: center;
        margin-bottom: 25px;
    }

    .upload-icon {
        font-size: 42px;
    }

    input[type="file"] {
        display: block;
        width: 100%;
        margin-top: 18px;
    }

    label {
        display: block;
        font-weight: bold;
        margin-bottom: 10px;
    }

    textarea {
        width: 100%;
        padding: 14px;
        border: 1px solid #cbd5e1;
        border-radius: 9px;
        font-family: Arial, sans-serif;
        font-size: 15px;
        resize: vertical;
    }

    textarea:focus {
        outline: none;
        border-color: #2563eb;
    }

    button {
        width: 100%;
        background: linear-gradient(90deg, #2563eb, #4f46e5);
        color: white;
        padding: 16px;
        margin-top: 22px;
        border: none;
        border-radius: 9px;
        font-size: 17px;
        font-weight: bold;
        cursor: pointer;
        transition: 0.3s;
    }

    button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 15px rgba(37,99,235,0.3);
    }

    .features {
        display: flex;
        justify-content: center;
        gap: 30px;
        flex-wrap: wrap;
        margin-top: 35px;
        color: #dbeafe;
        font-size: 14px;
    }

    .footer {
        text-align: center;
        color: #cbd5e1;
        font-size: 13px;
        margin-top: 30px;
    }

    @media(max-width: 600px) {
        .hero h1 {
            font-size: 32px;
        }

        .form-container {
            padding: 22px;
        }
    }
</style>
</head>

<body>

    <div class="header">
        <div class="logo">🤖</div>
        <h2>AI Resume Screener</h2>
    </div>

    <div class="hero">
        <h1>
            Find Your Perfect<br>
            <span>Career Match</span>
        </h1>

        <p>
            Upload your resume and discover how well
            your skills match your dream job.
            Get instant resume analysis with skill matching.
        </p>
    </div>

    <div class="form-container">

        <h2>📄 Upload Your Resume</h2>

        <form action="/upload" method="POST"
              enctype="multipart/form-data">

            <div class="upload-box">

                <div class="upload-icon">📂</div>

                <h3>Upload Your PDF Resume</h3>

                <p style="color:#64748b;">
                    Select your resume in PDF format
                </p>

                <input type="file"
                       name="resume"
                       accept=".pdf"
                       required>

            </div>

            <label for="job_description">
                Paste Job Description
            </label>

            <textarea
                name="job_description"
                id="job_description"
                rows="7"
                placeholder="Paste the job description here..."
            ></textarea>

            <button type="submit">
                🚀 Analyze My Resume
            </button>

        </form>
    </div>

    <div class="features">
        <span>📄 Resume Analysis</span>
        <span>🎯 Skill Matching</span>
        <span>📊 Match Score</span>
    </div>

    <div class="footer">
        Your next career opportunity starts here.
        <br><br>
        © 2026 AI Resume Screener
    </div>

</body>
</html>
"""



@app.route("/upload", methods=["POST"])
def upload():
    print("UPLOAD FUNCTION REACHED!")
    resume = request.files.get("resume")

    if not resume or resume.filename == "":
        return "Please select a PDF resume."

    if not resume.filename.lower().endswith(".pdf"):
        return "Please upload a PDF file."

    filename = secure_filename(resume.filename)

    if not filename:
        return "Invalid filename. Please try again."

    file_path = os.path.join(
        app.config["UPLOAD_FOLDER"], filename
    )

    resume.save(file_path)

    try:
        print("PDF PATH:", file_path)
        reader = PdfReader(file_path)
        text = "\n".join(
            page.extract_text() or ""
            for page in reader.pages
        )

        if not text.strip():
            return """
            <h2>No readable text found</h2>
            <p>This PDF may be scanned or image-based.</p>
            <a href="/">Try another resume</a>
            """
        resume_skills = extract_skills(text)
        job_description = request.form.get("job_description", "")
        match_score, matching_skills, missing_skills = compare_skills(
        resume_skills, job_description
)
        app.config["match_score"] = match_score
        app.config["matching_skills"] = matching_skills
        app.config["missing_skills"] = missing_skills

        safe_text = (
             text.replace("&", "&amp;")
            .replace("<", "&lt;")
            .replace(">", "&gt;")
        )

        
        return f"""
<style>
    body {{
        font-family: Arial, sans-serif;
        background: #f1f5f9;
        color: #1e293b;
        margin: 0;
        padding: 30px 20px;
    }}

    .container {{
        max-width: 900px;
        margin: auto;
    }}

    h1 {{
        color: #1d4ed8;
        text-align: center;
    }}

    h2 {{
        color: #334155;
    }}

    .card {{
        background: white;
        padding: 25px;
        border-radius: 14px;
        margin: 20px 0;
        box-shadow: 0 4px 15px rgba(0,0,0,0.06);
    }}

    .score {{
        font-size: 42px;
        font-weight: bold;
        color: #2563eb;
        margin: 10px 0;
    }}

    .progress {{
        background: #e2e8f0;
        height: 16px;
        border-radius: 20px;
        overflow: hidden;
    }}

    .progress-fill {{
        width: {max(0, min(100, match_score))}%;
        height: 100%;
        background: linear-gradient(90deg,#60a5fa,#2563eb);
    }}

    .stats {{
        display: grid;
        grid-template-columns: repeat(2, 1fr);
        gap: 15px;
    }}

    .stat {{
        padding: 20px;
        border-radius: 12px;
        background: #eff6ff;
        text-align: center;
    }}

    .stat h3 {{
        font-size: 30px;
        color: #2563eb;
    }}

    .skill {{
        display: inline-block;
        padding: 9px 14px;
        margin: 5px;
        border-radius: 20px;
        font-size: 14px;
        font-weight: bold;
    }}

    .match {{
        background: #dcfce7;
        color: #15803d;
    }}

    .missing {{
        background: #fee2e2;
        color: #b91c1c;
    }}

    .found {{
        background: #dbeafe;
        color: #1d4ed8;
    }}

    pre {{
        background: #f8fafc;
        padding: 20px;
        border-radius: 10px;
        white-space: pre-wrap;
        overflow-wrap: anywhere;
        max-height: 400px;
        overflow-y: auto;
    }}

    .back {{
        display: inline-block;
        background: #2563eb;
        color: white;
        padding: 13px 22px;
        border-radius: 8px;
        text-decoration: none;
    }}

    @media(max-width: 500px) {{
        .stats {{
            grid-template-columns: 1fr;
        }}
    }}
</style>

<div class="container">

    <h1>AI Resume Screener</h1>
    <p style="text-align:center;color:#64748b;">
        Your Resume Analysis Report
    </p>

    <div class="card">
        <h2>Resume Compatibility</h2>
        <div class="score">{match_score}%</div>

        <div class="progress">
            <div class="progress-fill"></div>
        </div>

        <p style="color:#64748b;">
            Your skills match with the job description.
        </p>
    </div>

    <div class="stats">
        <div class="stat">
            <h3>{len(matching_skills)}</h3>
            <p>Matching Skills</p>
        </div>

        <div class="stat">
            <h3>{len(missing_skills)}</h3>
            <p>Missing Skills</p>
        </div>
    </div>

    <div class="card">
        <h2>Skills Found</h2>
        {"".join(f'<span class="skill found">{skill}</span>' for skill in resume_skills)}
    </div>

    <div class="card">
        <h2>Matching Skills</h2>
        {"".join(f'<span class="skill match">✓ {skill}</span>' for skill in matching_skills) or "No matching skills found"}
    </div>

    <div class="card">
        <h2>Missing Skills</h2>
        {"".join(f'<span class="skill missing">✕ {skill}</span>' for skill in missing_skills) or "No missing skills found"}
    </div>

    <div class="card">
        <h2>Extracted Resume Text</h2>
        <pre>{safe_text}</pre>
    </div>

    <div style="text-align:center; margin-top:25px;">

    <a href="/download" style="
        background:#2563eb;
        color:white;
        padding:14px 25px;
        border-radius:8px;
        text-decoration:none;
        display:inline-block;
        margin:10px;">
        Download PDF Report
    </a>

    <a href="/" class="back">
        ← Upload Another Resume
    </a>

</div>

</div>
"""


    except Exception as e:
       import traceback
       traceback.print_exc()
       return """
       <h2>Could not read this PDF</h2>
        <p>Please check that the file is a valid PDF and try again.</p>
        <a href="/">Go back</a>
        """


if __name__ == "__main__":
    app.run(debug=True)