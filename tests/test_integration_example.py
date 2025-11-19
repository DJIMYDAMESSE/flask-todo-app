import pytest
from app import app


@pytest.fixture
def client():
    """Create a test client for the app"""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


def test_index_page(client):
    """Test that the index page loads"""
    response = client.get('/')
    assert response.status_code == 200


def test_add_item(client):
    """Test adding an item via POST request"""
    response = client.post('/add', data={'item': 'Test Item'})
    assert response.status_code == 302


def test_delete_item(client):
    """Test deleting an item"""
    client.post('/add', data={'item': 'Item to delete'})
    response = client.get('/delete/0')
    assert response.status_code == 302
