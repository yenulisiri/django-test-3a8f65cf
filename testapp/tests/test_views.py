from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import CalculatorState

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculate_url = reverse('calculate') # Use reverse to get the URL

    def test_get_endpoint(self):
        response = self.client.get(self.calculate_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('result', response.data)

    def test_post_addition_positive_numbers(self):
        data = {'operation': 'add', 'num1': 10.5, 'num2': 20.3}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 30.8)

    def test_post_addition_negative_and_zero(self):
        data = {'operation': 'add', 'num1': -5.75, 'num2': 0.0}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], -5.75)

    def test_post_addition_invalid_number_format(self):
        data = {'operation': 'add', 'num1': 10.5, 'num2': 'invalid_string_value'}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)

    def test_post_addition_missing_parameter(self):
        data = {'operation': 'add', 'num1': 15.0}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)

    def test_post_subtraction_positive_numbers(self):
        data = {'operation': 'subtract', 'num1': 5.5, 'num2': 2.3}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 3.2)

    def test_post_subtraction_negative_numbers(self):
        data = {'operation': 'subtract', 'num1': -10.0, 'num2': -3.5}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], -6.5)

    def test_post_subtraction_invalid_number_format(self):
        data = {'operation': 'subtract', 'num1': 15.0, 'num2': 'invalid_text'}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)

    def test_post_subtraction_missing_parameter(self):
        data = {'operation': 'subtract', 'num1': 20.0}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)

    def test_post_multiplication_positive_numbers(self):
        data = {'operation': 'multiply', 'num1': 5.0, 'num2': 2.5}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 12.5)

    def test_post_multiplication_negative_numbers(self):
        data = {'operation': 'multiply', 'num1': -3.0, 'num2': -2.0}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 6.0)

    def test_post_multiplication_invalid_number_format(self):
        data = {'operation': 'multiply', 'num1': 5.0, 'num2': 'abc'}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)

    def test_post_multiplication_missing_parameter(self):
        data = {'operation': 'multiply', 'num1': 10.0}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)

    def test_post_division_positive_numbers(self):
        data = {'operation': 'divide', 'num1': 10.5, 'num2': 2.0}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 5.25)

    def test_post_division_negative_numbers(self):
        data = {'operation': 'divide', 'num1': -9.0, 'num2': 3.0}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], -3.0)

    def test_post_division_zero_numerator(self):
        data = {'operation': 'divide', 'num1': 0.0, 'num2': 5.0}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 0.0)

    def test_post_division_by_zero(self):
        data = {'operation': 'divide', 'num1': 10.0, 'num2': 0.0}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)

    def test_post_division_invalid_number_format_numerator(self):
        data = {'operation': 'divide', 'num1': 'abc', 'num2': 2.0}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)

    def test_post_division_invalid_number_format_denominator(self):
        data = {'operation': 'divide', 'num1': 10.0, 'num2': 'xyz'}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)

    def test_calculator_state_persistence(self):
        response = self.client.get(self.calculate_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 0.0)

        data = {'operation': 'add', 'num1': 5, 'num2': 3}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 8.0)

        response = self.client.get(self.calculate_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 8.0)

        data = {'operation': 'multiply', 'num1': 6, 'num2': 7}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 42.0)

        response = self.client.get(self.calculate_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 42.0)

        data = {'operation': 'unknown', 'num1': 10, 'num2': 2}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

        response = self.client.get(self.calculate_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 42.0)

        data = {'operation': 'divide', 'num1': 10, 'num2': 0}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

        response = self.client.get(self.calculate_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 42.0)

    def test_clear_operation(self):
        data = {'operation': 'add', 'num1': 5, 'num2': 3}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 8.0)

        data = {'operation': 'clear', 'num1': 0, 'num2': 0} # Dummy data for num1 and num2, they won't be used.
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 0.0)

        response = self.client.get(self.calculate_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 0.0)

    def test_invalid_operation(self):
        data = {'operation': 'invalid_operation', 'num1': 1.0, 'num2': 2.0}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)