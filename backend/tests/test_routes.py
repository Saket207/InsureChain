"""
Tests for Flask API routes.
"""
import pytest
import json
from unittest.mock import patch, MagicMock

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

os.environ['FLASK_ENV'] = 'testing'

from app import create_app


@pytest.fixture
def client():
    app = create_app('testing')
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


class TestHealthRoute:
    def test_health_returns_200(self, client):
        response = client.get('/api/health')
        assert response.status_code == 200

        data = response.get_json()
        assert data['status'] == 'online'
        assert data['service'] == 'InsureChain Backend'
        assert 'diagnostics' in data

    def test_health_has_diagnostics(self, client):
        response = client.get('/api/health')
        data = response.get_json()

        assert 'ml_models_loaded' in data['diagnostics']
        assert 'firebase_connected' in data['diagnostics']


class TestTriggerRoutes:
    @patch('ml.trigger_model.trigger_classifier.check_triggers')
    @patch('app.services.firestore_service.save_trigger_result')
    def test_trigger_check_success(self, mock_save, mock_check, client):
        mock_check.return_value = {
            "district": "nagpur",
            "triggers": {
                "drought": {"fired": False, "confidence": 0.35},
                "flood": {"fired": False, "confidence": 0.10},
                "heatwave": {"fired": False, "confidence": 0.45},
                "frost": {"fired": False, "confidence": 0.02},
            },
            "ndvi": 0.42,
            "weather_summary": {"rainfall_7d_avg": 2.1, "temp_max": 38.5},
            "data_timestamp": "2024-05-12T06:00:00Z",
        }
        mock_save.return_value = 'mock-id'

        response = client.post('/api/trigger-check',
            data=json.dumps({
                "lat": 21.1458,
                "lon": 79.0882,
                "district": "nagpur",
            }),
            content_type='application/json',
        )

        assert response.status_code == 200
        data = response.get_json()
        assert data['district'] == 'nagpur'
        assert 'triggers' in data
        assert 'drought' in data['triggers']

    def test_trigger_check_missing_fields(self, client):
        response = client.post('/api/trigger-check',
            data=json.dumps({"lat": 21.0}),
            content_type='application/json',
        )
        assert response.status_code == 400


class TestRiskRoutes:
    @patch('app.services.firestore_service.get_all_district_risk_scores')
    def test_get_all_risk_scores(self, mock_scores, client):
        mock_scores.return_value = [
            {"district": "Nagpur", "riskScore": 72, "riskLevel": "High"},
            {"district": "Yavatmal", "riskScore": 81, "riskLevel": "Critical"},
        ]

        response = client.get('/api/risk-scores')
        assert response.status_code == 200
        data = response.get_json()
        assert 'scores' in data
        assert data['count'] == 2

    def test_premium_calculate_missing_district(self, client):
        response = client.get('/api/premium-calculate')
        assert response.status_code == 400


class TestWeatherRoutes:
    @patch('app.services.nasa_power_service.fetch_current_weather')
    def test_weather_valid_district(self, mock_fetch, client):
        import pandas as pd
        mock_fetch.return_value = pd.DataFrame({
            'date': pd.date_range('2024-01-01', periods=5, freq='D'),
            'rainfall_mm': [1.0, 2.0, 0.0, 3.0, 1.5],
            'temperature_c': [25.0, 26.0, 27.0, 25.5, 24.0],
            'humidity_pct': [60.0, 55.0, 50.0, 65.0, 70.0],
        })

        response = client.get('/api/weather/nagpur?days=5')
        assert response.status_code == 200
        data = response.get_json()
        assert data['district'] == 'nagpur'
        assert len(data['data']) == 5

    def test_weather_invalid_district(self, client):
        response = client.get('/api/weather/nonexistent')
        assert response.status_code == 404


class TestDeleteFarmerRoute:
    """An account can be deleted only by its owner."""

    URL = '/api/delete-farmer/farmer-1'
    HEADERS = {'Authorization': 'Bearer token'}

    def test_needs_sign_in(self, client):
        with patch('app.services.firebase_init.get_db', return_value=MagicMock()) as db:
            assert client.delete(self.URL).status_code == 401
            db.return_value.collection.assert_not_called()

    def test_rejects_bad_token(self, client):
        with patch('app.services.firebase_init.get_db', return_value=MagicMock()), \
             patch('firebase_admin.auth.verify_id_token', side_effect=ValueError('bad')):
            assert client.delete(self.URL, headers=self.HEADERS).status_code == 401

    def test_rejects_other_farmer(self, client):
        with patch('app.services.firebase_init.get_db', return_value=MagicMock()) as db, \
             patch('firebase_admin.auth.verify_id_token', return_value={'uid': 'farmer-2'}):
            assert client.delete(self.URL, headers=self.HEADERS).status_code == 403
            db.return_value.collection.assert_not_called()

    def test_owner_can_delete(self, client):
        with patch('app.services.firebase_init.get_db', return_value=MagicMock()), \
             patch('firebase_admin.auth.delete_user') as gone, \
             patch('firebase_admin.auth.verify_id_token', return_value={'uid': 'farmer-1'}):
            assert client.delete(self.URL, headers=self.HEADERS).status_code == 200
            gone.assert_called_once_with('farmer-1')


@pytest.mark.parametrize('url', ['/api/send-welcome-email', '/api/send-policy-email'])
def test_emails_need_sign_in(client, url):
    with patch('app.services.firebase_init.get_db', return_value=MagicMock()):
        assert client.post(url, json={'email': 'a@example.com'}).status_code == 401


def test_risk_score_with_coordinates_returns_json(client):
    import numpy as np
    score = {'riskScore': np.int64(54), 'transparency': {'x': np.float64(1.5)}, 'parts': [np.int64(2)]}
    with patch('ml.risk_model.risk_scorer.compute_district_risk_score', return_value=score):
        response = client.get('/api/risk-scores/nagpur?lat=21.1&lon=79.0')
    assert response.status_code == 200
    assert response.get_json() == {'riskScore': 54, 'transparency': {'x': 1.5}, 'parts': [2]}
