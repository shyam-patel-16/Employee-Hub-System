frappe.ui.form.on("Employee", {
    refresh(frm) {

        frm.set_query("designation", function () {
            return {
                filters: {
                    department: frm.doc.department
                }
            };
        });

    },

    department(frm) {
        frm.set_value("designation", "");

        frm.set_query("designation", function () {
            return {
                filters: {
                    department: frm.doc.department
                }
            };
        });
    }
});

frappe.ui.form.on("Employee", {

    refresh(frm) {

        // Designation Filter
        frm.set_query("designation", function () {
            return {
                filters: {
                    department: frm.doc.department
                }
            };
        });

        // Status Indicator
        if (frm.doc.employee_status === "Active") {
            frm.dashboard.set_headline_alert(
                __("🟢 Active")
            );
        }

        else if (frm.doc.employee_status === "On Leave") {
            frm.dashboard.set_headline_alert(
                __("🟠 On Leave")
            );
        }

        else if (frm.doc.employee_status === "Terminated") {
            frm.dashboard.set_headline_alert(
                __("🔴 Terminated")
            );
        }

        // Create Leave Request Button
        frm.add_custom_button(
            __("Create Leave Request"),
            function () {

                frappe.route_options = {
                    employee: frm.doc.name
                };

                frappe.new_doc("Leave Request");
            }
        );

        // View Skills Summary Button
        frm.add_custom_button(
            __("View Skills Summary"),
            function () {

                let rows = "";

                (frm.doc.skills || []).forEach(skill => {

                    rows += `
                    <tr>
                        <td>${skill.skill}</td>
                        <td>${skill.proficiency}</td>
                        <td>${skill.years_of_experience || 0}</td>
                    </tr>
                    `;
                });

                let dialog = new frappe.ui.Dialog({
                    title: "Skills Summary",
                    fields: [
                        {
                            fieldtype: "HTML",
                            fieldname: "skills_html"
                        }
                    ]
                });

                dialog.fields_dict.skills_html.$wrapper.html(`
                    <table class="table table-bordered">
                        <thead>
                            <tr>
                                <th>Skill</th>
                                <th>Level</th>
                                <th>Experience</th>
                            </tr>
                        </thead>
                        <tbody>
                            ${rows}
                        </tbody>
                    </table>
                `);

                dialog.show();
            }
        );
    },

    department(frm) {

        frm.set_value("designation", "");

        frm.set_query("designation", function () {
            return {
                filters: {
                    department: frm.doc.department
                }
            };
        });
    },

    first_name(frm) {
        generate_full_name(frm);
    },

    last_name(frm) {
        generate_full_name(frm);
    }

});

function generate_full_name(frm) {

    let full_name =
        (frm.doc.first_name || "") +
        " " +
        (frm.doc.last_name || "");

    frm.set_value(
        "full_name",
        full_name.trim()
    );
}