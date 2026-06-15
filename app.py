from flask import Flask, render_template, request, send_file
import re
import httpx
from bs4 import BeautifulSoup
import json
import os

app = Flask(__name__)

DOWNLOAD_FOLDER = "downloads"

def scrape_emails(url):
    response = httpx.get(url, follow_redirects=True, timeout=25)
    soup = BeautifulSoup(response.text, "html.parser")
    text = soup.get_text(separator=" ")
    
    email_pattern = re.compile(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,4}')
    emails = list(set(re.findall(email_pattern, text)))
    
    return emails

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/scrape", methods=["POST"])
def scrape():
    url = request.form.get("url")
    emails = scrape_emails(url)
    
    # Save to .txt
    txt_path = os.path.join(DOWNLOAD_FOLDER, "emails.txt")
    with open(txt_path, "w") as f:
        for email in emails:
            f.write(email + "\n")
    
    # Save to .json
    json_path = os.path.join(DOWNLOAD_FOLDER, "emails.json")
    with open(json_path, "w") as f:
        json.dump(emails, f, indent=2)

    # Save to .csv
    csv_path = os.path.join(DOWNLOAD_FOLDER, "emails.csv")
    with open(csv_path, "w") as f:
        f.write("email\n")
        for email in emails:
            f.write(email + "\n")

    return render_template("index.html", emails=emails, url=url)

@app.route("/download/<filetype>")
def download(filetype):
    files = {
        "txt": "emails.txt",
        "json": "emails.json",
        "csv": "emails.csv"
    }
    filename = files.get(filetype)
    filepath = os.path.join(DOWNLOAD_FOLDER, filename)
    return send_file(filepath,  as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)