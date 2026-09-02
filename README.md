# SmartClass AI

> AI-assisted classroom attendance with face recognition, voice recognition, QR enrollment, and role-based teacher/student dashboards.

[Live demo](https://smartclass-ai-main.streamlit.app) · [Report an issue](../../issues)

## Overview

SmartClass AI helps teachers record classroom attendance more efficiently while keeping them in control of the final result. Teachers can create subjects, share a QR enrollment link, capture or upload classroom photos, and review AI-generated attendance before saving it. Students can register using FaceID, optionally create a voice profile, join subjects, and view their attendance history.

## Features

- **Face-based student registration and sign-in** using 128-dimensional facial embeddings.
- **Classroom face attendance** from camera captures or uploaded photos.
- **Voice attendance** from recorded classroom audio using speaker embeddings.
- **Teacher dashboard** for subject management, attendance capture, QR sharing, and attendance records.
- **Student dashboard** for subject enrollment, attendance progress, and course management.
- **QR-based enrollment** that opens a subject-specific join link.
- **Review-before-save workflow** so teachers confirm attendance results before they are stored.
- **Supabase-backed persistence** for teachers, students, subjects, enrollments, and attendance logs.

## Demo flow

1. A teacher registers, creates a subject, and shares its QR enrollment link.
2. A student registers with a face photo and may optionally record a voice sample.
3. The student scans the QR code or enters the subject code to enroll.
4. The teacher uploads or captures classroom photos, or records voice attendance.
5. SmartClass AI produces a reviewable attendance result.
6. The teacher confirms the result and students can view their attendance statistics.

## Tech stack

| Area | Technology |
| --- | --- |
| User interface | Streamlit |
| Database | Supabase / PostgreSQL |
| Face recognition | dlib, `face_recognition_models`, scikit-learn |
| Voice recognition | Resemblyzer, librosa |
| Data processing | NumPy, pandas |
| QR code generation | segno |
| Password hashing | bcrypt |

## Architecture

```text
Streamlit teacher/student interface
        |
        +-- Face pipeline: dlib embeddings + SVM matching
        |
        +-- Voice pipeline: Resemblyzer speaker embeddings
        |
        +-- Supabase: users, subjects, enrollments, attendance logs
```

## Run locally

### Prerequisites

- Python 3.10 or newer
- A Supabase project with the required tables

### 1. Clone and install dependencies

```bash
git clone https://github.com/zayn6174/SMARTCLASS-AI-main.git
cd SMARTCLASS-AI-main
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Configure secrets

Create `.streamlit/secrets.toml`:

```toml
SUPABASE_URL = "https://your-project-ref.supabase.co"
SUPABASE_KEY = "your-server-side-supabase-key"
```

Never commit `.streamlit/secrets.toml` or any Supabase key. The repository's `.gitignore` already excludes this file.

### 3. Start the app

```bash
streamlit run app.py
```

Open the local address displayed by Streamlit, usually `http://localhost:8501`.

## Project structure

```text
app.py                  # Application entry point and routing
src/
├── components/         # Reusable UI elements and dialogs
├── database/           # Supabase client and database operations
├── pipelines/          # Face and voice recognition logic
├── screens/            # Teacher, student, and home screens
└── ui/                 # Shared layout and styling
```

## Notes and future improvements

- Attendance predictions are reviewed by the teacher before saving.
- Recognition quality depends on enrollment samples, lighting, audio clarity, and classroom conditions.
- Future improvements include Supabase Auth with user-specific RLS policies, multiple enrollment samples per student, confidence indicators, and automated tests.

## Author

Built by **Ziyauddin Syed**.
