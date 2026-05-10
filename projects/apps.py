from django.apps import AppConfig


class ProjectConfig(AppConfig):
    name = 'projects'

    def ready(self):
        print('hello')
        import projects.signals
