
# Import the post_save signal, which runs after a model object is saved.
from django.db.models.signals import post_save

# Import receiver to connect a function with a signal.
from django.dispatch import receiver

# Import the Equipment model from models.py.
from .models import Equipment


# Connect this function to the post_save signal of the Equipment model.
@receiver(post_save, sender=Equipment)

# This function runs automatically whenever an Equipment object is saved.
# kwargs: Receives additional signal information.
def equipment_saved(sender, instance, created, **kwargs):

    # Check whether the equipment record was newly created.
    if created:

        # Print a message when new equipment is added.
        print("New equipment added:", instance.equipment_name)

    # Execute this block when an existing equipment record is updated.
    else:

        # Print a message when existing equipment is updated.
        print("Equipment updated:", instance.equipment_name)


# Import the pre_save signal.
from django.db.models.signals import pre_save

# Connect this function to the pre_save signal of Equipment.
@receiver(pre_save, sender=Equipment)

# This function runs before an Equipment object is saved.
def equipment_before_save(sender, instance, **kwargs):

    # Print a message before saving the equipment.
    print("About to save equipment:", instance.equipment_name)

# Import the pre_delete and post_delete signals.
from django.db.models.signals import pre_delete, post_delete

# Connect this function to the pre_delete signal.
@receiver(pre_delete, sender=Equipment)

# This function runs before an Equipment record is deleted.
def equipment_before_delete(sender, instance, **kwargs):

    # Print the equipment name before deletion.
    print("About to delete equipment:", instance.equipment_name)


# Connect this function to the post_delete signal.
@receiver(post_delete, sender=Equipment)

# This function runs after an Equipment record is deleted.
def equipment_after_delete(sender, instance, **kwargs):

    # Print the equipment name after deletion.
    print("Equipment deleted:", instance.equipment_name)
