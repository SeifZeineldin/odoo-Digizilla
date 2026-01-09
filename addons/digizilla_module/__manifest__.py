{
    'name': 'Digizilla',
    'version': '17.0.1.0.0',
    'category': 'Custom',
    'summary': 'Custom Digizilla Module with Kanban, Form, and List views',
    'description': """
        Digizilla Module
        ================
        This module creates a custom model called Digizilla with:
        - Kanban, Form, and List views
        - Message tracking for all field changes
        - PDF report generation
        - Custom fields including customers and company selection
    """,
    'author': 'Digizilla',
    'website': 'https://www.digizilla.net',
    'depends': ['base', 'mail', 'web', 'account'],
    'data': [
        'security/ir.model.access.csv',
        'views/digizilla_views.xml',
        'report/digizilla_report.xml',
        'report/digizilla_report_template.xml',
        'views/digizilla_menu.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'digizilla_module/static/src/js/hide_create_button.js',
        ],
    },
    'installable': True,
    'application': True,
    'auto_install': False,
}
