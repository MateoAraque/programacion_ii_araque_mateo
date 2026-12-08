from odoo import fields, models


class Tumba(models.Model):
    _name = 'equipo.prestamos.tumba'
    _description = 'Tumba'
    _order = 'id desc'

    name = fields.Char(string='Código de tumba', required=True)

    sector_id = fields.Many2one(
        comodel_name='equipo.prestamos.sector',
        string='Sector',
        required=True,
        ondelete='restrict',
        index=True,
    )

    capacidad = fields.Integer(
        string='Capacidad',
        default=1,
    )

    precio = fields.Float(string='Precio')

    estado = fields.Selection(
        [
            ('disponible', 'Disponible'),
            ('ocupada', 'Ocupada'),
            ('mantenimiento', 'En mantenimiento'),
        ],
        string='Estado',
        default='disponible',
        required=True,
    )

    difunto_ids = fields.Many2many(
        comodel_name='equipo.prestamos.difunto',
        relation='equipo_prestamos_tumba_difunto_rel',
        column1='tumba_id',
        column2='difunto_id',
        string='Difuntos',
    )