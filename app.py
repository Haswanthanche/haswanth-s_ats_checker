 from flask import Flask, request, render_template_string
from PyPDF2 import PdfReader
import re

app = Flask(__name__)

ATS_KEYWORDS = [
    'python',
    'java',
    'sql',
    'machine learning',
    'data science',
    'html',
    'css',
    'javascript',
    'react',
    'django',
    'flask',
    'aws',
    'docker',
    'git',
    'communication',
    'leadership',
    'teamwork',
    'problem solving'
]

HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport"
          content="width=device-width, initial-scale=1.0">

    <title>Welcome Haswanth ATS Checker</title>

    <style>

        *{
            margin:0;
            padding:0;
            box-sizing:border-box;
            font-family:'Segoe UI',sans-serif;
        }

        body{
            min-height:100vh;
            background:
            linear-gradient(135deg,#0f172a,#111827,#1e293b);
            overflow-x:hidden;
            color:white;
        }

        .background{
            position:fixed;
            width:100%;
            height:100%;
            top:0;
            left:0;

            background:
            radial-gradient(circle at 20% 20%,
            rgba(0,198,255,0.15),
            transparent 25%),

            radial-gradient(circle at 80% 30%,
            rgba(0,255,153,0.12),
            transparent 25%),

            radial-gradient(circle at 50% 80%,
    found_keywords = re.findall(r'\b(' + '|'.join(ATS_KEYWORDS) + r')\b', text, re.IGNORECASE)
            rgba(255,0,153,0.1),