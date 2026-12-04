# © 2026 Solvos Consultoría Informática (<http://www.solvos.es>)
# License LGPL-3 - See https://www.gnu.org/licenses/lgpl-3.0.html
{
    'name': 'Stock Picking Type Destination Location Check',
    'summary': """Forbid validating transfers whose destination location """
        """differs from the planned one, per operation type""",
    'version': '15.0.1.0.0',
    'category': 'Warehouse Management',
    'website': 'https://github.com/solvosci/slv-stock',
    'author': 'Solvos',
    'license': 'LGPL-3',
    'depends': ['stock'],
    'data': [
        'views/stock_picking_type_views.xml',
        'views/stock_picking_views.xml'
        ],
    'installable': True,
}
