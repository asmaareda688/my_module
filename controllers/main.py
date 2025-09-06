from odoo import http
from odoo.http import request


class MyModule(http.Controller):

    @http.route(['/form/template'], type='http', auth='public', website=True)
    def my_form(self, **kw):
        return request.render("my_module.form_template")

    @http.route(['/form/submit'], type='http', auth='public', website=True, methods=['POST'])
    def my_form_sub(self, **kw):
        name = kw.get('name')
        email = kw.get('email')

        request.env['res.partner'].sudo().create({
            "name": name,
            "email": email,
        })

        return request.render("my_module.thank_you", {"username": name})
