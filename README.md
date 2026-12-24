# AI Website Generator
AI-powered website generation using Python Flask and Gemini API.

## Project Overview
AI Website Generator is a web-based application that uses Generative AI to automatically create websites based on user requirements.

Users can enter a website name, select a website category, and provide a description. The application uses Google's Gemini API to generate HTML, CSS, and JavaScript code.

## Features
- AI-powered website generation
- Multiple website categories
- Live website preview
- Download generated websites as ZIP files
- Generation history management
- View and delete previous generations
- Responsive user interface

## Technologies Used
- **Frontend:** HTML, CSS, JavaScript
- **Backend:** Python, Flask
- **AI Integration:** Google Gemini API
- **Database:** SQLite

## Project Structure
```text
ai-website-generator/
├── app.py
├── config.py
├── requirements.txt
├── .env.example
├── app/
├── generated/
└── README.md
```

## Installation and Setup

1. Clone the repository:
   `git clone YOUR_REPOSITORY_URL`

2. Navigate to the project directory:
   `cd ai-website-generator`

3. Create a virtual environment:
   `python -m venv venv`

4. Activate the environment:
   `venv\Scripts\activate`

5. Install dependencies:
   `pip install -r requirements.txt`

6. Create a `.env` file and add your Gemini API key:
   `GEMINI_API_KEY=your_api_key`

7. Run the application:
   `python app.py`

## Security
Never upload your `.env` file or expose your API keys publicly.

## Author
AI Website Generator Project
