# TaskFlow Pro - Modern Todo Management System

A feature-rich task management system built with Flask and modern web technologies, offering a beautiful UI and powerful functionality.

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.12%20tested-blue.svg)
![Flask](https://img.shields.io/badge/flask-v3.1.3-green.svg)
## ScreenShot 
![image](https://github.com/user-attachments/assets/3bcaa2ef-7ee1-4770-9bba-d643eb4761cf)


## ✨ Features

- 🎯 Task Management
  - Create, update, and delete tasks
  - Set task priorities (Low, Medium, High)
  - Categorize tasks (Work, Personal, Shopping, Study)
  - Track progress with progress bars
  - Set due dates and descriptions

- 🎨 Modern UI/UX
  - Responsive design with Tailwind CSS
  - Dark mode support
  - Drag and drop task reordering
  - Smooth animations and transitions
  - Interactive progress bars
  - Status indicators

- 📊 Organization & Filtering
  - Search tasks
  - Filter by status (Active/Completed)
  - Sort by due date, priority, or creation date
  - Calendar view for scheduled tasks
  - Category and priority color coding

- 📱 User Experience
  - Toast notifications
  - Loading indicators
  - Keyboard shortcuts
  - Confirmation dialogs
  - File backup system

## 🚀 Tech Stack

- **Backend:**
  - Python with Flask
  - RESTful API architecture
  - JSON file-based storage
  - Automatic backup system

- **Frontend:**
  - HTML5 / CSS3 / JavaScript
  - Tailwind CSS for styling
  - Font Awesome icons
  - Chart.js for statistics
  - Animate.css for animations

## 📦 Installation

1. Clone the repository:
```bash
git clone https://github.com/technoob05/TaskFlow-Pro---Modern-Todo-Management-System.git
cd TaskFlow-Pro---Modern-Todo-Management-System
```

2. Create and activate a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # For Unix
venv\Scripts\activate     # For Windows
```

3. Install Python dependencies:
```bash
pip install -r requirements.txt
```

4. Start the application (static assets are already in `static/`):
```bash
python app.py
```

The application will be available at `http://localhost:5000`

## 🔧 Configuration

The development entrypoint uses `todos.json` and `backups/` relative to the working directory. Run the app from the repository root for its bundled static assets. Use only in a trusted development environment: the current entrypoint enables Flask debug mode and binds to all interfaces.

## 🧪 Tests

Run the Flask route regression tests without touching existing todos or backups:

```bash
python -m unittest discover -s tests -v
```

### Persistence model (optional Lean 4.35.0)

```sh
lean formal/AtomicSave.lean
```

The model proves an atomic-save contract for a single writer: failed backup,
staged write, flush or replacement leaves the old destination unchanged;
a successful replacement publishes the complete new payload. The Python
regressions exercise the actual Flask routes with injected I/O failures
and temporary synthetic task files. The proof assumes same-filesystem atomic
replacement and does not prove Python code, concurrent updates, filesystem
crash durability, or directory fsync after sudden power loss.

## 📝 Usage

### Task Management

- Create a new task: Click the "Thêm công việc mới" button
- Edit a task: Click the edit icon or double-click the task
- Delete a task: Click the delete icon and confirm
- Mark as complete: Check the task's checkbox

### Keyboard Shortcuts

- `Alt + N`: Create new task
- `Alt + F`: Focus search bar
- `Esc`: Close modal

### Filtering and Sorting

- Use the search bar to find specific tasks
- Filter tasks by status using the dropdown
- Sort tasks by due date, priority, or creation date

## 🔒 Security

- Category, priority, and progress normalization
- CORS enabled
- File backups before saving
- No user authentication yet; keep the application on a trusted development machine

## 💡 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👥 Authors

- **Your Name** - *Initial work* - [YourGithub](https://github.com/yourusername)

## 🙏 Acknowledgments

- [Tailwind CSS](https://tailwindcss.com/) for the awesome styling framework
- [Font Awesome](https://fontawesome.com/) for icons
- [Chart.js](https://www.chartjs.org/) for statistics visualization
- [Animate.css](https://animate.style/) for animations

## 📸 Screenshots

(Add screenshots of your application here)

## 🔮 Future Features

- User authentication and accounts
- Task sharing and collaboration
- Mobile application
- Cloud synchronization
- Advanced statistics and reporting
- Task templates and recurring tasks
