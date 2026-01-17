# -*- coding: utf-8 -*-

from odoo import models, fields, api


class RavCodeMoteur(models.Model):
    _name = 'rav.code.moteur'
    _description = 'Code Moteur'
    _order = 'name'

    name = fields.Char(
        string='Code Moteur',
        required=True,
        help='Code du moteur (ex: 1HZ, 2TR)'
    )
    description = fields.Text(
        string='Description',
        help='Description détaillée du code moteur'
    )
    photo = fields.Binary(
        string='Photo',
        help='Photo du moteur'
    )
    
    # Relation One2Many vers System
    system_ids = fields.One2many(
        comodel_name='rav.system',
        inverse_name='code_moteur_id',
        string='Systèmes',
        help='Liste des systèmes utilisant ce code moteur'
    )
    
    system_count = fields.Integer(
        string='Nombre de Systèmes',
        compute='_compute_system_count',
        store=True
    )
    
    @api.depends('system_ids')
    def _compute_system_count(self):
        for record in self:
            record.system_count = len(record.system_ids)
    
    _sql_constraints = [
        ('name_unique', 'UNIQUE(name)', 'Le code moteur doit être unique!')
    ]