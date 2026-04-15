import pytest
from unittest.mock import patch, MagicMock
from src.main import CloudOperations

@pytest.fixture
def cloud_ops():
    return CloudOperations()

@patch('src.main.boto3.client')
def test_create_vm(mock_boto3, cloud_ops):
    mock_ec2 = MagicMock()
    mock_boto3.return_value = mock_ec2
    mock_ec2.run_instances.return_value = {
        'Instances': [{'InstanceId': 'i-12345678'}]
    }
    vm_id = cloud_ops.create_vm("test-vm")
    assert vm_id == "i-12345678"
    mock_ec2.run_instances.assert_called_once()

@patch('src.main.boto3.client')
def test_delete_vm(mock_boto3, cloud_ops):
    mock_ec2 = MagicMock()
    mock_boto3.return_value = mock_ec2
    result = cloud_ops.delete_vm("i-12345678")
    assert result is True
    mock_ec2.terminate_instances.assert_called_once_with(InstanceIds=["i-12345678"])

@patch('src.main.boto3.client')
def test_list_vms(mock_boto3, cloud_ops):
    mock_ec2 = MagicMock()
    mock_boto3.return_value = mock_ec2
    mock_ec2.describe_instances.return_value = {
        'Reservations': [{
            'Instances': [{
                'InstanceId': 'i-12345678',
                'State': {'Name': 'running'},
                'Tags': [{'Key': 'Name', 'Value': 'test-vm'}]
            }]
        }]
    }
    vms = cloud_ops.list_vms()
    assert len(vms) == 1
    assert vms[0]['InstanceId'] == 'i-12345678'
    assert vms[0]['Name'] == 'test-vm'
