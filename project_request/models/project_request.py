from odoo import models, fields, api, _

class ProjectRequest(models.Model):
    _name = 'project.request'
    _description = 'Project Request from Existing Project'

    name = fields.Char(
        string='Request Name', required=True, copy=False, readonly=True, 
        default=lambda self: _('New')
    )
    
    # Field untuk MEMILIH project yang akan dijadikan template
    source_project_id = fields.Many2one(
        'project.project', 
        string='Source Project (Template)',
        required=True, 
        help="Pilih project yang akan disalin untuk membuat project baru."
    )

    # Field untuk MENAMPUNG project baru yang berhasil dibuat
    new_project_id = fields.Many2one(
        'project.project', 
        string='Generated Project',
        readonly=True,
        copy=False
    )
    
    # Nama untuk project baru nanti
    new_project_name = fields.Char(
        string='New Project Name',
        required=True,
        help="Masukkan nama untuk project baru yang akan dibuat."
    )

    partner_id = fields.Many2one(
        'res.partner', string='Customer', 
        related='source_project_id.partner_id', readonly=True, store=True
    )

    state = fields.Selection([
        ('draft', 'Draft'),
        ('confirmed', 'Confirmed'),
        ('cancel', 'Cancelled'),
    ], string='Status', default='draft', required=True, copy=False)

    @api.model
    def create(self, vals):
        if vals.get('name', _('New')) == _('New'):
            vals['name'] = self.env['ir.sequence'].next_by_code('project.request') or _('New')
        return super(ProjectRequest, self).create(vals)

    def action_confirm(self):
        self.ensure_one()
        
        # Logika utama: Salin project dari source_project_id
        new_project = self.source_project_id.copy({
            'name': self.new_project_name,
            # Pastikan project baru tidak ditandai sebagai template
            # 'is_template': False, 
        })

        # Simpan link ke project baru dan ubah status
        self.write({
            'state': 'confirmed',
            'new_project_id': new_project.id,
        })
        return True

    def action_cancel(self):
        self.write({'state': 'cancel'})

    def action_draft(self):
        self.write({'state': 'draft'})