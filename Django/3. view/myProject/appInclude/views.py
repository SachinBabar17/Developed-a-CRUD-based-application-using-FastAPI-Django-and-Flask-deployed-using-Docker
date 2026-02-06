from django.shortcuts import render
from django.http import HttpResponse
from datetime import datetime
# Create your views here.

def home(request):
    return HttpResponse("This is Home Page")


def say_hello(request):
    return HttpResponse("Helo Django........!")


def dispaly_datetime(request):
    return HttpResponse(datetime.today().year)


def htmlContent(request):
    content = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Welcome Page</title>

    <style>
        body {
            font-family: Arial, sans-serif;
            background-color: #f4f6f8;
            margin: 0;
            padding: 0;
            text-align: center;
        }
        .container {
            margin-top: 80px;
        }
        h1 {
            color: #2c3e50;
        }
        p {
            color: #555;
            font-size: 18px;
        }
        button {
            padding: 10px 20px;
            font-size: 16px;
            background-color: #3498db;
            color: white;
            border: none;
            border-radius: 5px;
            cursor: pointer;
        }
        button:hover {
            background-color: #2980b9;
        }
    </style>
</head>

<body>
    <div class="container">
        <h1>🚀 This is html content: Server Response Successful</h1>
        <p>Your request has been processed successfully.</p>
        <p><strong>Status:</strong> 200 OK</p>

        <button onclick="showMessage()">Click Me</button>
    </div>

    <script>
        function showMessage() {
            alert("Hello Sachin! This response came from the server.");
        }
    </script>
</body>
</html>
"""
    # return HttpResponse("<h1>Request Successful ✅</h1>")
    return HttpResponse(content)
