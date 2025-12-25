# Quick Start Guide

## Installation (3 Easy Steps)

### Step 1: Setup Environment
```bash
# On macOS/Linux
python3 -m venv venv
source venv/bin/activate

# On Windows
python -m venv venv
venv\Scripts\activate
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Run the Application
```bash
python app.py
```

**Or use the quick start script:**
```bash
# macOS/Linux
./start.sh

# Windows
start.bat
```

## First Time Using the App

### 1. Access the Application
Open your browser and go to: **http://localhost:8080**

### 2. Explore the Sample Data
The app comes with 6 sample issues already loaded to help you understand how it works.

### 3. Try These Actions

#### Create Your First Issue
1. Click **"New Issue"** button (top-right)
2. Enter title: "Test my first issue"
3. Select status, priority, and assignee
4. Click **"Save"**

#### Move an Issue with Drag & Drop
1. Click and hold any issue card
2. Drag it to another column
3. Release to drop
4. Notice the status updates automatically!

#### Edit an Issue
1. Click on any issue card
2. The edit dialog opens
3. Modify any field
4. Click **"Save"**

#### Search and Filter
1. Type in the search box to find issues
2. Use the **Assignee** dropdown to filter by person
3. Use the **Priority** dropdown to filter by urgency
4. Click **"Clear Filters"** to reset

#### View Statistics
1. Click **"Statistics"** button (top-right)
2. See breakdown by status, priority, and assignee

## Key Features Overview

| Feature | Description | How to Use |
|---------|-------------|------------|
| **Kanban Board** | Visual workflow board | View issues organized by status |
| **Drag & Drop** | Move issues between columns | Click, drag, and drop issue cards |
| **Create Issues** | Add new tickets | Click "New Issue" button |
| **Edit Issues** | Update ticket details | Click on any issue card |
| **Search** | Find specific issues | Type in search bar |
| **Filters** | Filter by assignee/priority | Use dropdown menus |
| **Statistics** | View project metrics | Click "Statistics" button |

## Issue Card Anatomy

```
┌─────────────────────────────┐
│ PROJ-1234          [HIGH]   │ ← Key & Priority Badge
│                             │
│ Fix login redirect bug      │ ← Title
│                             │
│ 👤 Alice Johnson           │ ← Assignee
└─────────────────────────────┘
```

**Color Coding:**
- **Red Badge** = High Priority
- **Orange Badge** = Medium Priority  
- **Green Badge** = Low Priority

## Status Columns

| Column | Purpose | Color |
|--------|---------|-------|
| **Backlog** | Future work, not yet started | Gray |
| **To Do** | Ready to start | Blue |
| **In Progress** | Currently being worked on | Orange |
| **Done** | Completed work | Green |

## Tips & Tricks

### Keyboard Shortcuts
- **Esc** - Close dialogs
- **Ctrl+R** - Refresh page

### Best Practices
1. **Use descriptive titles** - Make it clear what the issue is about
2. **Add detailed descriptions** - Help team members understand context
3. **Assign issues** - Make clear who's responsible
4. **Set priorities** - Identify urgent work
5. **Move issues regularly** - Keep the board up to date

### Common Workflows

#### Bug Fix Workflow
1. Create issue with priority "High"
2. Assign to developer
3. Move to "To Do"
4. Developer moves to "In Progress" when starting
5. Move to "Done" when fixed

#### Feature Development
1. Create issue in "Backlog"
2. During planning, move to "To Do"
3. Assign to developer
4. Move through "In Progress" to "Done"

## Troubleshooting

### Can't drag issues?
- Make sure you're clicking on the card (not the text)
- Try a different browser (Chrome, Firefox, Safari recommended)

### Port already in use?
Edit `app.py` and change:
```python
ui.run(port=8081)  # Change 8080 to another port
```

### Changes not saving?
- Check the browser console for errors (F12)
- Restart the application
- Clear browser cache

## Next Steps

### Learn More
- Read the full `README.md` for detailed documentation
- Explore the code in `app.py` - it's well-commented!
- Check out NiceGUI docs: https://nicegui.io/

### Customize
- Change colors in the CSS section of `app.py`
- Add new statuses or priority levels
- Modify sample data in `_init_sample_data()`

### Extend
- Add SQLite database (see README.md)
- Implement user authentication
- Add sprint management
- Create REST API

## Need Help?

1. Check this guide
2. Read the main README.md
3. Review the code comments in app.py
4. Visit NiceGUI documentation

---

**Happy Project Managing! 🚀**
