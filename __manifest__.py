# -*- coding: utf-8 -*-
{
    'name': 'Stock Picking Layout Templates',
    'version': '18.0.1.0.1',
    'category': 'Inventory',
    'summary': 'Layouts de Lista de Preparação, Guia de Entrega, Devolução e Remessa (PT-PT / EN-GB)',
    'author': 'Amilton Bandeira',
    'depends': ['sale_management', 'stock', 'web'],
    'data': [
        'report/report_actions.xml',
        'report/report_lp_template.xml',
        'report/report_picking_vossa_vr_template.xml',
        'report/report_picking_guia_entrega_template.xml',
        'report/report_picking_guia_devolucao_template.xml',
        'report/report_picking_guia_remessa_template.xml',
        'report/report_picking_vossa_vd_template.xml',
        'report/report_picking_vossa_ve_template.xml',
        'views/novo.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
