# -*- coding: utf-8 -*-

from odoo import models, fields, api


class RavMoteur(models.Model):
    _name = 'rav.moteur'
    _description = 'Moteur'
    _order = 'name'

    name = fields.Char(
        string='Type de Moteur',
        required=True,
        help='Type de moteur (ex: 4,2D, 2.7L)'
    )
    description = fields.Text(
        string='Description',
        help='Description détaillée du moteur'
    )
    photo = fields.Binary(
        string='Photo',
        help='Photo du moteur'
    )
    
    # Relation One2Many vers System
    system_ids = fields.One2many(
        comodel_name='rav.system',
        inverse_name='moteur_id',
        string='Systèmes',
        help='Liste des systèmes utilisant ce moteur'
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
        ('name_unique', 'UNIQUE(name)', 'Le type de moteur doit être unique!')
    ]