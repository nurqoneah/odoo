{
    'name': 'Custom Inventory Report',
    'version': '1.0',
    'summary': 'Tambahkan kolom kuantitas akhir pada laporan pergerakan stok.',
    'author': 'Your Name',
    'depends': ['stock'],
    'data': [
        'views/stock_move_line_inherit_view.xml'
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}