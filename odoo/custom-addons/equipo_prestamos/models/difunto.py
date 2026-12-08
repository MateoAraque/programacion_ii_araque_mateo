from odoo import fields, models


class Difunto(models.Model):
    _name = 'equipo.prestamos.difunto'
    _description = 'Difunto'

    name = fields.Char(string='Nombres', required=True)
    apellido = fields.Char(string='Apellidos', required=True)
    cedula = fields.Char(string='Cédula')

    fecha_nacimiento = fields.Date(
        string='Fecha de nacimiento'
    )

    fecha_fallecimiento = fields.Date(
        string='Fecha de fallecimiento',
        required=True,
    )