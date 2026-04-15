# OpenNebula Cloud Engineering PoC

## Overview
This Proof of Concept (PoC) demonstrates the design, integration, deployment, and maintenance of large-scale cloud-based solutions using OpenNebula Systems. The solution leverages:

- **OpenNebula**: Cloud management platform for virtualization and orchestration.
- **Ruby**: For scripting and automation tasks.
- **KVM/QEMU**: Full virtualization support for high-performance VMs.
- **qcow2**: Disk image format for efficient storage.
- **Terraform**: Infrastructure-as-Code (IaC) for provisioning cloud resources.
- **Prometheus**: Monitoring and alerting for cloud infrastructure.
- **Linux**: Host OS for running the cloud stack.

## Architecture
The PoC includes:
1. **Terraform IaC**: Defines and provisions cloud resources.
2. **Python Logic**: Simulates cloud operations with mock AWS interactions.
3. **Testing**: Pytest for validating the Python logic.
4. **Makefile**: Simplifies common tasks like testing.

## Prerequisites
- Terraform (v1.0+)
- Python (3.8+)
- Ruby (for OpenNebula interactions)
- KVM/QEMU (for VM management)
- Prometheus (for monitoring)
- Linux (Ubuntu 20.04+ recommended)

## Setup
1. Clone the repository.
2. Install dependencies:
   ```bash
   sudo apt-get update
   sudo apt-get install -y terraform python3 python3-pip ruby qemu-kvm libvirt-daemon-system
   pip3 install pytest boto3
   ```
3. Initialize Terraform:
   ```bash
   cd terraform
   terraform init
   ```
4. Run the PoC:
   ```bash
   make test
   ```

## License
MIT
