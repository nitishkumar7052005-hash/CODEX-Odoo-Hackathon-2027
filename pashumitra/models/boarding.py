from odoo import api, fields, models
from odoo.exceptions import UserError, ValidationError

TYPES = [('dog', 'Dog'), ('cat', 'Cat'), ('other', 'Other')]


class Partner(models.Model):
    _inherit = 'res.partner'

    is_pet_owner = fields.Boolean('Pet Owner')
    pet_ids = fields.One2many('pashu.pet', 'owner_id', string='Pets')


class Pet(models.Model):
    _name = 'pashu.pet'
    _description = 'Pet'

    name = fields.Char(required=True)
    owner_id = fields.Many2one('res.partner', required=True, domain=[('is_pet_owner', '=', True)],
                               context={'default_is_pet_owner': True})
    pet_type = fields.Selection(TYPES, required=True, default='dog')
    breed = fields.Char()
    age = fields.Integer()
    gender = fields.Selection([('male', 'Male'), ('female', 'Female')])


class Kennel(models.Model):
    _name = 'pashu.kennel'
    _description = 'Kennel'

    name = fields.Char('Kennel Number', required=True)
    kennel_type = fields.Selection(TYPES, required=True, default='dog')
    capacity = fields.Integer(default=1)
    state = fields.Selection([('available', 'Available'), ('occupied', 'Occupied'),
                              ('maintenance', 'Maintenance')], default='available', required=True)

    _name_uniq = models.Constraint('unique(name)', 'Kennel number must be unique.')


class Booking(models.Model):
    _name = 'pashu.booking'
    _description = 'Boarding Booking'
    _rec_names_search = ['pet_id.name', 'kennel_id.name']

    pet_id = fields.Many2one('pashu.pet', required=True)
    kennel_id = fields.Many2one('pashu.kennel', required=True)
    checkin_date = fields.Date(required=True, default=fields.Date.context_today)
    expected_checkout_date = fields.Date(required=True)
    actual_checkin = fields.Date(readonly=True, copy=False)
    actual_checkout = fields.Date(readonly=True, copy=False)
    state = fields.Selection([('confirmed', 'Confirmed'), ('checked_in', 'Checked-in'),
                              ('completed', 'Completed'), ('cancelled', 'Cancelled')],
                             default='confirmed', readonly=True, copy=False)
    note_ids = fields.One2many('pashu.care.note', 'booking_id', string='Care Notes')

    @api.depends('pet_id.name', 'kennel_id.name')
    def _compute_display_name(self):
        for rec in self:
            rec.display_name = f'{rec.pet_id.name} / {rec.kennel_id.name}'

    @api.constrains('pet_id', 'kennel_id', 'checkin_date', 'expected_checkout_date', 'state')
    def _check_booking(self):
        for rec in self.filtered(lambda r: r.state in ('confirmed', 'checked_in')):
            if rec.expected_checkout_date <= rec.checkin_date:
                raise ValidationError('Checkout date must be after check-in date.')
            if rec.pet_id.pet_type != rec.kennel_id.kennel_type:
                raise ValidationError('Kennel type does not match pet type.')
            if self.search_count([
                ('id', '!=', rec.id), ('kennel_id', '=', rec.kennel_id.id),
                ('state', 'in', ('confirmed', 'checked_in')),
                ('checkin_date', '<', rec.expected_checkout_date),
                ('expected_checkout_date', '>', rec.checkin_date),
            ]):
                raise ValidationError('Kennel is already booked for these dates.')

    def action_checkin(self):
        for rec in self:
            if rec.state != 'confirmed' or rec.kennel_id.state != 'available':
                raise UserError('Booking must be confirmed and the kennel available.')
            rec.write({'state': 'checked_in', 'actual_checkin': fields.Date.context_today(rec)})
            rec.kennel_id.state = 'occupied'

    def action_checkout(self):
        for rec in self:
            if rec.state != 'checked_in':
                raise UserError('Only checked-in pets can be checked out.')
            rec.write({'state': 'completed', 'actual_checkout': fields.Date.context_today(rec)})
            rec.kennel_id.state = 'available'

    def action_cancel(self):
        for rec in self:
            if rec.state != 'confirmed':
                raise UserError('Only confirmed bookings can be cancelled.')
            rec.state = 'cancelled'


class CareNote(models.Model):
    _name = 'pashu.care.note'
    _description = 'Care Note'

    booking_id = fields.Many2one('pashu.booking', required=True, ondelete='cascade',
                                 domain=[('state', '=', 'checked_in')])
    note_type = fields.Selection([('feeding', 'Feeding'), ('medication', 'Medication'),
                                  ('grooming', 'Grooming'), ('other', 'Other')], required=True)
    description = fields.Text(required=True)
    date = fields.Date(default=fields.Date.context_today)
