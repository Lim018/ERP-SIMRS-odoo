from odoo import models, fields, api


class ResPartner(models.Model):
    _inherit = 'res.partner'

    is_patient = fields.Boolean(string='Adalah Pasien', default=False)
    is_doctor = fields.Boolean(string='Adalah Dokter', default=False)

    # Data Pasien
    nik = fields.Char(string='NIK', size=16, help='Nomor Induk Kependudukan')
    patient_code = fields.Char(
        string='Kode Pasien', readonly=True, copy=False,
        default='Baru'
    )
    no_bpjs = fields.Char(string='No. BPJS', size=13)
    bpjs_status = fields.Selection([
        ('aktif', 'Aktif'),
        ('nonaktif', 'Nonaktif'),
    ], string='Status BPJS', default='nonaktif')
    blood_type = fields.Selection([
        ('A', 'A'),
        ('B', 'B'),
        ('AB', 'AB'),
        ('O', 'O'),
    ], string='Golongan Darah')
    birth_date = fields.Date(string='Tanggal Lahir')
    gender = fields.Selection([
        ('male', 'Laki-laki'),
        ('female', 'Perempuan'),
    ], string='Jenis Kelamin')
    allergy = fields.Text(string='Riwayat Alergi')

    # Data Dokter
    doctor_specialty = fields.Selection([
        ('umum', 'Dokter Umum'),
        ('gigi', 'Dokter Gigi'),
        ('anak', 'Dokter Anak'),
    ], string='Spesialisasi')
    doctor_license = fields.Char(string='No. STR / SIP')

    # Relasi
    medical_record_ids = fields.One2many(
        'simkes.medical.record', 'patient_id',
        string='Rekam Medis'
    )
    queue_ticket_ids = fields.One2many(
        'simkes.queue.ticket', 'patient_id',
        string='Riwayat Antrian'
    )

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('is_patient') and vals.get('patient_code', 'Baru') == 'Baru':
                vals['patient_code'] = self.env['ir.sequence'].next_by_code('simkes.patient.sequence') or 'Baru'
        return super().create(vals_list)

    def name_get(self):
        result = []
        for rec in self:
            if rec.is_patient and rec.patient_code:
                name = f'[{rec.patient_code}] {rec.name}'
            else:
                name = rec.name
            result.append((rec.id, name))
        return result
