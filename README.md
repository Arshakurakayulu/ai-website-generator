# AI Website Generator

## Project Overview

AI Website Generator is a web-based application that uses Generative AI to automatically generate websites based on user requirements.

Users can enter a website name, select a website category, and provide a description. The application uses Google's Gemini API to generate website code, including HTML, CSS, and JavaScript.

The generated website can be previewed and downloaded as a ZIP file.

## Features

- AI-powered website generation
- Multiple website categories
- Dynamic HTML, CSS, and JavaScript generation
- Live website preview
- Download generated websites as ZIP files
- View previously generated websites
- Generation history management
- Delete previous generation records
- Responsive user interface

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework |
| HTML5 | Frontend structure |
| CSS3 | Styling |
| JavaScript | Frontend interactions |
| Google Gemini API | AI-powered code generation |
| SQLite | Database management |

## Supported Website Categories

- Portfolio
- Business
- Restaurant
- College
- Hospital
- E-commerce
- Travel
- Blog
- Gym
- School

## Project Structure

```text
ai-website-generator/
│
├── app.py
├── config.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
│
├── app/
│   ├── routes/
│   ├── services/
│   ├── database/
│   ├── templates/
│   └── static/
│
└── generated/
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Arshakurakayulu/ai-website-generator.git
```

### 2. Navigate to the Project Directory

```bash
cd ai-website-generator
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the root directory and add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

### 7. Run the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## Security

- API keys are stored in environment variables.
- The `.env` file should never be uploaded to GitHub.
- Sensitive credentials should not be exposed in source code.

## Future Enhancements

- User authentication
- More website templates
- Advanced AI customization
- Cloud deployment
- Improved website design generation

## Author

**Arsha Kurakayulu**

