from odoo import models, fields


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    analytic_account_id = fields.Many2one(
        'account.analytic.account',
        string="Analytic Account"
    )
    analytic_tag_ids = fields.Many2many(
        'account.analytic.tag',
        string="Analytic Tags",
    )
