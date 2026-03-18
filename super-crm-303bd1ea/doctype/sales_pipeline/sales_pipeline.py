Certainly! Below is the code for the `Sales Pipeline` DocType based on the provided schema.

### 1. Python Controller (`sales_pipeline.py`)

```python
from frappe.model.document import Document
import frappe
from frappe.utils import flt, today

class SalesPipeline(Document):
    def validate(self):
        self.validate_expected_revenue()
        self.validate_closing_date()

    def validate_expected_revenue(self):
        if self.expected_revenue and flt(self.expected_revenue) <= 0:
            frappe.throw("Expected Revenue must be greater than zero.")

    def validate_closing_date(self):
        if self.closing_date and self.closing_date < today():
            frappe.throw("Closing Date cannot be in the past.")
```

### 2. Client Script (`sales_pipeline.js`)

```javascript
frappe.ui.form.on('Sales Pipeline', {
    refresh: function(frm) {
        // Custom button to quickly set the stage to 'Closed Won'
        frm.add_custom_button(__('Mark as Closed Won'), function() {
            frm.set_value('stage', 'Closed Won');
            frm.save();
        }, __('Actions'));
    },
    stage: function(frm) {
        // Trigger actions based on stage change
        if (frm.doc.stage === 'Closed Lost') {
            frappe.msgprint(__('Please provide a reason for losing the deal.'));
        }
    }
});
```

### 3. Server Script (Optional)

If you need a server script for additional logic, such as scheduled tasks or API endpoints, please specify the requirements. For now, the above code covers the basic validation and client-side interactions for the `Sales Pipeline` DocType.

### Explanation

- **Python Controller**: Handles server-side validations to ensure that the `expected_revenue` is positive and the `closing_date` is not in the past.
- **Client Script**: Adds a custom button to quickly set the stage to 'Closed Won' and provides a message prompt when the stage is set to 'Closed Lost'.
- **Server Script**: Not included as no specific server-side logic beyond validation was requested. If needed, it can be added based on additional requirements.

These scripts follow Frappe's best practices and coding conventions, ensuring a robust implementation for the `Sales Pipeline` DocType.