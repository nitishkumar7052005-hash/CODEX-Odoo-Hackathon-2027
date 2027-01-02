from datetime import timedelta

from odoo import api, fields, models
from odoo.exceptions import UserError, ValidationError


class Doctor(models.Model):
    _name = 'pashu.doctor'
    _description = 'Veterinary Doctor'

    name = fields.Char(required=True)
    specialization = fields.Char()
    phone = fields.Char()
    email = fields.Char()
    experience = fields.Integer('Experience (years)')
    availability = fields.Char()


class Appointment(models.Model):
    _name = 'pashu.appointment'
    _description = 'Appointment'
    _rec_name = 'pet_id'

    doctor_id = fields.Many2one('pashu.doctor', required=True)
    pet_id = fields.Many2one('pashu.pet', required=True)
    owner_id = fields.Many2one(related='pet_id.owner_id')
    start = fields.Datetime('Date & Time', required=True)
    room = fields.Char('Consultation Room', required=True)
    reason = fields.Text()
    state = fields.Selection([('scheduled', 'Scheduled'), ('cancelled', 'Cancelled')],
                             default='scheduled')

    @api.constrains('doctor_id', 'room', 'start', 'state')
    def _check_slot(self):
        gap = timedelta(minutes=20)
        for rec in self.filtered(lambda r: r.state == 'scheduled'):
            if self.search_count([
                ('id', '!=', rec.id), ('state', '=', 'scheduled'),
                ('start', '>', rec.start - gap), ('start', '<', rec.start + gap),
                '|', ('doctor_id', '=', rec.doctor_id.id), ('room', '=', rec.room),
            ]):
                raise ValidationError('Doctor or room is already booked in this 20-minute slot.')


class MedicalRecord(models.Model):
    _name = 'pashu.medical.record'
    _description = 'Medical Record'
    _rec_name = 'pet_id'

    pet_id = fields.Many2one('pashu.pet', required=True)
    doctor_id = fields.Many2one('pashu.doctor', required=True)
    date = fields.Date(default=fields.Date.context_today)
    diagnosis = fields.Text(required=True)
    treatment = fields.Text()
    medicine = fields.Text('Prescribed Medicine')
    notes = fields.Text()


class Vaccination(models.Model):
    _name = 'pashu.vaccination'
    _description = 'Vaccination'
    _rec_name = 'vaccine_name'

    pet_id = fields.Many2one('pashu.pet', required=True)
    doctor_id = fields.Many2one('pashu.doctor', required=True)
    vaccine_name = fields.Char(required=True)
    date = fields.Date(default=fields.Date.context_today)
    next_due_date = fields.Date()
    status = fields.Selection([('completed', 'Completed'), ('pending', 'Pending'),
                               ('overdue', 'Overdue')], default='completed')
    notes = fields.Text()
