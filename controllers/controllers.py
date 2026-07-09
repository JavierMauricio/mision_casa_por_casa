# from odoo import http


# class MisionCasaPorCasa(http.Controller):
#     @http.route('/mision_casa_por_casa/mision_casa_por_casa', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/mision_casa_por_casa/mision_casa_por_casa/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('mision_casa_por_casa.listing', {
#             'root': '/mision_casa_por_casa/mision_casa_por_casa',
#             'objects': http.request.env['mision_casa_por_casa.mision_casa_por_casa'].search([]),
#         })

#     @http.route('/mision_casa_por_casa/mision_casa_por_casa/objects/<model("mision_casa_por_casa.mision_casa_por_casa"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('mision_casa_por_casa.object', {
#             'object': obj
#         })

