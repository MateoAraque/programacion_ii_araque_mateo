from odoo import fields, models


class Sector(models.Model):
    _name = 'equipo.prestamos.sector'
    _description = 'Sector'

    name = fields.Char(string='Nombre', required=True)
    descripcion = fields.Text(string='Descripción')

    tumba_ids = fields.One2many(
        comodel_name='equipo.prestamos.tumba',
        inverse_name='sector_id',
        string='Tumbas',
    )