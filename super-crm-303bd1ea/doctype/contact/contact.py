Certainly! Below is the code for the `Contact` DocType in the "Contact Management" module of the `super-crm-303bd1ea` application.

### 1. Python Controller (`contact.py`)

```python
# contact.py

from frappe.model.document import Document
import frappe

class Contact(Document):
    def validate(self):
        self.validate_email()

    def validate_email(self):
        if self.email and not frappe.utils.validate_email_address(self.email):
            frappe.throw(f"Invalid email address: {self.email}")

    def before_save(self):
        self.set_full_name()

    def set_full_name(self):
        self.full_name = f"{self.first_name} {self.last_name}".strip()

    def on_update(self):
        frappe.msgprint(f"Contact {self.full_name} has been updated.")

    def on_trash(self):
        frappe.msgprint(f"Contact {self.full_name} has been deleted.")
```

### 2. Client Script (`contact.js`)

```javascript
// contact.js

frappe.ui.form.on('Contact', {
    refresh: function(frm) {
        if (!frm.is_new()) {
            frm.add_custom_button(__('Send Email'), function() {
                frappe.msgprint(__('Email functionality is not implemented yet.'));
            });
        }
    },
    email: function(frm) {
        if (frm.doc.email && !frappe.utils.validate_email(frm.doc.email)) {
            frappe.msgprint(__('Please enter a valid email address.'));
            frm.set_value('email', '');
        }
    }
});
```

### 3. Server Script (Optional)

If you need a server script for additional server-side logic, please specify the requirements. For now, the Python controller handles basic validation and logic.

### Explanation

- **Python Controller (`contact.py`)**: This file contains the server-side logic for the `Contact` DocType. It includes validation for the email field and sets a full name before saving. It also provides feedback when a contact is updated or deleted.

- **Client Script (`contact.js`)**: This script runs on the client side and provides a button to send an email (functionality not implemented) and validates the email field when it is changed.

- **Server Script**: Not included as no specific server-side logic was requested beyond what is handled in the Python controller.

These scripts follow Frappe's best practices and coding conventions, ensuring a robust and maintainable application. If you have any additional requirements or need further customization, feel free to ask!