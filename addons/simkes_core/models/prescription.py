from odoo import models, fields, api
from odoo.exceptions import UserError


class Prescription(models.Model):
    _name = 'simkes.prescription'
    _description = 'Resep Elektronik'
    _order = 'create_date desc'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(
        string='No. Resep', readonly=True, copy=False,
        default='Baru'
    )
    medical_record_id = fields.Many2one(
        'simkes.medical.record', string='Rekam Medis',
        required=True, ondelete='cascade',
    )
    patient_id = fields.Many2one(
        related='medical_record_id.patient_id',
        string='Pasien', store=True, readonly=True,
    )
    doctor_id = fields.Many2one(
        related='medical_record_id.doctor_id',
        string='Dokter', store=True, readonly=True,
    )
    date = fields.Date(
        string='Tanggal Resep',
        default=fields.Date.context_today,
    )

    product_id = fields.Many2one(
        'product.product', string='Obat',
        domain=[('type', '=', 'product')],
        required=True,
    )
    quantity = fields.Float(string='Jumlah', required=True, default=1.0)
    uom_id = fields.Many2one(
        related='product_id.uom_id',
        string='Satuan', readonly=True,
    )
    dosage = fields.Char(
        string='Aturan Pakai',
        help='Contoh: 3x1 sesudah makan',
    )
    notes = fields.Text(string='Catatan Farmasi')

    state = fields.Selection([
        ('draft', 'Draft'),
        ('confirmed', 'Dikonfirmasi Dokter'),
        ('dispensed', 'Sudah Diserahkan'),
        ('cancelled', 'Dibatalkan'),
    ], string='Status', default='draft', tracking=True)

    picking_id = fields.Many2one(
        'stock.picking', string='Transfer Stok',
        readonly=True, copy=False,
    )

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', 'Baru') == 'Baru':
                vals['name'] = self.env['ir.sequence'].next_by_code('simkes.prescription.sequence') or 'Baru'
        return super().create(vals_list)

    def action_confirm(self):
        """Dokter konfirmasi resep"""
        for rec in self:
            rec.state = 'confirmed'

    def action_dispense(self):
        """Farmasi dispensing obat → buat stock picking untuk kurangi stok"""
        for rec in self:
            if rec.state != 'confirmed':
                raise UserError('Resep harus dikonfirmasi dokter terlebih dahulu.')

            # Cek stok tersedia
            product = rec.product_id
            available_qty = product.qty_available
            if available_qty < rec.quantity:
                raise UserError(
                    f'Stok {product.name} tidak mencukupi. '
                    f'Tersedia: {available_qty}, Dibutuhkan: {rec.quantity}'
                )

            # Buat stock picking (internal transfer / delivery)
            warehouse = self.env['stock.warehouse'].search([], limit=1)
            if not warehouse:
                raise UserError('Warehouse belum dikonfigurasi.')

            picking_type = self.env['stock.picking.type'].search([
                ('code', '=', 'internal'),
                ('warehouse_id', '=', warehouse.id),
            ], limit=1)

            if not picking_type:
                # Fallback ke delivery order
                picking_type = self.env['stock.picking.type'].search([
                    ('code', '=', 'outgoing'),
                    ('warehouse_id', '=', warehouse.id),
                ], limit=1)

            customer_location = self.env.ref('stock.stock_location_customers')

            picking = self.env['stock.picking'].create({
                'picking_type_id': picking_type.id,
                'partner_id': rec.patient_id.id,
                'origin': rec.name,
                'location_id': picking_type.default_location_src_id.id,
                'location_dest_id': customer_location.id,
                'move_ids': [(0, 0, {
                    'name': f'Dispensing: {rec.product_id.name}',
                    'product_id': rec.product_id.id,
                    'product_uom_qty': rec.quantity,
                    'product_uom': rec.product_id.uom_id.id,
                    'location_id': picking_type.default_location_src_id.id,
                    'location_dest_id': customer_location.id,
                })],
            })

            # Konfirmasi dan validasi picking
            picking.action_confirm()
            for move in picking.move_ids:
                move.quantity = rec.quantity
            picking.button_validate()

            rec.picking_id = picking.id
            rec.state = 'dispensed'

    def action_cancel(self):
        """Batalkan resep"""
        for rec in self:
            rec.state = 'cancelled'
