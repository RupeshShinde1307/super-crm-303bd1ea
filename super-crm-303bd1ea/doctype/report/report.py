Certainly! Below is the code for the Frappe application based on the provided DocType schema for "Report".

### 1. Python Controller (`report.py`)

```python
from frappe.model.document import Document

class Report(Document):
    def before_save(self):
        # Ensure the report name is not empty
        if not self.report_name:
            frappe.throw(_("Report Name cannot be empty"))

    def validate(self):
        # Validate report type selection
        valid_report_types = ["Summary", "Detailed", "Graphical"]
        if self.report_type not in valid_report_types:
            frappe.throw(_("Invalid Report Type selected"))

    def on_update(self):
        # Log the update action
        frappe.logger().info(f"Report {self.name} updated.")

    def on_trash(self):
        # Log the deletion action
        frappe.logger().info(f"Report {self.name} deleted.")
```

### 2. Client Script (`report.js`)

```javascript
frappe.ui.form.on('Report', {
    refresh: function(frm) {
        // Add a custom button to generate report
        frm.add_custom_button(__('Generate Report'), function() {
            frappe.msgprint(__('Report generation is not implemented yet.'));
        });
    },
    report_type: function(frm) {
        // Validate report type on client-side
        const validReportTypes = ["Summary", "Detailed", "Graphical"];
        if (!validReportTypes.includes(frm.doc.report_type)) {
            frappe.msgprint(__('Please select a valid Report Type.'));
            frm.set_value('report_type', '');
        }
    }
});
```

### 3. Server Script (if requested)

If you need a server script for a specific purpose, such as scheduled tasks or custom API endpoints, please provide more details on the functionality you require.

### Additional Notes

- **Permissions**: Since no specific permissions are defined, ensure that you configure them in the Frappe Desk UI as needed.
- **Hooks**: If you need to trigger specific actions on events like `before_insert`, `after_insert`, etc., consider using Frappe hooks in your app's `hooks.py`.
- **Customizations**: Adjust the valid report types and any other logic according to your application's requirements.

This code provides a basic structure and validation for the "Report" DocType in your Frappe application. Adjust and expand it as necessary to fit your specific use case.