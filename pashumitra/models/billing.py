from odoo import api, fields, models
from odoo.exceptions import UserError, ValidationError


class Product(models.Model):
    _name = 'pashu.product'
    _description = 'Inventory Item'

    name = fields.Char(required=True)
    product_type = fields.Char()
    quantity = fields.Integer()
    minimum_stock = fields.Integer()
    expiry_date = fields.Date()
    price = fields.Float()
    low_stock = fields.Boolean(compute='_compute_low_stock', store=True)

    @api.depends('quantity', 'minimum_stock')
    def _compute_low_stock(self):
        for rec in self:
            rec.low_stock = rec.quantity <= rec.minimum_stock


class Invoice(models.Model):
    _name = 'pashu.invoice'
    _description = 'Pet Invoice'

    booking_id = fields.Many2one('pashu.booking', required=True)
    pet_id = fields.Many2one(related='booking_id.pet_id', store=True)
    date = fields.Date(default=fields.Date.context_today)
    line_ids = fields.One2many('pashu.invoice.line', 'invoice_id')
    total = fields.Float(compute='_compute_total', store=True)
    payment_status = fields.Selection([('pending', 'Pending'), ('partial', 'Partial'),
                                       ('paid', 'Paid')], default='pending')

    @api.depends('line_ids.line_total')
    def _compute_total(self):
        for rec in self:
            rec.total = sum(rec.line_ids.mapped('line_total'))


class InvoiceLine(models.Model):
    _name = 'pashu.invoice.line'
    _description = 'Pet Invoice Line'

    invoice_id = fields.Many2one('pashu.invoice', required=True, ondelete='cascade')
    item_type = fields.Selection([('boarding', 'Boarding'), ('product', 'Product'),
                                  ('consultation', 'Consultation'), ('other', 'Other')],
                                 default='boarding', required=True)
    product_id = fields.Many2one('pashu.product')
    description = fields.Char(required=True)
    quantity = fields.Integer(default=1)
    unit_price = fields.Float()
    line_total = fields.Float(compute='_compute_line_total', store=True)

    @api.onchange('product_id')
    def _onchange_product(self):
        if self.product_id:
            self.description = self.product_id.name
            self.unit_price = self.product_id.price

    @api.depends('quantity', 'unit_price')
    def _compute_line_total(self):
        for rec in self:
            rec.line_total = rec.quantity * rec.unit_price

    @api.constrains('quantity', 'unit_price')
    def _check_values(self):
        if any(r.quantity <= 0 or r.unit_price < 0 for r in self):
            raise ValidationError('Quantity must be positive and price cannot be negative.')
