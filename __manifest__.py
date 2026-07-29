{
    'name': 'Stock Picking Layout Templates',
    'version': '18.0.1.0.0',
    'category': 'Inventory',
    'summary': 'Layouts de Lista de Preparação, Guia de Entrega, Devolução e Remessa (PT-PT / EN-GB)',
    'description': """
Documentos cobertos:
- LP / PL  -> Lista de Preparação / Picking List      (modelo: sale.order)
- GE / DN  -> Guia de Entrega / Delivery Note          (modelo: stock.picking)
- GD / RN  -> Guia de Devolução / Return Note          (modelo: stock.picking)
- GR / DN  -> Guia de Remessa / Dispatch Note          (modelo: stock.picking)
- VGE      -> V/ Guia de Entrega                       (modelo: stock.picking)
- VGD      -> V/ Guia de Devolução                     (modelo: stock.picking)
- VGR      -> V/ Guia de Remessa                       (modelo: stock.picking)

Apenas 2 ir.actions.report (mínimo de actions, conforme pedido):
1) action_report_lp        -> sale.order    -> report_lp_document
2) action_report_picking   -> stock.picking -> report_picking_document
   (cobre GE/GD/GR/VGE/VGD/VGR - o título e o rótulo do parceiro
    são resolvidos dentro do próprio template, não por action)

Idioma PT/EN: resolvido automaticamente pela moeda da empresa
(company_id.currency_id.name == 'AOA' -> PT-PT, senão -> EN-GB).
""",
    'author': 'Amilton Bandeira',
    'depends': ['sale', 'stock', 'web'],
    'data': [
        'report/report_actions.xml',
        'report/report_lp_template.xml',
        'report/report_picking_template.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
