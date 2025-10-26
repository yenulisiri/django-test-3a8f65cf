from django.test import TestCase
from rest_framework.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import CalculatorState
from testapp.serializers import CalculatorStateSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_serializer_valid_data(self):
        data = {'result': 5.0}
        serializer = CalculatorStateSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        validated_data = serializer.validated_data
        state = CalculatorState.objects.create(**validated_data)
        self.assertEqual(state.result, 5.0)

    def test_serializer_invalid_data(self):
        data = {'result': 'invalid'}
        serializer = CalculatorStateSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('result', serializer.errors)

    def test_serializer_read_only_fields(self):
      state = CalculatorState.objects.create(result=10.0)
      serializer = CalculatorStateSerializer(state)
      self.assertEqual(serializer.data['id'], state.id)