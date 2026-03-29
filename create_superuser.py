import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'grocery_store.settings')
django.setup()

from users.models import User

def create_superuser():
    try:
        user = User.objects.create_superuser(
            username='admin',
            email='admin@grocery.com',
            password='admin123',
            first_name='Admin',
            last_name='User',
            role='admin'
        )
        print("Superuser created successfully!")
        print("Username: admin")
        print("Password: admin123")
    except Exception as e:
        print(f"Error creating superuser: {e}")

if __name__ == '__main__':
    create_superuser()
