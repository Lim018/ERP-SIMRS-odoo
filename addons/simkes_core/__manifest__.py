{
    'name': 'SEHATKAN SIMRS Core',
    'version': '17.0.1.0.0',
    'category': 'Healthcare',
    'summary': 'Sistem Informasi Manajemen Rumah Sakit - Custom Module',
    'description': """
        Custom module untuk SEHATKAN SIMRS:
        - Registrasi pasien (extends res.partner)
        - Antrian digital per poli
        - Rekam medis elektronik (SOAP)
        - Resep elektronik
        - Dashboard KPI
    """,
    'author': 'Kelompok 1 - D4 Teknik Informatika UNAIR',
    'website': '',
    'license': 'LGPL-3',
    'depends': [
        'base',
        'contacts',
        'crm',
        'sale_management',
        'stock',
        'purchase',
        'account',
    ],
    'data': [
        'security/security_groups.xml',
        'security/ir.model.access.csv',
        'data/sequence_data.xml',
        'data/poli_data.xml',
        'views/patient_views.xml',
        'views/queue_views.xml',
        'views/medical_record_views.xml',
        'views/prescription_views.xml',
        'views/dashboard_views.xml',
        'views/menu.xml',
    ],
    'demo': [
        'data/demo_patients.xml',
        'data/demo_products.xml',
        'data/demo_suppliers.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
}
