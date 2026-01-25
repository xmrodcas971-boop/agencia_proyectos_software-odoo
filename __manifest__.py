# -*- coding: utf-8 -*-
{
    'name': "dev",

    'summary': """
        Agencia de Proyectos de Software""",

    'description': """
        Proyecto de Odoo sobre una agencia de gestión de proyectos software para la asignatura sistema de gestión empresarial
    """,

    'author': "Miguel Rodríguez, Francisco Javier Bonilla y Fernando Ponce",
    'website': "http://www.yourcompany.com",

    'category': 'Uncategorized',
    'version': '0.1',

    'depends': ['base'],

    # always loaded
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'reports/reports.xml', 
        'reports/cliente_empresa_report.xml',
        'reports/proyecto_report.xml',
        'views/cliente_empresa_views.xml',
        'views/proyecto_views.xml',
        'views/tecnologia_view.xml',
        'views/tarea_view.xml',
        'views/menu_views.xml',
        'reports/tarea_report.xml',
        'reports/tecnologia_report.xml'
        
    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
    'application': True,
}
