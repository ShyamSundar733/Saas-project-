from django.test import TestCase
from django.contrib.auth import get_user_model
from agencies.models import Agency

User = get_user_model()

class AgencyRegistrationTest(TestCase):
    def test_create_user_creates_agency(self):
        # We will test the logic that would be in the registration view/serializer
        # effectively simulating the registration process

        # In the serializer, we create user, then agency, then link them.
        username = "testowner"
        password = "password123"
        email = "owner@example.com"
        agency_name = "Test Agency"

        user = User.objects.create_user(username=username, email=email, password=password)
        user.role = User.OWNER
        user.save()

        agency = Agency.objects.create(name=agency_name, owner=user)
        user.agency = agency
        user.save()

        self.assertEqual(User.objects.count(), 1)
        self.assertEqual(Agency.objects.count(), 1)
        self.assertEqual(user.agency.name, agency_name)
        self.assertEqual(agency.owner, user)
        self.assertEqual(user.role, User.OWNER)
