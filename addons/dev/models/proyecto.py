# -*- coding: utf-8 -*-

from odoo import models, fields, api

class Proyecto(models.Model):
    _name = 'dev.proyecto'
    _description = 'Proyecto'

    _rec_name = 'nombre'
    
    nombre = fields.Char(string='Nombre', size=60, required=True, help="Nombre del proyecto")
    descripcion = fields.Text(string='Descripción del proyecto')
    fecha_inicio = fields.Datetime(string='Fecha de inicio', default=fields.Datetime.now)
    fecha_fin = fields.Datetime(string='Fecha de fin')
    estado = fields.Selection([('borrador','Borrador'),
        ('progreso','En progreso'),
        ('finalizado','Finalizado'),],
        string='Estado' , default='borrador')
    presupuesto = fields.Float(string='Presupuesto', digits=(10,2))
    #presupuesto con porcentaje aplicado
    presupuesto_total = fields.Float(string='Presupuesto total', digits=(10,2), compute='_presupuestoTotal', store=True)
    #en las many2one no hace falta poner el nombre del campo inverso
    id_cliente_empresa = fields.Many2one("dev.cliente_empresa", string="Cliente empresa")

    #-------RELACION CON TAREAS-------- (Tabla de Fran)
    # ids_tareas = fields.One2many("dev.tarea","id_proyecto", string="Tareas")
    
    #-------RELACION CON MANAGER-------- (Tabla de Fernando)
    # id_manager = fields.Many2one("dev.manager", string="Manager")

    def btn_submit_borrador(self):
        self.write({'estado':'borrador'})

    def btn_submit_progreso(self):
        self.write({'estado': 'progreso'})

        # Si el cliente estaba inactivo y el proyecto vuelve a activo -> reactivar cliente
        if self.id_cliente_empresa and not self.id_cliente_empresa.activo:
            self.id_cliente_empresa.write({'activo': True})

    #Un cliente se marca como inactivo solo cuando todos sus proyectos están en estado 'finalizado'
    #si tiene al menos un proyecto en cualquier otro estado, el cliente sigue activo.
    def btn_submit_finalizado(self):
        self.write({'estado': 'finalizado'})

        # Si el proyecto tiene cliente asociado
        if self.id_cliente_empresa:
            cliente = self.id_cliente_empresa

            # Buscar si el cliente tiene otros proyectos NO finalizados
            proyectos_activos = cliente.ids_proyectos.filtered(
                lambda p: p.estado != 'finalizado'
            )

            # Si no quedan proyectos activos -> marcar cliente como inactivo
            if not proyectos_activos:
                cliente.write({'activo': False})

    @api.onchange('estado')
    def _onchange_estado(self):
        """Evita que el usuario pase a progreso/finalizado sin cliente asignado."""
        if self.estado in ('progreso', 'finalizado') and not self.id_cliente_empresa:
            raise models.ValidationError(
                "No puedes cambiar el estado del proyecto sin asignar un cliente."
            )

    @api.onchange('fecha_inicio', 'fecha_fin')
    def _onchange_fechas(self):
        """Evita que la fecha de fin sea anterior a la fecha de inicio."""
        if self.fecha_inicio and self.fecha_fin and self.fecha_fin < self.fecha_inicio:
            raise models.ValidationError(
                "La fecha de fin no puede ser anterior a la fecha de inicio."
            )

    @api.onchange('presupuesto')
    def _onchange_presupuesto(self):
        """Evita presupuestos negativos."""
        if self.presupuesto is not None and self.presupuesto < 0:
            raise models.ValidationError(
                "El presupuesto no puede ser negativo."
            )

    @api.onchange('presupuesto','estado')
    def onchange_classes(self):
        resultado = {}
        if self.presupuesto <= 1000 and self.estado == 'progreso':
            resultado = {
                'value': {'presupuesto':1000},
                'warning': {
                    'title':'Valores incorrectos',
                    'message':'Los proyectos en progreso deben tener un presupuesto mínimo de 1000'
                }
            }
            return resultado

    #presupuesto con porcentaje aplicado
    @api.depends('presupuesto')
    def _presupuestoTotal(self): 
        for record in self:                            
            record.presupuesto_total = record.presupuesto * 0.8
