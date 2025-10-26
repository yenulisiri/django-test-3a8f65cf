from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import CalculatorState

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_calculator_state_creation(self):
        state = CalculatorState.objects.create(result=10.0)
        self.assertEqual(state.result, 10.0)
        self.assertEqual(str(state), "Current Result: 10.0")

    def test_calculator_state_default_result(self):
        state = CalculatorState.objects.create()
        self.assertEqual(state.result, 0.0)