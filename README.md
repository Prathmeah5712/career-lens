# CareerLens 🎓 – AI Student Career Analyzer

An AI-powered web app that analyzes a student's profile and generates a complete career report.

🔗 **Live App:** Coming soon

## ✨ Features
- **Professional Profile Summary** – a short LinkedIn-style introduction
- **Technical Skills** – organized list of the student's current skills
- **Job Role Recommendations** – 3 suitable roles with reasons
- **Skill Gap Analysis** – skills needed for the recommended roles
- **6-Month Learning Roadmap** – month-wise plan with projects
- **Downloadable Report** – full analysis as a text file

## 🛠️ Tech Stack
- **Python**
- **LangChain (LCEL)** – prompt | model | parser chains
- **Groq API** – fast LLM inference (gpt-oss-120b)
- **Streamlit** – web interface

## 🔗 How It Works
Five LangChain chains run one after another. Each chain uses the output of the previous one:

Profile → Skills → Job Roles → Skill Gaps → Roadmap

## 📸 Screenshots

### Home
![Home](homePNG.png)

### Career Report
![Report](report.png)

## 📂 Project Files
- `app.py` – Streamlit web app
- `AI_Career_Counsellor.ipynb` – Google Colab notebook version

## 🚀 Run Locally

1. Clone the repo
```
git clone https://github.com/Prathmeah5712/career-lens.git
```

2. Install packages
```
pip install -r requirements.txt
```

3. Create a `.env` file and add your key
```
GROQ_API_KEY=your_key_here
```

4. Run the app
```
streamlit run app.py
```

## 👤 Author
**Prathmesh Sawant** – [LinkedIn](your-linkedin-link)
