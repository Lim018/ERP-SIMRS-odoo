from odoo import models, fields, api
from odoo.exceptions import ValidationError


class QueueTicket(models.Model):
    _name = 'simkes.queue.ticket'
    _description = 'Tiket Antrian Pasien'
    _order = 'date desc, queue_number asc'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(
        string='Nomor Antrian', readonly=True, copy=False,
        default='Baru'
    )
    patient_id = fields.Many2one(
        'res.partner', string='Pasien', required=True,
        domain=[('is_patient', '=', True)],
        tracking=True,
    )
    patient_nik = fields.Char(related='patient_id.nik', string='NIK', readonly=True)
    patient_bpjs = fields.Char(related='patient_id.no_bpjs', string='No. BPJS', readonly=True)

    poli = fields.Selection([
        ('umum', 'Poli Umum'),
        ('gigi', 'Poli Gigi'),
        ('anak', 'Poli Anak'),
    ], string='Poli Tujuan', required=True, tracking=True)

    doctor_id = fields.Many2one(
        'res.partner', string='Dokter',
        domain=[('is_doctor', '=', True)],
        tracking=True,
    )

    date = fields.Date(
        string='Tanggal Kunjungan', required=True,
        default=fields.Date.context_today,
        tracking=True,
    )
    queue_number = fields.Integer(string='Nomor Urut', readonly=True)

    state = fields.Selection([
        ('draft', 'Draft'),
        ('waiting', 'Menunggu'),
        ('in_progress', 'Sedang Dilayani'),
        ('done', 'Selesai'),
        ('cancelled', 'Dibatalkan'),
    ], string='Status', default='draft', tracking=True)

    payment_type = fields.Selection([
        ('umum', 'Umum / Mandiri'),
        ('bpjs', 'BPJS'),
    ], string='Jenis Pembayaran', default='umum', required=True)

    medical_record_id = fields.Many2one(
        'simkes.medical.record', string='Rekam Medis',
        readonly=True,
    )
    notes = fields.Text(string='Catatan')

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', 'Baru') == 'Baru':
                poli_code = (vals.get('poli', 'umum') or 'umum')[0].upper()
                # Hitung nomor urut hari ini per poli
                today = vals.get('date', fields.Date.context_today(self))
                count = self.search_count([
                    ('poli', '=', vals.get('poli')),
                    ('date', '=', today),
                ])
                queue_num = count + 1
                vals['queue_number'] = queue_num
                vals['name'] = f'{poli_code}-{queue_num:03d}'
        return super().create(vals_list)

    def action_confirm(self):
        """Konfirmasi antrian → status Menunggu"""
        for rec in self:
            rec.state = 'waiting'

    def action_start(self):
        """Mulai pelayanan → status Sedang Dilayani, buat rekam medis"""
        for rec in self:
            rec.state = 'in_progress'
            if not rec.medical_record_id:
                medical_record = self.env['simkes.medical.record'].create({
                    'patient_id': rec.patient_id.id,
                    'queue_id': rec.id,
                    'doctor_id': rec.doctor_id.id if rec.doctor_id else False,
                    'date': rec.date,
                })
                rec.medical_record_id = medical_record.id

    def action_done(self):
        """Selesai pelayanan"""
        for rec in self:
            rec.state = 'done'

    def action_cancel(self):
        """Batalkan antrian"""
        for rec in self:
            rec.state = 'cancelled'

    def action_reset_draft(self):
        """Reset ke draft"""
        for rec in self:
            rec.state = 'draft'
