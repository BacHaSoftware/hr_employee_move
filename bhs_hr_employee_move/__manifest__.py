# -*- coding: utf-8 -*-

{
    'name': 'Employee Transfer Management',
    'version': '20.0.1.0.0',
    'category': 'Generic Modules/Human Resources',
    'summary': """
        Internal Employees Transfer Record
    """,
    'description': """Internal Employees Transfer Record""",
    'author': 'Bac Ha Software',
    'company': 'Bac Ha Software',
    'website': 'https://bachasoftware.com',
    'maintainer': 'Bac Ha Software',
    'depends': ['hr', 'hr_recruitment', 'hr_holidays', 'hr_maintenance'],
    'data': [
        'views/department_move_view.xml',
        'views/transfer_intern_view.xml',
        'security/ir.access.csv',

    ],
    'images': ['static/description/banner.png'],
    'installable': True,
    'auto_install': False,
    'application': False,
    'license': 'LGPL-3'
}