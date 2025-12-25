"""
JIRA-Like Project Management System
A modern, fully-functional project management web application built with NiceGUI.
Features: Kanban board, drag-and-drop, ticket management, search & filters.
"""

from nicegui import ui, app
from fastapi import HTTPException
from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional, List, Dict
from enum import Enum
import uuid


# ============================================================================
# DATA MODELS
# ============================================================================

class Status(str, Enum):
    """Issue status enumeration"""
    BACKLOG = "Backlog"
    TODO = "To Do"
    IN_PROGRESS = "In Progress"
    DONE = "Done"


class Priority(str, Enum):
    """Issue priority enumeration"""
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"


@dataclass
class Issue:
    """
    Represents a project issue/ticket.
    
    Attributes:
        key: Unique identifier (e.g., PROJ-123)
        title: Short summary of the issue
        description: Detailed description
        status: Current workflow status
        priority: Issue priority level
        assignee: Person assigned to the issue
        creator: Person who created the issue
        created_at: Creation timestamp
        updated_at: Last update timestamp
        id: Internal UUID for database operations
    """
    title: str
    description: str = ""
    status: Status = Status.BACKLOG
    priority: Priority = Priority.MEDIUM
    assignee: str = "Unassigned"
    creator: str = "System"
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    key: str = ""
    
    def __post_init__(self):
        """Generate issue key if not provided"""
        if not self.key:
            # Generate key based on timestamp to ensure uniqueness
            timestamp = int(self.created_at.timestamp() * 1000)
            self.key = f"PROJ-{timestamp % 10000}"


# ============================================================================
# DATA STORAGE & BUSINESS LOGIC
# ============================================================================

class IssueManager:
    """
    Manages all issue CRUD operations and provides query functionality.
    Currently uses in-memory storage.
    
    To switch to SQLite:
    1. Import sqlite3
    2. Create database connection in __init__
    3. Replace self.issues dict with database queries
    4. Add SQL schema creation
    """
    
    def __init__(self):
        self.issues: Dict[str, Issue] = {}
        self._init_sample_data()
    
    def _init_sample_data(self):
        """Initialize with sample issues for demonstration"""
        sample_issues = [
            Issue(
                title="Design user authentication system",
                description="Create login/signup flow with JWT authentication",
                status=Status.IN_PROGRESS,
                priority=Priority.HIGH,
                assignee="Alice Johnson",
                creator="Bob Smith"
            ),
            Issue(
                title="Implement search functionality",
                description="Add full-text search across all issues",
                status=Status.TODO,
                priority=Priority.MEDIUM,
                assignee="Charlie Brown",
                creator="Alice Johnson"
            ),
            Issue(
                title="Fix mobile responsiveness",
                description="Kanban board doesn't display correctly on mobile devices",
                status=Status.BACKLOG,
                priority=Priority.HIGH,
                assignee="Diana Prince",
                creator="Bob Smith"
            ),
            Issue(
                title="Add export to CSV feature",
                description="Allow users to export filtered issues to CSV",
                status=Status.BACKLOG,
                priority=Priority.LOW,
                assignee="Unassigned",
                creator="Charlie Brown"
            ),
            Issue(
                title="Setup CI/CD pipeline",
                description="Configure GitHub Actions for automated testing and deployment",
                status=Status.DONE,
                priority=Priority.HIGH,
                assignee="Alice Johnson",
                creator="Bob Smith"
            ),
            Issue(
                title="Write API documentation",
                description="Document all REST endpoints with examples",
                status=Status.IN_PROGRESS,
                priority=Priority.MEDIUM,
                assignee="Bob Smith",
                creator="Alice Johnson"
            ),
        ]
        
        for issue in sample_issues:
            self.issues[issue.id] = issue
    
    def create_issue(self, issue: Issue) -> Issue:
        """Create a new issue"""
        self.issues[issue.id] = issue
        return issue
    
    def update_issue(self, issue_id: str, **kwargs) -> Optional[Issue]:
        """Update an existing issue"""
        if issue_id in self.issues:
            issue = self.issues[issue_id]
            for key, value in kwargs.items():
                if hasattr(issue, key):
                    setattr(issue, key, value)
            issue.updated_at = datetime.now()
            return issue
        return None
    
    def delete_issue(self, issue_id: str) -> bool:
        """Delete an issue"""
        if issue_id in self.issues:
            del self.issues[issue_id]
            return True
        return False
    
    def get_issue(self, issue_id: str) -> Optional[Issue]:
        """Get a single issue by ID"""
        return self.issues.get(issue_id)
    
    def get_all_issues(self) -> List[Issue]:
        """Get all issues"""
        return list(self.issues.values())
    
    def get_issues_by_status(self, status: Status) -> List[Issue]:
        """Get all issues with a specific status"""
        return [issue for issue in self.issues.values() if issue.status == status]
    
    def search_issues(self, query: str, status_filter: Optional[Status] = None,
                     assignee_filter: Optional[str] = None,
                     priority_filter: Optional[Priority] = None) -> List[Issue]:
        """
        Search issues with optional filters.
        Searches across key, title, description, and assignee fields.
        """
        results = []
        query_lower = query.lower()
        
        for issue in self.issues.values():
            # Apply filters
            if status_filter and issue.status != status_filter:
                continue
            if assignee_filter and assignee_filter != "All" and issue.assignee != assignee_filter:
                continue
            if priority_filter and issue.priority != priority_filter:
                continue
            
            # Search in text fields
            if (query_lower in issue.key.lower() or
                query_lower in issue.title.lower() or
                query_lower in issue.description.lower() or
                query_lower in issue.assignee.lower()):
                results.append(issue)
        
        return results
    
    def get_unique_assignees(self) -> List[str]:
        """Get list of unique assignees"""
        assignees = set(issue.assignee for issue in self.issues.values())
        return sorted(list(assignees))
    
    def get_statistics(self) -> Dict:
        """Get issue statistics for reporting"""
        stats = {
            "total": len(self.issues),
            "by_status": {},
            "by_priority": {},
            "by_assignee": {}
        }
        
        for issue in self.issues.values():
            # Count by status
            status_name = issue.status.value
            stats["by_status"][status_name] = stats["by_status"].get(status_name, 0) + 1
            
            # Count by priority
            priority_name = issue.priority.value
            stats["by_priority"][priority_name] = stats["by_priority"].get(priority_name, 0) + 1
            
            # Count by assignee
            stats["by_assignee"][issue.assignee] = stats["by_assignee"].get(issue.assignee, 0) + 1
        
        return stats


# ============================================================================
# GLOBAL STATE
# ============================================================================

# Initialize issue manager
issue_manager = IssueManager()

# Search and filter state
search_query = ""
status_filter = None
assignee_filter = "All"
priority_filter = None


# REST endpoint to update issue status from drag-and-drop
@app.post('/api/move_issue')
async def move_issue(payload: dict):
    issue_id = payload.get('issue_id')
    status_value = payload.get('status')
    if not issue_id or not status_value:
        raise HTTPException(status_code=400, detail='Missing issue_id or status')
    try:
        target_status = Status(status_value)
    except ValueError:
        raise HTTPException(status_code=400, detail='Invalid status')
    issue = issue_manager.get_issue(issue_id)
    if not issue:
        raise HTTPException(status_code=404, detail='Issue not found')
    if issue.status != target_status:
        issue_manager.update_issue(issue_id, status=target_status)
    return {'ok': True}


# ============================================================================
# UI COMPONENTS
# ============================================================================

def get_priority_color(priority: Priority) -> str:
    """Get color for priority badge"""
    colors = {
        Priority.HIGH: "#d32f2f",
        Priority.MEDIUM: "#f57c00",
        Priority.LOW: "#388e3c"
    }
    return colors.get(priority, "#757575")


def get_status_color(status: Status) -> str:
    """Get color for status column"""
    colors = {
        Status.BACKLOG: "#616161",
        Status.TODO: "#1976d2",
        Status.IN_PROGRESS: "#f57c00",
        Status.DONE: "#388e3c"
    }
    return colors.get(status, "#757575")


async def show_issue_dialog(issue: Optional[Issue] = None):
    """
    Show dialog for creating or editing an issue.
    If issue is None, creates a new issue. Otherwise, edits existing issue.
    """
    is_edit = issue is not None
    
    # Initialize form values
    if is_edit:
        title_value = issue.title
        desc_value = issue.description
        status_value = issue.status.value
        priority_value = issue.priority.value
        assignee_value = issue.assignee
    else:
        title_value = ""
        desc_value = ""
        status_value = Status.BACKLOG.value
        priority_value = Priority.MEDIUM.value
        assignee_value = "Unassigned"
    
    # Get assignee options
    assignees = issue_manager.get_unique_assignees()
    if "Unassigned" not in assignees:
        assignees.insert(0, "Unassigned")
    
    def save_issue():
        """Validate and save the issue"""
        if not title_input.value or not title_input.value.strip():
            ui.notify("Title is required!", color="negative")
            return
        
        if is_edit:
            # Update existing issue
            issue_manager.update_issue(
                issue.id,
                title=title_input.value.strip(),
                description=desc_input.value.strip(),
                status=Status(status_select.value),
                priority=Priority(priority_select.value),
                assignee=assignee_select.value
            )
            ui.notify(f"Issue {issue.key} updated successfully!", color="positive")
        else:
            # Create new issue
            new_issue = Issue(
                title=title_input.value.strip(),
                description=desc_input.value.strip(),
                status=Status(status_select.value),
                priority=Priority(priority_select.value),
                assignee=assignee_select.value,
                creator="Current User"  # In real app, get from auth system
            )
            issue_manager.create_issue(new_issue)
            ui.notify(f"Issue {new_issue.key} created successfully!", color="positive")
        
        dialog.close()
        refresh_board()
    
    # Create dialog
    with ui.dialog() as dialog, ui.card().classes('w-full max-w-2xl'):
        ui.label(f"{'Edit' if is_edit else 'Create'} Issue").classes('text-2xl font-bold mb-4')
        
        with ui.column().classes('w-full gap-4'):
            # Title input
            title_input = ui.input(
                label="Title *",
                placeholder="Enter issue title",
                value=title_value
            ).classes('w-full')
            
            # Description input
            desc_input = ui.textarea(
                label="Description",
                placeholder="Enter detailed description",
                value=desc_value
            ).classes('w-full').props('rows=5')
            
            # Status select
            status_select = ui.select(
                label="Status",
                options=[s.value for s in Status],
                value=status_value
            ).classes('w-full')
            
            # Priority select
            priority_select = ui.select(
                label="Priority",
                options=[p.value for p in Priority],
                value=priority_value
            ).classes('w-full')
            
            # Assignee select with autocomplete
            assignee_select = ui.select(
                label="Assignee",
                options=assignees,
                value=assignee_value,
                with_input=True
            ).classes('w-full')
            
            # Action buttons
            with ui.row().classes('w-full justify-end gap-2 mt-4'):
                ui.button('Cancel', on_click=dialog.close).props('flat')
                ui.button(
                    'Save',
                    on_click=save_issue,
                    color='primary'
                ).props('unelevated')
    
    dialog.open()


def create_issue_card(issue: Issue, container):
    """
    Create a draggable issue card component.
    
    Args:
        issue: The issue to display
        container: Parent container for refresh purposes
    """
    priority_color = get_priority_color(issue.priority)
    
    # Plain HTML draggable card; JS sets dataTransfer payload
    with ui.card().classes('issue-card cursor-pointer hover:shadow-lg transition-shadow').props(f'draggable=true data-issue-id="{issue.id}"') as card:
        card.style(f'border-left: 4px solid {priority_color}')
        card._props['data-issue-id'] = issue.id
        
        # Card header with key and priority
        with ui.row().classes('w-full justify-between items-center mb-2'):
            ui.label(issue.key).classes('text-sm font-mono text-blue-600')
            ui.badge(issue.priority.value).style(f'background-color: {priority_color}; color: white;')
        
        # Issue title
        ui.label(issue.title).classes('text-base font-semibold mb-2 line-clamp-2')
        
        # Assignee
        with ui.row().classes('items-center gap-2'):
            ui.icon('person').classes('text-gray-500 text-sm')
            ui.label(issue.assignee).classes('text-sm text-gray-600')
        
        # Click to edit
        card.on('click', lambda: show_issue_dialog(issue))


def create_kanban_column(status: Status, board_container):
    """
    Create a Kanban column for a specific status.
    
    Args:
        status: The status this column represents
        board_container: Parent container for refresh
    """
    # Get issues for this status (apply current filters)
    if search_query or assignee_filter != "All" or priority_filter:
        all_filtered = issue_manager.search_issues(
            search_query,
            status_filter=None,  # Don't filter by status in search, show in respective columns
            assignee_filter=assignee_filter,
            priority_filter=priority_filter
        )
        issues = [i for i in all_filtered if i.status == status]
    else:
        issues = issue_manager.get_issues_by_status(status)
    
    column_color = get_status_color(status)
    
    with ui.column().classes('kanban-column flex-1 min-w-[280px]') as column:
        # Column header
        with ui.card().classes('w-full').style(f'background-color: {column_color}; color: white;'):
            with ui.row().classes('w-full justify-between items-center'):
                ui.label(status.value).classes('text-lg font-bold')
                badge = ui.badge(str(len(issues))).style('background-color: rgba(255,255,255,0.3);')
                badge._props['data-status-count'] = status.value
        
        # Drop zone implemented via plain div; JS handles drop
        with ui.element('div').classes('drop-zone flex-1 gap-3 p-2 min-h-[200px]').props(f'data-status="{status.value}"'):
            # Issue cards
            for issue in issues:
                create_issue_card(issue, board_container)


def refresh_board():
    """Refresh the entire Kanban board"""
    board_container.clear()
    with board_container:
        create_kanban_board()


def create_kanban_board():
    """Create the main Kanban board with all columns"""
    with ui.row().classes('w-full gap-4 kanban-board'):
        for status in Status:
            create_kanban_column(status, board_container)


def create_search_bar():
    """Create search and filter controls"""
    global search_query, assignee_filter, priority_filter
    
    with ui.card().classes('w-full mb-4'):
        with ui.row().classes('w-full gap-4 items-end flex-wrap'):
            # Search input
            search_input = ui.input(
                label="Search",
                placeholder="Search by key, title, assignee...",
                value=search_query
            ).classes('flex-1 min-w-[250px]').props('clearable')
            search_input.on('input', lambda e: update_search(e.sender.value))
            
            # Assignee filter
            assignees = ["All"] + issue_manager.get_unique_assignees()
            assignee_select = ui.select(
                label="Assignee",
                options=assignees,
                value=assignee_filter
            ).classes('w-48')
            assignee_select.on('update:model-value', lambda e: update_assignee_filter(e.args))
            
            # Priority filter
            priority_options = ["All"] + [p.value for p in Priority]
            priority_select = ui.select(
                label="Priority",
                options=priority_options,
                value="All"
            ).classes('w-48')
            priority_select.on('update:model-value', lambda e: update_priority_filter(e.args))
            
            # Clear filters button
            ui.button(
                'Clear Filters',
                on_click=clear_filters,
                icon='clear'
            ).props('flat')


def update_search(query: str):
    """Update search query and refresh board"""
    global search_query
    search_query = query
    refresh_board()


def update_assignee_filter(assignee: str):
    """Update assignee filter and refresh board"""
    global assignee_filter
    assignee_filter = assignee
    refresh_board()


def update_priority_filter(priority: str):
    """Update priority filter and refresh board"""
    global priority_filter
    priority_filter = None if priority == "All" else Priority(priority)
    refresh_board()


def clear_filters():
    """Clear all filters and refresh board"""
    global search_query, assignee_filter, priority_filter
    search_query = ""
    assignee_filter = "All"
    priority_filter = None
    refresh_board()


def show_statistics():
    """Show statistics dialog"""
    stats = issue_manager.get_statistics()
    
    with ui.dialog() as dialog, ui.card().classes('w-full max-w-2xl'):
        ui.label('Project Statistics').classes('text-2xl font-bold mb-4')
        
        with ui.column().classes('w-full gap-4'):
            # Total issues
            ui.label(f'Total Issues: {stats["total"]}').classes('text-xl')
            
            # By status
            ui.label('By Status:').classes('text-lg font-semibold mt-4')
            with ui.column().classes('pl-4'):
                for status, count in stats["by_status"].items():
                    with ui.row().classes('gap-2'):
                        ui.label(f'{status}:').classes('font-medium w-32')
                        ui.label(str(count))
            
            # By priority
            ui.label('By Priority:').classes('text-lg font-semibold mt-4')
            with ui.column().classes('pl-4'):
                for priority, count in stats["by_priority"].items():
                    with ui.row().classes('gap-2'):
                        ui.label(f'{priority}:').classes('font-medium w-32')
                        ui.label(str(count))
            
            # By assignee
            ui.label('By Assignee:').classes('text-lg font-semibold mt-4')
            with ui.column().classes('pl-4'):
                for assignee, count in sorted(stats["by_assignee"].items(), key=lambda x: x[1], reverse=True):
                    with ui.row().classes('gap-2'):
                        ui.label(f'{assignee}:').classes('font-medium w-48')
                        ui.label(str(count))
            
            # Close button
            with ui.row().classes('w-full justify-end mt-4'):
                ui.button('Close', on_click=dialog.close).props('flat')
    
    dialog.open()


# ============================================================================
# MAIN APPLICATION
# ============================================================================

def main():
    """Main application entry point"""
    
    # Apply custom CSS
    ui.add_head_html('''
        <style>
            :root {
                --primary-color: #0052cc;
                --secondary-color: #172b4d;
                --success-color: #36b37e;
                --warning-color: #ff8b00;
                --danger-color: #de350b;
                --bg-color: #f4f5f7;
                --card-bg: #ffffff;
                --border-color: #dfe1e6;
            }
            
            body {
                background-color: var(--bg-color);
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto', 'Oxygen', 'Ubuntu', 'Cantarell', 'Fira Sans', 'Droid Sans', 'Helvetica Neue', sans-serif;
            }
            
            .kanban-board {
                overflow-x: auto;
                padding-bottom: 1rem;
            }
            
            .kanban-column {
                background-color: #f4f5f7;
                border-radius: 8px;
                padding: 12px;
                display: flex;
                flex-direction: column;
                min-height: 420px;
                flex: 1 1 320px;
                min-width: 320px;
            }
            
            .issue-card {
                background-color: var(--card-bg);
                border: 1px solid var(--border-color);
                border-radius: 6px;
                padding: 12px;
                transition: all 0.2s ease;
            }
            
            .issue-card:hover {
                transform: translateY(-2px);
                box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
            }
            
            .drop-zone {
                background-color: rgba(255, 255, 255, 0.5);
                border-radius: 6px;
                min-height: 320px;
                flex: 1;
                display: flex;
                flex-direction: column;
                gap: 12px;
                width: 100%;
                box-sizing: border-box;
            }
            
            .drop-zone:hover {
                background-color: rgba(0, 82, 204, 0.05);
            }

            .drop-zone.drop-hover {
                background-color: rgba(0, 82, 204, 0.08);
            }
            
            .line-clamp-2 {
                display: -webkit-box;
                -webkit-line-clamp: 2;
                -webkit-box-orient: vertical;
                overflow: hidden;
            }
            
            /* Custom scrollbar */
            ::-webkit-scrollbar {
                width: 8px;
                height: 8px;
            }
            
            ::-webkit-scrollbar-track {
                background: #f1f1f1;
                border-radius: 4px;
            }
            
            ::-webkit-scrollbar-thumb {
                background: #888;
                border-radius: 4px;
            }
            
            ::-webkit-scrollbar-thumb:hover {
                background: #555;
            }
        </style>
    ''')
    
    # Drag-and-drop wiring (native HTML) that calls the API endpoint
    ui.add_head_html('''
        <script>
            let draggedIssueId = null;

            function updateStatusCounts() {
                document.querySelectorAll('[data-status-count]').forEach(badge => {
                    const status = badge.getAttribute('data-status-count');
                    const zone = document.querySelector(`.drop-zone[data-status="${status}"]`);
                    if (zone) {
                        const count = zone.querySelectorAll('.issue-card').length;
                        badge.textContent = count;
                    }
                });
            }

            function setupDragAndDrop() {
                const observer = new MutationObserver(function() {
                    setupDragHandlers();
                });

                observer.observe(document.body, {
                    childList: true,
                    subtree: true
                });

                setupDragHandlers();
            }

            function setupDragHandlers() {
                document.querySelectorAll('.issue-card[draggable="true"]').forEach(card => {
                    if (card.dataset.dragSetup) return;
                    card.dataset.dragSetup = 'true';
                    card.addEventListener('dragstart', function(e) {
                        draggedIssueId = this.dataset.issueId;
                        this.style.opacity = '0.5';
                        e.dataTransfer.effectAllowed = 'move';
                        e.dataTransfer.setData('text/plain', draggedIssueId);
                    });
                    card.addEventListener('dragend', function() {
                        this.style.opacity = '1';
                    });
                });

                document.querySelectorAll('.drop-zone').forEach(zone => {
                    if (zone.dataset.dropSetup) return;
                    zone.dataset.dropSetup = 'true';

                    zone.addEventListener('dragover', function(e) {
                        e.preventDefault();
                        e.dataTransfer.dropEffect = 'move';
                        this.classList.add('drop-hover');
                    });

                    zone.addEventListener('dragleave', function() {
                        this.classList.remove('drop-hover');
                    });

                    zone.addEventListener('drop', function(e) {
                        e.preventDefault();
                        this.classList.remove('drop-hover');

                        const issueId = e.dataTransfer.getData('text/plain') || draggedIssueId;
                        const targetStatus = this.dataset.status;

                        if (issueId && targetStatus) {
                            fetch('/api/move_issue', {
                                method: 'POST',
                                headers: { 'Content-Type': 'application/json' },
                                body: JSON.stringify({ issue_id: issueId, status: targetStatus })
                            }).then(res => {
                                if (res.ok) {
                                    const card = document.querySelector(`.issue-card[data-issue-id="${issueId}"]`);
                                    if (card) {
                                        this.appendChild(card);
                                        updateStatusCounts();
                                    } else {
                                        window.location.reload();
                                    }
                                } else {
                                    res.text().then(t => alert(t || 'Failed to move issue'));
                                }
                            }).catch(err => {
                                alert('Move failed');
                                console.error(err);
                            });
                        }
                    });
                });
            }

            document.addEventListener('DOMContentLoaded', setupDragAndDrop);
        </script>
    ''')
    
    # Header
    with ui.header().classes('items-center justify-between px-6 py-3').style('background-color: #0052cc;'):
        with ui.row().classes('items-center gap-4'):
            ui.icon('dashboard', size='32px').classes('text-white')
            ui.label('Project Management').classes('text-2xl font-bold text-white')
        
        with ui.row().classes('gap-2'):
            ui.button(
                'New Issue',
                on_click=lambda: show_issue_dialog(),
                icon='add',
                color='white'
            ).props('flat').classes('text-white')
            
            ui.button(
                'Statistics',
                on_click=show_statistics,
                icon='bar_chart',
                color='white'
            ).props('flat').classes('text-white')
    
    # Main content
    with ui.column().classes('w-full max-w-[1600px] mx-auto p-6 gap-4'):
        # Search and filters
        create_search_bar()
        
        # Kanban board container
        global board_container
        board_container = ui.column().classes('w-full')
        
        with board_container:
            create_kanban_board()
    
    # Footer
    with ui.footer().classes('px-6 py-3').style('background-color: #172b4d;'):
        ui.label('© 2025 Project Management System | Built with NiceGUI').classes('text-white text-sm')


# ============================================================================
# APPLICATION STARTUP
# ============================================================================

if __name__ in {"__main__", "__mp_main__"}:
    main()
    ui.run(
        title="JIRA-Like Project Management",
        port=8080,
        reload=False,
        show=True,
        dark=False
    )
