
# CivicFix AI 🏙️

### AI-Powered Public Complaint Management System

CivicFix AI is a web-based application designed to help citizens report public issues such as road damage, water supply problems, sanitation issues, and electricity complaints.

The system uses Machine Learning to predict the category of a complaint based on its description and helps administrators manage and track complaint statuses.

## 🚀 Features

- Submit public complaints with descriptions and images.
- AI-based complaint category prediction.
- Confidence score for category predictions.
- View submitted complaints.
- Track complaint status.
- Admin login and logout.
- Admin dashboard with complaint statistics.
- Category-wise complaint visualization.
- Update complaint status:
  - Pending
  - In Progress
  - Resolved
- SQLite database for storing complaint information.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework |
| HTML | Web page structure |
| CSS | Website styling |
| JavaScript | Interactive features and charts |
| SQLite | Database |
| Scikit-learn | Machine Learning |
| Chart.js | Dashboard charts |

## 🤖 AI Classification

CivicFix AI uses a Machine Learning classification model to predict complaint categories.

Supported categories:

1. Roads
2. Sanitation
3. Electricity
4. Water Supply
5. Other / Needs Review

The model uses text processing and Multinomial Naive Bayes classification.

The confidence score represents the model's prediction confidence, not guaranteed accuracy.

## 📂 Project Structure

```text
CivicFix-AI/
│
├── ai/
│   └── classifier.py
│
├── database/
│   ├── db.py
│   ├── schema.sql
│   └── civicfix.db
│
├── static/
│   └── css/
│       └── style.css
│
├── templates/
│   ├── index.html
│   ├── submit_complaint.html
│   ├── my_complaints.html
│   ├── dashboard.html
│   ├── admin.html
│   └── login.html
│
├── uploads/
│
├── app.py
├── README.md
└── requirements.txt
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the Project Folder

```bash
cd CivicFix-AI
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
python app.py
```

### 7. Open in Browser

```text
http://127.0.0.1:5000
```

## 📊 Application Modules

- **Home:** Introduction to CivicFix AI.
- **Submit Complaint:** Submit public issues with images.
- **My Complaints:** View submitted complaints and their statuses.
- **Dashboard:** View complaint statistics and category charts.
- **Admin Panel:** Manage complaints and update their statuses.

## 🎯 Project Objective

The main objective of CivicFix AI is to provide a simple digital platform for reporting public infrastructure issues and organizing complaints through AI-assisted categorization.

## 🔮 Future Enhancements

- GPS-based location detection.
- Improved AI classification with a larger dataset.
- Email notifications for status updates.
- Individual user authentication.
- Live website deployment.

## ⚠️ Disclaimer

CivicFix AI is an educational prototype developed for learning and demonstration purposes. It is not an official government complaint platform and is not intended for production use in its current form.

## 👩‍💻 Developer

**CivicFix AI Project**

Built using Python, Flask, Machine Learning, HTML, CSS, and SQLite.

---

⭐ If you find this project interesting, feel free to explore its features!
