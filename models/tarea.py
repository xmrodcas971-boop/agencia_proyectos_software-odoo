# -*- coding: utf-8 -*-

from odoo import models, fields, api
from odoo.exceptions import ValidationError

class Tarea(models.Model):
    _name = 'dev.tarea'
    _description = 'Tareas de Agencias'
    
    _rec_name = 'nombre_tarea'

    nombre_tarea = fields.Char(string="Nombre Tarea", required=True)
    descripcion = fields.Char(string="Descripcion", required=True)
    horas_estimadas = fields.Integer(string="Horas Estimadas", required=True)
    estado = fields.Selection(
    selection=[
        ('pendiente', 'Pendiente'),
        ('progreso', 'En progreso'),
        ('revision', 'Revisión'),
        ('finalizada', 'Finalizada'),
        ('bloqueada', 'Bloqueada')
    ],
    string='Estado',
    required=True,
    default='pendiente'
    )
    fecha = fields.Date(string="Fecha", required=True)
    
    #-------RELACION CON PROYECTO-------- (Tabla de Miguel)
    id_proyecto = fields.Many2one("dev.proyecto", string="Proyecto")
    
    #-------RELACION CON TECNOLOGIAS-------- (Tabla de Fran)
    ids_tecnologias = fields.Many2many("dev.tecnologia", string="Tecnologias usadas")

    def btn_iniciar(self):
        """Transición: pendiente → progreso"""
        for record in self:
            if record.estado != 'pendiente':
                raise models.ValidationError("Solo puedes iniciar tareas que estén pendientes.")
            record.estado = 'progreso'

    def btn_revision(self):
        """Transición: progreso → revisión"""
        for record in self:
            if record.estado != 'progreso':
                raise models.ValidationError("Solo puedes enviar a revisión tareas en progreso.")
            record.estado = 'revision'

    def btn_finalizar(self):
        """Transición: revisión → finalizada"""
        for record in self:
            if record.estado != 'revision':
                raise models.ValidationError("Solo puedes finalizar tareas que estén en revisión.")
            record.estado = 'finalizada'

    def btn_bloquear(self):
        """Transición: progreso → bloqueada"""
        for record in self:
            if record.estado != 'progreso':
                raise models.ValidationError("Solo puedes bloquear tareas que estén en progreso.")
            record.estado = 'bloqueada'
            
    tipo_tarea = fields.Char(string="Tipo de Tarea", compute="_compute_tipo_tarea")

    def _compute_tipo_tarea(self):
        for record in self:
            if record.horas_estimadas < 3:
                record.tipo_tarea = "Corta"
            elif record.horas_estimadas <= 6:
                record.tipo_tarea = "Normal"
            else:
                record.tipo_tarea = "Larga"
                
    @api.onchange('horas_estimadas')
    def _onchange_horas_negativas(self):
        if self.horas_estimadas is not None and self.horas_estimadas < 0:
            return {
                'warning': {
                    'title': "Horas inválidas",
                    'message': "Las horas estimadas no pueden ser negativas."
                }
            }
            
    @api.onchange('estado')
    def _onchange_estado_fecha(self):
        if self.estado == 'finalizada' and not self.fecha:
            return {
                'warning': {
                    'title': "Fecha requerida",
                    'message': "Estás finalizando la tarea, pero no has indicado una fecha."
                }
            }
            

    @api.constrains('fecha', 'estado')
    def _check_fecha_finalizada_no_futura(self):
        for record in self:
            if record.estado == 'finalizada' and record.fecha > fields.Date.today():
                raise ValidationError("Una tarea finalizada no puede tener fecha futura.")
            
    @api.constrains('estado', 'horas_estimadas')
    def _check_finalizada_con_horas(self):
        for record in self:
            if record.estado == 'finalizada' and record.horas_estimadas <= 0:
                raise ValidationError("Una tarea finalizada debe tener horas estimadas mayores que 0.")
            
    @api.constrains('ids_tecnologias')
    def _check_tecnologias_minimas(self):
        for record in self:
            if len(record.ids_tecnologias) == 0:
                raise ValidationError("Cada tarea debe tener al menos una tecnología asociada.")