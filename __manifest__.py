{
    'name': "Visitas Casa por Casa",

    'summary': "El Equipo de misión permanente realizar visitas casa por casa para llevar el mensaje de nuestro Señor Jesucristo",

    'description': """
Relacionar las visitas que se realizan casa por casa, detallando la calle, número de casa, entre otros.
    """,

    'author': "Mauricio Alvarez",
    'website': "https://www.sijap.com.mx",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Misión Permanente',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': ['base','mail'],

    # always loaded
    'data': [
        'security/ir.model.access.csv',
        'views/views.xml',
        'views/templates.xml',
        'views/visitas_casa_por_casa.xml'
    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
}

