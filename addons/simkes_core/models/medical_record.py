from odoo import models, fields, api


class MedicalRecord(models.Model):
    _name = 'simkes.medical.record'
    _description = 'Rekam Medis Elektronik'
    _order = 'date desc, id desc'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(
        string='No. Rekam Medis', readonly=True, copy=False,
        default='Baru'
    )
    patient_id = fields.Many2one(
        'res.partner', string='Pasien', required=True,
        domain=[('is_patient', '=', True)],
        tracking=True,
    )
    queue_id = fields.Many2one(
        'simkes.queue.ticket', string='Tiket Antrian',
        readonly=True,
    )
    doctor_id = fields.Many2one(
        'res.partner', string='Dokter',
        domain=[('is_doctor', '=', True)],
        tracking=True,
    )
    date = fields.Date(
        string='Tanggal', required=True,
        default=fields.Date.context_today,
    )
    poli = fields.Selection(
        related='queue_id.poli', string='Poli',
        store=True, readonly=True,
    )

    # SOAP Fields
    subjective = fields.Text(
        string='Subjective (Keluhan Pasien)',
        help='Keluhan yang disampaikan pasien'
    )
    objective = fields.Text(
        string='Objective (Pemeriksaan Fisik)',
        help='Hasil pemeriksaan fisik oleh dokter'
    )
    assessment = fields.Text(
        string='Assessment (Diagnosis)',
        help='Diagnosis / kode ICD-10 (simulasi)'
    )
    plan = fields.Text(
        string='Plan (Rencana Tindakan)',
        help='Rencana tindakan dan terapi'
    )

    # Tindakan Medis
    action_line_ids = fields.One2many(
        'simkes.medical.action.line', 'medical_record_id',
        string='Tindakan Medis',
    )
    # Resep
    prescription_ids = fields.One2many(
        'simkes.prescription', 'medical_record_id',
        string='Resep Obat',
    )

    # Billing
    sale_order_id = fields.Many2one(
        'sale.order', string='Sales Order',
        readonly=True, copy=False,
    )
    state = fields.Selection([
        ('draft', 'Draft'),
        ('in_progress', 'Dalam Pemeriksaan'),
        ('done', 'Selesai'),
    ], string='Status', default='draft', tracking=True)

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', 'Baru') == 'Baru':
                vals['name'] = self.env['ir.sequence'].next_by_code('simkes.medical.record.sequence') or 'Baru'
        return super().create(vals_list)

    def action_start_exam(self):
        """Mulai pemeriksaan"""
        for rec in self:
            rec.state = 'in_progress'

    def action_done(self):
        """Selesai pemeriksaan, generate Sales Order untuk billing"""
        for rec in self:
            rec.state = 'done'
            # Selesaikan antrian juga
            if rec.queue_id and rec.queue_id.state != 'done':
                rec.queue_id.action_done()

    def action_create_sale_order(self):
        """Generate Sales Order dari tindakan medis + resep obat"""
        self.ensure_one()
        if self.sale_order_id:
            return {
                'type': 'ir.actions.act_window',
                'res_model': 'sale.order',
                'res_id': self.sale_order_id.id,
                'view_mode': 'form',
                'target': 'current',
            }

        order_lines = []

        # Tambah tindakan medis sebagai SO lines
        for action_line in self.action_line_ids:
            if action_line.product_id:
                order_lines.append((0, 0, {
                    'product_id': action_line.product_id.id,
                    'name': action_line.description or action_line.product_id.name,
                    'product_uom_qty': action_line.quantity,
                    'price_unit': action_line.price_unit,
                }))

        # Tambah obat dari resep
        for prescription in self.prescription_ids:
            if prescription.product_id:
                order_lines.append((0, 0, {
                    'product_id': prescription.product_id.id,
                    'name': f'{prescription.product_id.name} ({prescription.dosage})',
                    'product_uom_qty': prescription.quantity,
                    'price_unit': prescription.product_id.list_price,
                }))

        if not order_lines:
            return

        sale_order = self.env['sale.order'].create({
            'partner_id': self.patient_id.id,
            'origin': self.name,
            'note': f'Rekam Medis: {self.name}\nDokter: {self.doctor_id.name or "-"}',
            'order_line': order_lines,
        })

        self.sale_order_id = sale_order.id

        return {
            'type': 'ir.actions.act_window',
            'res_model': 'sale.order',
            'res_id': sale_order.id,
            'view_mode': 'form',
            'target': 'current',
        }


class MedicalActionLine(models.Model):
    _name = 'simkes.medical.action.line'
    _description = 'Detail Tindakan Medis'

    medical_record_id = fields.Many2one(
        'simkes.medical.record', string='Rekam Medis',
        required=True, ondelete='cascade',
    )
    product_id = fields.Many2one(
        'product.product', string='Tindakan / Jasa',
        domain=[('type', '=', 'service')],
        required=True,
    )
    description = fields.Char(string='Keterangan')
    quantity = fields.Float(string='Jumlah', default=1.0)
    price_unit = fields.Float(
        string='Harga Satuan',
        related='product_id.list_price',
        readonly=True,
    )
    subtotal = fields.Float(
        string='Subtotal',
        compute='_compute_subtotal',
        store=True,
    )

    @api.depends('quantity', 'price_unit')
    def _compute_subtotal(self):
        for rec in self:
            rec.subtotal = rec.quantity * rec.price_unit
