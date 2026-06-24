import frappe


def execute(filters=None):
    columns = get_columns()
    data = get_data(filters)
    chart = get_chart(data)

    return columns, data, None, chart


def get_columns():
    return [
        {
            "label": "Department",
            "fieldname": "department",
            "fieldtype": "Data",
            "width": 180
        },
        {
            "label": "Total Employees",
            "fieldname": "total_employees",
            "fieldtype": "Int",
            "width": 120
        },
        {
            "label": "Active Employees",
            "fieldname": "active_employees",
            "fieldtype": "Int",
            "width": 120
        },
        {
            "label": "Inactive/Terminated",
            "fieldname": "inactive_employees",
            "fieldtype": "Int",
            "width": 140
        },
        {
            "label": "Avg Leave Balance",
            "fieldname": "avg_leave_balance",
            "fieldtype": "Float",
            "width": 120
        }
    ]


def get_data(filters):

    conditions = ""

    if filters and filters.get("department"):
        conditions += " AND e.department = %(department)s "

    if filters and filters.get("employee_status"):
        conditions += " AND e.employee_status = %(employee_status)s "

    data = frappe.db.sql(
        f"""
        SELECT
            e.department AS department,

            COUNT(e.name) AS total_employees,

            SUM(
                CASE
                    WHEN e.employee_status = 'Active'
                    THEN 1
                    ELSE 0
                END
            ) AS active_employees,

            SUM(
                CASE
                    WHEN e.employee_status IN ('Inactive', 'Terminated')
                    THEN 1
                    ELSE 0
                END
            ) AS inactive_employees,

            AVG(IFNULL(e.annual_leave_balance, 0))
            AS avg_leave_balance

        FROM `tabEmployee` e

        WHERE e.docstatus < 2
        {conditions}

        GROUP BY e.department
        ORDER BY e.department
        """,
        filters,
        as_dict=True
    )

    return data


def get_chart(data):

    labels = []
    values = []

    for row in data:
        labels.append(row.department)
        values.append(row.total_employees)

    return {
        "data": {
            "labels": labels,
            "datasets": [
                {
                    "name": "Employees",
                    "values": values
                }
            ]
        },
        "type": "bar"
    }