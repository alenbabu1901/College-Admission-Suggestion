🎓 College Admission Suggestion System

    Smart ML-powered college recommendation system for KEAM students in Kerala. Get personalized college suggestions based on your rank, course preference, and location.

🎯 Features

    - 🧠 Automatic ML algorithm selection for best accuracy
    - 👨‍🎓 Student-friendly web interface  
    - ⚙️ Admin panel for data management
    - 📱 Responsive design (works on all devices)
    - ⚡ Instant predictions
    - 🎯 Personalized recommendations based on KEAM rank, course, and location

🛠️ Tech Stack

    - Frontend: HTML, CSS, Bootstrap, Flask Templates
    - Backend: Python, Flask, SQLite
    - ML Algorithms: Linear/Polynomial Regression, Random Forest, SVR, Neural Networks
    - GUI: Tkinter (Admin interface)
    - Auto-selection of best performing algorithm

🏗️ Architecture

    Dual-interface system: Web app for students + Desktop GUI for admins
    - Main Launcher → USER (Flask Web) / ADMIN (Tkinter GUI)
    - ML Pipeline: Auto-evaluates 4 algorithms, selects best performer
    - Database: SQLite with college data and prediction columns

🗂️ Project Structure

    College-Admission-Suggestion/
    ├── main.py              # Launcher GUI
    ├── templates/           # Flask HTML templates  
    ├── codes/              # Core modules (Flask app, admin GUI, database)
    ├── ml_final_models/    # ML algorithm implementations
    ├── data/               # Training datasets (2017-2022)
    └── DB/                 # SQLite database

🚀 Quick Start

    Requirements: Python 3.7+

    ```bash
    git clone https://github.com/alenbabu1901/College-Admission-Suggestion.git
    cd College-Admission-Suggestion
    pip install -r requirements.txt
    python main.py
    ```
    First time setup: Click ADMIN → CREATE TABLE

💻 Usage

    Students: Go to website once hosted in cloud servers or access through http://127.0.0.1:5000 or http://localhost:5000 in browser
    Admins: Click ADMIN → Manage college database, test ML models
            Click USER → Enter KEAM rank, course, location → Get recommendations(for admins to test)

🤖 How It Works

    1. Trains 4 ML models on historical admission data (2017-2022)
    2. Automatically selects best performing algorithm
    3. Processes your input (rank, course, location)  
    4. Generates personalized college recommendations

⚙️ Configuration

    - Database: SQLite3 (DB/db1.db)
    - Web Server: Flask (localhost:5000)
    - Training Data: 2017-2022 admission records
    - Response Time: <2 seconds
    - Cross-platform compatible

🤝 Contributing

    1. Fork the project
    2. Create feature branch (`git checkout -b feature/NewFeature`)
    3. Commit changes (`git commit -m 'Add NewFeature'`)
    4. Push to branch (`git push origin feature/NewFeature`)
    5. Open Pull Request

📄 License

    Academic research project - available for educational purposes.

📞 Contact

    - GitHub: @alenbabu1901
    - Mail: alenbabu524@gmail.com
    - Repository: https://github.com/alenbabu1901/College-Admission-Suggestion
    - Issues: Report bugs or suggestions on GitHub Issues
    

---

Built with ❤️ for KEAM students in Kerala  
*This tool guides you, but the final decision is yours. Trust the data, trust yourself!* ✨