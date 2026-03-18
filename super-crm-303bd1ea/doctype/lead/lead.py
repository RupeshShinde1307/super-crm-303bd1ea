Certainly! Below is the code for the Frappe application based on the provided DocType schema for "Lead" in the "Lead Management" module.

### 1. Python Controller (`lead.py`)

```python
# lead_management/lead_management/doctype/lead/lead.py

from frappe.model.document import Document
import frappe

class Lead(Document):
    def validate(self):
        self.validate_status()

    def validate_status(self):
        valid_statuses = ['Open', 'Contacted', 'Converted', 'Lost']
        if self.status not in valid_statuses:
            frappe.throw(f"Invalid status: {self.status}. Must be one of {', '.join(valid_statuses)}.")

    def on_update(self):
        frappe.msgprint(f"Lead {self.lead_name} has been updated.")

    def before_save(self):
        if not self.source:
            self.source = "Unknown"
```

### 2. Client Script (`lead.js`)

```javascript
// lead_management/lead_management/doctype/lead/lead.js

frappe.ui.form.on('Lead', {
    refresh: function(frm) {
        if (frm.doc.status === 'Converted') {
            frm.add_custom_button(__('Create Opportunity'), function() {
                frappe.new_doc('Opportunity', {
                    lead: frm.doc.name,
                    lead_name: frm.doc.lead_name,
                    contact: frm.doc.contact
                });
            }, __('Create'));
        }
    },
    status: function(frm) {
        if (frm.doc.status === 'Lost') {
            frappe.msgprint(__('Please provide a reason for marking this lead as lost.'));
        }
    }
});
```

### 3. Server Script (Optional)

If you need a server script for additional server-side logic, here is an example:

```python
# lead_management/lead_management/doctype/lead/lead_server_script.py

# This script can be used to automatically assign leads to a sales team member
# based on the source of the lead.

import frappe

def assign_lead(doc, method):
    if doc.source == "Website":
        sales_user = frappe.db.get_single_value('Lead Settings', 'website_sales_user')
        if sales_user:
            frappe.share.add(doc.doctype, doc.name, sales_user, write=1, share=1)
            frappe.msgprint(f"Lead {doc.name} has been assigned to {sales_user}.")

# Hook this function to the 'before_insert' event in hooks.py
```

### Hooks Configuration (`hooks.py`)

To use the server script, you need to add a hook in your `hooks.py` file:

```python
# lead_management/hooks.py

doc_events = {
    "Lead": {
        "before_insert": "lead_management.lead_management.doctype.lead.lead_server_script.assign_lead"
    }
}
```

### Explanation

- **Python Controller**: Handles server-side logic, such as validation and setting default values.
- **Client Script**: Manages client-side interactions, such as form refresh actions and custom buttons.
- **Server Script**: Provides additional server-side logic, such as automatic lead assignment.
- **Hooks Configuration**: Connects server-side scripts to specific DocType events.

These scripts follow Frappe's best practices and coding conventions, ensuring a robust and maintainable application.