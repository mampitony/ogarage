# -*- coding: utf-8 -*-

from odoo import models, fields, api


class RavConstructeur(models.Model):
    _name = 'rav.constructeur'
    _description = 'Constructeur de véhicules'
    _order = 'name'

    name = fields.Char(
        string='Nom du Constructeur',
        required=True,
        help='Nom du constructeur (ex: TOYOTA, RENAULT)'
    )
    description = fields.Text(
        string='Description',
        help='Description détaillée du constructeur'
    )
    photo = fields.Binary(
        string='Photo',
        help='Logo ou photo du constructeur'
    )
    
    # Relation One2Many
    modele_ids = fields.One2many(
        comodel_name='rav.modele',
        inverse_name='constructeur_id',
        string='Modèles',
        help='Liste des modèles de ce constructeur'
    )
    
    modele_count = fields.Integer(
        string='Nombre de Modèles',
        compute='_compute_modele_count',
        store=True
    )
    
    @api.depends('modele_ids')
    def _compute_modele_count(self):
        for record in self:
            record.modele_count = len(record.modele_ids)
    
    _sql_constraints = [
        ('name_unique', 'UNIQUE(name)', 'Le nom du constructeur doit être unique!')
    ]