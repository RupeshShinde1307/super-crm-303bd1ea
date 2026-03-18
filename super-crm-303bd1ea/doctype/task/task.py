Certainly! Below is the code for the Frappe application based on the provided DocType schema for "Task" in the "Task Management" module.

### 1. Python Controller (`task.py`)

```python
# task_management/task_management/doctype/task/task.py

from frappe.model.document import Document
import frappe
from frappe.utils import nowdate

class Task(Document):
    def validate(self):
        self.validate_due_date()
        self.validate_status()

    def validate_due_date(self):
        if self.due_date and self.due_date < nowdate():
            frappe.throw("Due Date cannot be in the past.")

    def validate_status(self):
        valid_statuses = ["Open", "In Progress", "Completed", "Cancelled"]
        if self.status not in valid_statuses:
            frappe.throw(f"Status must be one of {', '.join(valid_statuses)}.")
```

### 2. Client Script (`task.js`)

```javascript
// task_management/task_management/doctype/task/task.js

frappe.ui.form.on('Task', {
    refresh: function(frm) {
        if (!frm.doc.__islocal && frm.doc.status !== 'Completed') {
            frm.add_custom_button(__('Mark as Completed'), function() {
                frm.set_value('status', 'Completed');
                frm.save();
            });
        }
    },
    due_date: function(frm) {
        if (frm.doc.due_date && frm.doc.due_date < frappe.datetime.get_today()) {
            frappe.msgprint(__('Due Date cannot be in the past.'));
            frm.set_value('due_date', '');
        }
    }
});
```

### 3. Server Script (Optional)

If you need a server script for additional server-side logic, you can create one. Here's an example of a server script that sends a notification when a task is assigned:

```python
# task_management/task_management/doctype/task/task_server_script.py

import frappe

def notify_assigned_user(doc, method):
    if doc.assigned_to:
        user_email = frappe.get_value("User", doc.assigned_to, "email")
        if user_email:
            frappe.sendmail(
                recipients=[user_email],
                subject=f"New Task Assigned: {doc.task_name}",
                message=f"You have been assigned a new task: {doc.task_name}. Due Date: {doc.due_date}"
            )

# Hook this function to the Task doctype events
# In hooks.py, add:
# doc_events = {
#     "Task": {
#         "after_insert": "task_management.task_management.doctype.task.task_server_script.notify_assigned_user"
#     }
# }
```

### Notes:
- The Python controller includes validation for the due date and status fields.
- The client script provides a button to mark tasks as completed and checks for past due dates.
- The server script is optional and demonstrates how to send an email notification when a task is assigned. You need to add the hook in `hooks.py` to connect the server script to the Task doctype events.

Make sure to adjust the paths and module names according to your application's structure.