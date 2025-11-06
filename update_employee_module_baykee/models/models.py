# -*- coding: utf-8 -*-

from odoo import models, fields


class UpdateEmployeeModuleBaykee(models.Model):
    _inherit = 'hr.employee'

    emp_address = fields.Char(string='Home Address')
