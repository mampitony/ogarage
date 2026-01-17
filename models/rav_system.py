# -*- coding: utf-8 -*-

from odoo import models, fields, api


class RavSystem(models.Model):
    _name = 'rav.system'
    _description = 'Système d\'injection'
    _order = 'name'

    name = fields.Char(
        string='Nom du Système',
        required=True,
        help='Nom du système (ex: INJECTION COMMON RAIL)'
    )
    description = fields.Text(
        string='Description',
        help='Description détaillée du système'
    )
    photo = fields.Binary(
        string='Photo',
        help='Photo du système'
    )
    
    # Relations Many2One
    modele_id = fields.Many2one(
        comodel_name='rav.modele',
        string='Modèle',
        required=True,
        ondelete='cascade',
        help='Modèle de véhicule'
    )
    
    code_moteur_id = fields.Many2one(
        comodel_name='rav.code.moteur',
        string='Code Moteur',
        ondelete='restrict',
        help='Code du moteur'
    )
    
    moteur_id = fields.Many2one(
        comodel_name='rav.moteur',
        string='Moteur',
        ondelete='restrict',
        help='Type de moteur'
    )
    
    # Champs liés pour faciliter la recherche
    constructeur_id = fields.Many2one(
        comodel_name='rav.constructeur',
        related='modele_id.constructeur_id',
        string='Constructeur',
        store=True,
        readonly=True
    )
    
    @api.onchange('modele_id')
    def _onchange_modele_id(self):
        """Reset code moteur et moteur quand on change le modèle"""
        if self.modele_id:
            self.code_moteur_id = False
            self.moteur_id = False