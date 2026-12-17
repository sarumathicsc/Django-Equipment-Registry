
# Import Django's AppConfig class.
from django.apps import AppConfig


# Define the configuration for the Equipment application.
class EquipmentConfig(AppConfig):

    # Use BigAutoField as the default primary key type.
    default_auto_field = 'django.db.models.BigAutoField'

    # Specify the application name.
    name = 'equipment'

    # This method runs when the application is ready.
    def ready(self):

        # Import signals to register the signal receivers.
        import equipment.signals

