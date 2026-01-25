# -*- coding: utf-8 -*-

from odoo import models, fields, api
from odoo.exceptions import ValidationError

class Tecnologia(models.Model):
    _name = 'dev.tecnologia'
    _description = 'Tecnologia de Agencias'
    
    _rec_name = 'nombre_empresa'

    nombre_empresa = fields.Char(string="Nombre Tecnologia", required=True)
    tipo = fields.Selection(
    selection=[
        ('lenguaje', 'Lenguaje'),
        ('framework', 'Framework'),
        ('bd', 'Base de Datos'),
        ('otro', 'Otro')
    ],
    string='Tipo',
    required=True
    )
    fecha = fields.Date(string="Fecha")
    
    #-------RELACION CON TAREAS-------- (Tabla de Fran)
    ids_tareas = fields.Many2many("dev.tarea", string="Tareas")
    
    num_tareas = fields.Integer(string="Nº de Tareas", compute="_compute_num_tareas")
    
    _sql_constraints = [
        ('nombre_empresa_unico', 'unique(nombre_empresa)', 'El nombre de la tecnología debe ser único.')
    ]

    def _compute_num_tareas(self):
        for record in self:
            record.num_tareas = len(record.ids_tareas)
            
    @api.onchange('fecha')
    def _onchange_fecha_futura(self):
        if self.fecha and self.fecha > fields.Date.today():
            return {
                'warning': {
                    'title': "Fecha futura",
                    'message': "La fecha no debería ser posterior a hoy."
                }
            }
            
    @api.onchange('nombre_empresa')
    def _onchange_nombre_corto(self):
        if self.nombre_empresa and len(self.nombre_empresa) < 3:
            return {
                'warning': {
                    'title': "Nombre demasiado corto",
                    'message': "El nombre de la tecnología debe tener al menos 3 caracteres."
                }
            }
            
    @api.constrains('nombre_empresa')
    def _check_nombre_unico(self):
        for record in self:
            if record.nombre_empresa:
                existentes = self.search([
                    ('nombre_empresa', '=', record.nombre_empresa),
                    ('id', '!=', record.id)
                ])
                if existentes:
                    raise ValidationError("Ya existe una tecnología con este nombre. Debe ser único.")