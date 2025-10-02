{
    'name': "Project Request",
    'summary': "Create a request to generate a project.",
    'version': '1.0',
    'category': 'Project',
    'author': 'Your Name',
    'depends': ['project', 'sale_project'],
    'data': [
        'security/ir.model.access.csv',
        'views/project_request_views.xml',
    ],
    'installable': True,
    'application': True,
}