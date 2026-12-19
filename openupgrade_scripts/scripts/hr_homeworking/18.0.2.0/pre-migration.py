# Copyright 2026 Odoo Community Association (OCA)
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from openupgradelib import openupgrade

_xmlid_renames = [
    (
        "hr_homeworking.access_homework_location_wizard",
        "hr_homeworking_calendar.access_homework_location_wizard",
    ),
    (
        "hr_homeworking.homework_location_wizard_view_form",
        "hr_homeworking_calendar.homework_location_wizard_view_form",
    ),
    (
        "hr_homeworking.homeworking_location_wizard_admin_rule",
        "hr_homeworking_calendar.homeworking_location_wizard_admin_rule",
    ),
    (
        "hr_homeworking.homeworking_location_wizard_own_rule",
        "hr_homeworking_calendar.homeworking_location_wizard_own_rule",
    ),
    (
        "hr_homeworking.set_location_wizard_action",
        "hr_homeworking_calendar.set_location_wizard_action",
    ),
]


@openupgrade.migrate()
def migrate(env, version):
    """Move the location wizard records to hr_homeworking_calendar.

    The homework.location.wizard model and its views, action, access rights
    and rules moved to the new auto-installed module hr_homeworking_calendar.
    The two ir.rule records are noupdate, so they are not removed when
    hr_homeworking stops shipping them and would be duplicated otherwise.
    """
    openupgrade.rename_xmlids(env.cr, _xmlid_renames)
