# © 2026 Solvos Consultoría Informática (<http://www.solvos.es>)
# License LGPL-3.0 (https://www.gnu.org/licenses/lgpl-3.0.html)

{
    "name": "Stock Picking Default Return Location",
    "summary": """
        Adds a new field on stock picking type to set a default return location for returned pickings.
        When creating a return picking, the location will be set to the default return location if it is defined
        instead of the original location of the picking.
    """,
    "author": "Solvos",
    "license": "LGPL-3",
    "version": "15.0.1.0.0",
    "category": "Inventory/Inventory",
    "website": "https://github.com/solvosci/slv-stock",
    "depends": ["stock"],
    "data": [
        "views/stock_picking_type_views.xml",
    ],
}
