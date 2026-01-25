# -*- coding: utf-8 -*-
# from odoo import http


# class Dev(http.Controller):
#     @http.route('/dev/dev/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/dev/dev/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('dev.listing', {
#             'root': '/dev/dev',
#             'objects': http.request.env['dev.dev'].search([]),
#         })

#     @http.route('/dev/dev/objects/<model("dev.dev"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('dev.object', {
#             'object': obj
#         })
