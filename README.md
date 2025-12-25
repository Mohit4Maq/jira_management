# JIRA-Like Project Management System

A fully-functional, professional project management web application built with Python and NiceGUI, featuring a Kanban board with drag-and-drop functionality, advanced filtering, and statistics reporting.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![NiceGUI](https://img.shields.io/badge/NiceGUI-Latest-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

## ✨ Features

### Core Functionality
- **📋 Kanban Board**: Visual board with columns for Backlog, To Do, In Progress, and Done
- **🎯 Drag & Drop**: Intuitive drag-and-drop to move issues between statuses
- **➕ Issue Management**: Create, edit, and view detailed issue information
- **🔍 Search & Filter**: Real-time search across issues with filters for assignee and priority
- **📊 Statistics Dashboard**: Visual reports showing issue distribution by status, priority, and assignee
- **🎨 Professional UI**: JIRA-inspired design with smooth animations and hover effects

### Issue Tracking
Each issue includes:
- **Unique Key**: Auto-generated identifier (e.g., PROJ-1234)
- **Title & Description**: Clear summary and detailed information
- **Status**: Workflow state (Backlog, To Do, In Progress, Done)
- **Priority**: Urgency level (High, Medium, Low) with color coding
- **Assignee**: Person responsible for the issue
- **Creator**: Person who created the issue
- **Timestamps**: Creation and last update date/time

### Technical Highlights
- **Modular Architecture**: Clean separation of models, business logic, and UI
- **In-Memory Storage**: Fast, ready-to-run with sample data
- **Database-Ready**: Commented guidance for SQLite migration
- **Responsive Design**: Works on desktop and tablet devices
- **Custom Styling**: JIRA-inspired CSS with smooth transitions

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Clone or download this repository**
   ```bash
   cd /Users/mohitchand/Python/Jira_equi
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On macOS/Linux
   # or
   venv\Scripts\activate  # On Windows
   ```

3. **Install dependencies**
   ```bash
   pip install nicegui
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Access the app**
   Open your browser and navigate to:
   ```
   http://localhost:8080
   ```

That's it! The application will launch with sample data already loaded.

## 📖 Usage Guide

### Creating a New Issue
1. Click the **"New Issue"** button in the top-right header
2. Fill in the required information:
   - **Title** (required): Brief summary of the issue
   - **Description** (optional): Detailed information
   - **Status**: Choose the workflow state
   - **Priority**: Set urgency level
   - **Assignee**: Assign to a team member
3. Click **"Save"** to create the issue

### Editing an Issue
1. Click on any issue card in the Kanban board
2. A dialog will open with all issue details
3. Modify any fields as needed
4. Click **"Save"** to update the issue

### Moving Issues (Drag & Drop)
1. Click and hold an issue card
2. Drag it to the desired status column
3. Release to drop - the issue status updates automatically
4. A notification confirms the move

### Searching & Filtering
- **Search Bar**: Type keywords to search across keys, titles, descriptions, and assignees
- **Assignee Filter**: Select a specific assignee or "All"
- **Priority Filter**: Filter by High, Medium, Low, or "All"
- **Clear Filters**: Reset all filters with one click

### Viewing Statistics
1. Click the **"Statistics"** button in the header
2. View issue counts by:
   - Status (Backlog, To Do, In Progress, Done)
   - Priority (High, Medium, Low)
   - Assignee (sorted by count)

## 🏗️ Architecture

### Project Structure
```
Jira_equi/
├── app.py          # Main application file
└── README.md       # This file
```

### Code Organization

#### Data Models (`app.py` lines 1-70)
- `Status`: Enumeration for workflow states
- `Priority`: Enumeration for priority levels
- `Issue`: Dataclass representing an issue/ticket

#### Business Logic (`app.py` lines 71-250)
- `IssueManager`: Handles all CRUD operations
  - `create_issue()`: Add new issues
  - `update_issue()`: Modify existing issues
  - `delete_issue()`: Remove issues
  - `search_issues()`: Advanced filtering
  - `get_statistics()`: Generate reports

#### UI Components (`app.py` lines 251-450)
- `create_issue_card()`: Renders draggable issue cards
- `create_kanban_column()`: Builds status columns
- `show_issue_dialog()`: Create/edit dialogs
- `create_search_bar()`: Search and filter controls
- `show_statistics()`: Statistics dashboard

#### Main Application (`app.py` lines 451-end)
- `main()`: Application setup and layout
- Custom CSS styling
- Event handlers and routing

## 🎨 Customization

### Changing Colors
Edit the CSS variables in `app.py`:
```python
:root {
    --primary-color: #0052cc;      # Main brand color
    --secondary-color: #172b4d;    # Secondary color
    --success-color: #36b37e;      # Success messages
    --warning-color: #ff8b00;      # Warnings
    --danger-color: #de350b;       # Errors
    --bg-color: #f4f5f7;          # Background
    --card-bg: #ffffff;           # Card background
    --border-color: #dfe1e6;      # Borders
}
```

### Adding New Statuses
1. Update the `Status` enum in `app.py`:
   ```python
   class Status(str, Enum):
       BACKLOG = "Backlog"
       TODO = "To Do"
       IN_PROGRESS = "In Progress"
       REVIEW = "In Review"     # New status
       DONE = "Done"
   ```

2. Add color mapping:
   ```python
   def get_status_color(status: Status) -> str:
       colors = {
           Status.BACKLOG: "#616161",
           Status.TODO: "#1976d2",
           Status.IN_PROGRESS: "#f57c00",
           Status.REVIEW: "#9c27b0",  # New color
           Status.DONE: "#388e3c"
       }
       return colors.get(status, "#757575")
   ```

### Modifying Priority Levels
Similar to statuses, edit the `Priority` enum and `get_priority_color()` function.

## 💾 Database Migration

Currently, the app uses in-memory storage. To migrate to SQLite:

### 1. Import SQLite
```python
import sqlite3
from contextlib import contextmanager
```

### 2. Create Database Schema
```python
def init_database():
    conn = sqlite3.connect('issues.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS issues (
            id TEXT PRIMARY KEY,
            key TEXT UNIQUE NOT NULL,
            title TEXT NOT NULL,
            description TEXT,
            status TEXT NOT NULL,
            priority TEXT NOT NULL,
            assignee TEXT NOT NULL,
            creator TEXT NOT NULL,
            created_at TIMESTAMP NOT NULL,
            updated_at TIMESTAMP NOT NULL
        )
    ''')
    conn.commit()
    conn.close()
```

### 3. Update IssueManager
Replace the `self.issues` dictionary with SQL queries:

```python
class IssueManager:
    def __init__(self):
        self.db_path = 'issues.db'
        init_database()
    
    def create_issue(self, issue: Issue) -> Issue:
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO issues VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            issue.id, issue.key, issue.title, issue.description,
            issue.status.value, issue.priority.value, issue.assignee,
            issue.creator, issue.created_at, issue.updated_at
        ))
        conn.commit()
        conn.close()
        return issue
    
    # Similar updates for get, update, delete, search methods...
```

### 4. Add Data Persistence
With SQLite, data persists between runs automatically.

## 🔧 Advanced Features (Optional Extensions)

### Sprint Management
Add sprint tracking to organize work into time-boxed iterations:
- Create new sprints with start/end dates
- Move issues into active sprint
- Track sprint velocity and burndown

### Epic Linking
Implement parent-child relationships:
- Create epics (large features)
- Link issues to epics
- Track epic progress

### User Authentication
Add login/logout functionality:
- User registration and login
- Role-based permissions (Admin, Developer, Viewer)
- Assignee dropdown from authenticated users

### Comments & Activity Log
Track issue history:
- Add comments to issues
- Log status changes
- Display activity timeline

### File Attachments
Allow file uploads:
- Attach documents, images, or files to issues
- Store in filesystem or database
- Display thumbnails for images

### Email Notifications
Send notifications on events:
- Issue assigned to user
- Status changed
- Comments added

## 🐛 Troubleshooting

### Port Already in Use
If port 8080 is occupied, change it in `app.py`:
```python
ui.run(
    title="JIRA-Like Project Management",
    port=8081,  # Change to any available port
    reload=False,
    show=True,
    dark=False
)
```

### Module Not Found: nicegui
Install NiceGUI:
```bash
pip install nicegui
```

### Browser Doesn't Open Automatically
Manually navigate to `http://localhost:8080` in your browser.

### Drag and Drop Not Working
Ensure you're using a modern browser (Chrome, Firefox, Safari, or Edge). Internet Explorer is not supported.

## 📝 Development Notes

### Sample Data
The application loads 6 sample issues on startup. Remove or modify `_init_sample_data()` in `IssueManager` to start with a clean slate.

### Hot Reload
For development, enable hot reload:
```python
ui.run(
    title="JIRA-Like Project Management",
    port=8080,
    reload=True,  # Change to True
    show=True,
    dark=False
)
```

### Dark Mode
To enable dark mode:
```python
ui.run(
    title="JIRA-Like Project Management",
    port=8080,
    reload=False,
    show=True,
    dark=True  # Change to True
)
```

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. **Report Bugs**: Open an issue describing the problem
2. **Suggest Features**: Propose new functionality
3. **Submit Pull Requests**: Fix bugs or add features
4. **Improve Documentation**: Help others understand the code

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- **NiceGUI**: Built on the excellent [NiceGUI](https://nicegui.io/) framework
- **JIRA**: UI/UX inspired by Atlassian JIRA
- **Material Design**: Icons and components from Material Design

## 📞 Support

If you encounter issues or have questions:
- Check the Troubleshooting section above
- Review the NiceGUI documentation: https://nicegui.io/
- Open an issue in this repository

## 🎯 Roadmap

Future enhancements planned:
- [ ] SQLite persistence
- [ ] User authentication system
- [ ] Sprint management
- [ ] Epic linking
- [ ] Comments and activity log
- [ ] File attachments
- [ ] Email notifications
- [ ] REST API
- [ ] Mobile app
- [ ] Export to CSV/PDF

---

**Built with ❤️ using Python and NiceGUI**

*Last updated: December 25, 2025*
