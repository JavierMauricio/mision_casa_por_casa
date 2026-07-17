from odoo import api, models, fields


class mision_casa_por_casa(models.Model):
    _name = 'mision_casa_por_casa.mision_casa_por_casa'
    _description = 'Visitas Casa por Casa'
    #_order = 'es_favorito desc, name asc'  Orden global
    _inherit = ['mail.thread', 'mail.activity.mixin'] # Incluye ambos mixins

    name = fields.Char(string="Nombre de la calle visitada:", required=True, tracking=True)
    es_favorito = fields.Boolean(string='Favorito:', default=False)
    colonia = fields.Selection(string='Colonia:',selection=[('Indus', 'Industrial'),('Gpe Ins', 'Guadalupe Insurgentes'),('Vall', 'Vallejo'),('Other', 'Otra')],default='Other',required=True, tracking=True)
    tipo_lugar = fields.Selection(string='Tipo de lugar visitado:',selection=[('Home hab', 'Casa habitación'),('Department', 'Departamento'),('Loc', 'Local'),('Other', 'Otro')],default='Other',required=True, tracking=True)
    numero = fields.Char(string='Número de casa visitada:', required=True, tracking=True)
    #atendieron = fields.Boolean(string='Atendieron al equipo:', tracking=True)
    atendieron = fields.Selection(string='Atendieron al equipo:',selection=[('Yes, with the door open.', 'Si, a puerta abierta'),('Yes, behind closed doors.', 'Si, a puerta cerrada'),('Yes, with an invitation to come inside the home.', 'Si, con invitación a pasar al domicilio'),('No, a flat-out rejection upon hearing that we are from the parish.', 'No, rechazo total al escuchar que somos de la Parroquia'),('No, they knocked several times and didnt open', 'No, se tocaron varias veces y no abrieron')],default='No, they knocked several times and didnt open',required=True, tracking=True)
    familia = fields.Char(string='Nombre de la familia o persona que atendio:', tracking=True)
    visita = fields.Boolean(string='Acepto 2a visita:', tracking=True)
    religion = fields.Selection(string='De que religión es la familia:',selection=[('Catholic Christian', 'Cristiana Católica'),('Protestant sect', 'Secta protestante'),('Islamic', 'Islamita'),('Hindu', 'Hindú'),('Buddhist', 'Budista'),('Bean', 'Judía'),('Atheists', 'Ateos'),('Agnostics', 'Agnósticos'),('Non-restricted data','Dato reservado'),('They refused to give information','No quisieron dar información')],default='They refused to give information',required=True, tracking=True)
    asisten = fields.Boolean(string='Asisten a misa en su colonia:', tracking=True)
    parroquia = fields.Selection(string='A que parroquia de la colonia asisten:',selection=[('Parish of the Passion of Christ', 'Parroquia de la Pasión de Cristo'),('Parish of the Assumption', 'Parroquia La Asunción'),('Other', 'Otra')],default='Other',required=True, tracking=True)
    horario = fields.Selection(string='En que horario asiste a misa:',selection=[('8', '8 am'),('9', '9 am'),('10', '10 am'),('11','11 am'),('12','12 pm'),('13','13 pm'),('17','17 pm'),('18','18 pm'),('19','19 pm'),('20','20 pm'),('other','Otro')],default='other',required=True, tracking=True)
    grupo = fields.Selection(string='A que grupo parroquial estan interesados:',selection=[('Catechesis', 'Catequesis'),('Family pastoral', 'Pastoral familiar'),('youth ministry', 'Pastoral juvenil'),('Social pastoral','Pastoral social'),('other','Otros'),('Nothing','Ninguno')],default='Nothing',required=True, tracking=True)
    telefono = fields.Char(string='Teléfono de contacto principal:', tracking=True)
    mail = fields.Char(string='Correo de contacto principal:', tracking=True)
    nota = fields.Text(string='Notas adicionales:', tracking=True)
    fecha = fields.Datetime(string='Creado el', default=fields.Datetime.now, tracking=True)
    proxima_visita = fields.Datetime(string='Próxima Visita:', tracking=True)
    apostolado = fields.Char(string='A que apostolado pertence:', required=False, tracking=True)
    necesidad = fields.Char(string='Que necesidad tiene:', required=False, tracking=True)
    usuario = fields.Many2one('res.users', string='Creado por', default=lambda self: self.env.user)

    # @api.depends('value')
    # def _value_pc(self):
    #     for record in self:
    #         record.value2 = float(record.value) / 100
    
    def copy(self, default=None):
        # Inicializa el diccionario default si viene vacío
        if not isinstance(default, dict):
            default = {}

        
        # Define los campos que quieres resetear o cambiar al duplicar
        default.update({
            'name': f"{self.name}",
            'es_favorito': False,
            'colonia': 'Other',
            'tipo_lugar': 'Other',
            'numero': '0',
            'atendieron': 'No, they knocked several times and didnt open',
            'familia': False,
            'visita': False,
            'religion': 'They refused to give information',
            'asisten': False,
            'parroquia': 'Other',
            'horario': 'other',
            'grupo': 'Nothing',
            'telefono': False,
            'mail': False,
            'nota': False,
            'fecha': fields.Datetime.now(), # Asigna la fecha y hora del momento exacto del duplicado
            'proxima_visita': False,
            'apostolado': False,
            'necesidad': False
        })
        
        # Ejecuta la duplicación original de Odoo con tus nuevos valores
        return super().copy(default)


