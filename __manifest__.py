# -*- coding: utf-8 -*-
{
    'name': 'RAV Garage Catalogue',
    'version': '1.0.0',
    'category': 'Services/Garage',
    'summary': 'Gestion du catalogue des véhicules pour garage',
    'description': """
        Module de gestion du catalogue garage
        =====================================
        * Gestion des constructeurs
        * Gestion des modèles de véhicules
        * Gestion des systèmes d'injection
        * Gestion des codes moteurs
        * Gestion des moteurs
    """,
    'author': 'RAV',
    'website': 'https://www.rav-garage.com',
    'depends': ['base',"product", "web","hr"],
    'data': [
        'security/ir.model.access.csv',
        'views/rav_constructeur_views.xml',
        'views/rav_modele_views.xml',
        'views/rav_system_views.xml',
        'views/rav_code_moteur_views.xml',
        'views/rav_moteur_views.xml',
        'views/rav_garage_menu.xml',
    ],
    'images': ['static/description/icon.png'],
    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'LGPL-3',
}