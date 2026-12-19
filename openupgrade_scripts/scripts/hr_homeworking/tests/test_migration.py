# Copyright 2026 Odoo Community Association (OCA)
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo.tests import TransactionCase

from odoo.addons.openupgrade_framework import openupgrade_test


@openupgrade_test
class TestHrHomeworkingMigration(TransactionCase):
    def test_location_wizard_xmlids_moved(self):
        """The wizard records now belong to hr_homeworking_calendar."""
        xmlids = [
            "access_homework_location_wizard",
            "homework_location_wizard_view_form",
            "homeworking_location_wizard_admin_rule",
            "homeworking_location_wizard_own_rule",
            "set_location_wizard_action",
        ]
        for name in xmlids:
            self.assertTrue(
                self.env.ref(
                    "hr_homeworking_calendar.%s" % name, raise_if_not_found=False
                ),
                "Missing hr_homeworking_calendar.%s" % name,
            )
            self.assertFalse(
                self.env.ref("hr_homeworking.%s" % name, raise_if_not_found=False),
                "Stale hr_homeworking.%s" % name,
            )
