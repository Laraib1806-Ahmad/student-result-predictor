# 🎓 Student Exam Result Predictor

An AI-powered web app that predicts student exam marks and pass/fail result using Machine Learning.

## 🚀 Live Demo
> Deploy to Render/HuggingFace and add link here

## 📊 Features
- Predicts exam marks (0–100) using Random Forest Regression
- Predicts Pass/Fail status
- Assigns Grade (A+ to F)
- Provides personalized improvement tips
- Beautiful dark-themed web interface

## 🧠 ML Model
- **Algorithm**: Random Forest (100 trees)
- **R² Score**: ~0.86
- **Input Features**:
  - Study Hours (daily)
  - Attendance (%)
  - Previous Marks
  - Assignment Score
  - Sleep Hours

## 🛠️ Tech Stack
| Layer | Technology |
|-------|-----------|
| ML | scikit-learn, pandas, numpy |
| Backend | Flask (Python) |
| Frontend | HTML, CSS, Vanilla JS |
| Deployment | Render / HuggingFace |

## 📁 Project Structure
```
student-predictor/
├── app.py                  # Flask backend
├── train_model.py          # Model training script
├── model_regression.pkl    # Trained regression model
├── model_classifier.pkl    # Trained classifier model
├── scaler.pkl              # Feature scaler
├── features.pkl            # Feature names
├── dataset/
│   └── student_data.csv    # Synthetic training data
├── templates/
│   └── index.html          # Web frontend
├── requirements.txt
└── README.md
```

## ⚡ Quick Start

```bash
# 1. Clone the repo
git clone https://github.com/yourusername/student-predictor.git
cd student-predictor

# 2. Install dependencies
pip install -r requirements.txt

# 3. Train the model (optional - .pkl files included)
python train_model.py

# 4. Run the app
python app.py
# Open: http://localhost:5000
```

## 🌐 Deployment on Render
1. Push to GitHub
2. Go to render.com → New Web Service
3. Connect your repo
4. Build command: `pip install -r requirements.txt`
5. Start command: `gunicorn app:app`

## 📈 Model Performance
- Training samples: 1000 students
- Test split: 80/20
- R² Score: 0.86
- Classifier Accuracy: 100% (clear decision boundary at 40 marks)

## 🤝 Contributing
Pull requests welcome! Open an issue first for major changes.

## 📄 License
MIT
