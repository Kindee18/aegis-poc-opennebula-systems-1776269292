terraform {
  required_version = ">= 1.0.0"
  required_providers {
    libvirt = {
      source  = "dmacvicar/libvirt"
      version = "0.7.1"
    }
  }
}

provider "libvirt" {
  uri = "qemu:///system"
}

resource "libvirt_pool" "opennebula_storage" {
  name = "opennebula-storage"
  type = "dir"
  path = "/var/lib/libvirt/images/opennebula"
}

resource "libvirt_volume" "vm_disk" {
  name   = "vm-disk.qcow2"
  pool   = libvirt_pool.opennebula_storage.name
  source = "https://cloud-images.ubuntu.com/focal/current/focal-server-cloudimg-amd64.img"
  format = "qcow2"
}

resource "libvirt_domain" "opennebula_vm" {
  name   = "opennebula-vm"
  memory = "2048"
  vcpu   = 2

  disk {
    volume_id = libvirt_volume.vm_disk.id
  }

  network_interface {
    network_name = "default"
  }

  console {
    type        = "pty"
    target_port = "0"
    target_type = "serial"
  }

  graphics {
    type        = "spice"
    listen_type = "address"
    autoport    = true
  }
}
