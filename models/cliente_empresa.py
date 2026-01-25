# -*- coding: utf-8 -*-

from odoo import models, fields, api

class ClienteEmpresa(models.Model):
    _name = 'dev.cliente_empresa'
    _description = 'Cliente empresa'
    
    _rec_name = 'nombre_empresa'

    nombre_empresa = fields.Char(string='Nombre empresa', size=60, required=True, help="Nombre de la empresa cliente")
    cif = fields.Char(string='CIF', size=9, required=True)
    email_contacto = fields.Char(string='Email de contacto', size = 120)
    telefono = fields.Char(string='Teléfono', size=16, required=True)
    activo = fields.Boolean(string='Activo')
    #contador proyectos asociados
    proyectos = fields.Integer(compute='_proyectosTotal',string='Proyectos totales',store=True)
    #en las one2many se pone asi
    ids_proyectos = fields.One2many("dev.proyecto","id_cliente_empresa", string="Proyectos")
    
    _sql_constraints = [('cliente_empresa_cif_unique','UNIQUE (cif)','El CIF debe ser único')]

    #Contador de proyectos asociados
    @api.depends('ids_proyectos')
    def _proyectosTotal(self): 
        for record in self:                            
            record.proyectos = len(record.ids_proyectos)

    #borra completamente los proyectos asociados al cliente
    # def btn_eliminarProyectos(self):
    #     self.ids_proyectos.unlink()

    #desvincular los proyectos asociados al cliente
    def btn_eliminarProyectos(self):
        self.write({'ids_proyectos':[(5,)]})