# -*- coding: utf-8 -*-

from odoo import models, fields, api


class RavModele(models.Model):
    _name = 'rav.modele'
    _description = 'Modèle de véhicule'
    _order = 'name'

    name = fields.Char(
        string='Nom du Modèle',
        required=True,
        help='Nom du modèle (ex: Landcruiser 70 Series)'
    )
    description = fields.Text(
        string='Description',
        help='Description détaillée du modèle'
    )
    photo = fields.Binary(
        string='Photo',
        help='Photo du modèle'
    )
    
    # Relation Many2One vers Constructeur
    constructeur_id = fields.Many2one(
        comodel_name='rav.constructeur',
        string='Constructeur',
        required=True,
        ondelete='cascade',
        help='Constructeur de ce modèle'
    )
    
    # Relation One2Many vers System
    system_ids = fields.One2many(
        comodel_name='rav.system',
        inverse_name='modele_id',
        string='Systèmes',
        help='Liste des systèmes disponibles pour ce modèle'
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