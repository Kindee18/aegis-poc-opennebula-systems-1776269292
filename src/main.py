import boto3
from botocore.exceptions import ClientError

class CloudOperations:
    """Mock AWS cloud operations for OpenNebula integration."""

    def __init__(self):
        self.ec2 = boto3.client('ec2', region_name='us-east-1')

    def create_vm(self, vm_name, instance_type='t2.micro', image_id='ami-12345678'):
        """Mock creation of a VM instance."""
        try:
            response = self.ec2.run_instances(
                ImageId=image_id,
                InstanceType=instance_type,
                MinCount=1,
                MaxCount=1,
                TagSpecifications=[{
                    'ResourceType': 'instance',
                    'Tags': [{'Key': 'Name', 'Value': vm_name}]
                }]
            )
            return response['Instances'][0]['InstanceId']
        except ClientError as e:
            print(f"Error creating VM: {e}")
            return None

    def delete_vm(self, instance_id):
        """Mock deletion of a VM instance."""
        try:
            self.ec2.terminate_instances(InstanceIds=[instance_id])
            return True
        except ClientError as e:
            print(f"Error deleting VM: {e}")
            return False

    def list_vms(self):
        """Mock listing of VM instances."""
        try:
            response = self.ec2.describe_instances()
            vms = []
            for reservation in response['Reservations']:
                for instance in reservation['Instances']:
                    vms.append({
                        'InstanceId': instance['InstanceId'],
                        'State': instance['State']['Name'],
                        'Name': next((tag['Value'] for tag in instance.get('Tags', []) if tag['Key'] == 'Name'), 'Unnamed')
                    })
            return vms
        except ClientError as e:
            print(f"Error listing VMs: {e}")
            return []

if __name__ == "__main__":
    cloud_ops = CloudOperations()
    print("Creating VM...")
    vm_id = cloud_ops.create_vm("test-vm")
    print(f"VM created with ID: {vm_id}")
    print("Listing VMs...")
    vms = cloud_ops.list_vms()
    for vm in vms:
        print(f"VM: {vm['Name']} (ID: {vm['InstanceId']}, State: {vm['State']})")
    if vm_id:
        print("Deleting VM...")
        cloud_ops.delete_vm(vm_id)
        print("VM deleted.")
