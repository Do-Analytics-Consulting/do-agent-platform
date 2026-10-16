# Azure actions

Fonte: https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/azure

> [!IMPORTANT] > You need an active Azure subscription to deploy Azure actions in your desktop flows. Power Automate allows you to manage Azure virtual machines through the Azure group of actions. To implement Azure functionality in your desktop flows, create a new Azure session using the **Create session** action. This action requires you to enter the **Client ID**, an authentication key for the specific application, and the respective password. Additionally, enter the **Tenant ID** that is the Microsoft Entra in which you've created the application. Lastly, populate the appropriate **Subscri

Ações: 20

## Get resource groups

Gets the resource groups based on the specified criteria.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Azure client | No | Azure client |  | The client used to connect to Azure |
| Resource group name | Yes | Text value |  | The name of the resource group |

Produz: `ResourceGroups` (List of Azure resource groups)

Exceções: Failed to get the resource groups with the specified criteria

## Create resource group

Creates a new resource group.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Azure client | No | Azure client |  | The client used to connect to Azure |
| Resource group name | No | Text value |  | The name of the resource group |
| Location | No | Text value |  | The location where the new disk will be created |

Produz: `ResourceGroup` (Azure resource group)

Exceções: Resource group already exists; Failed to create resource group

## Delete resource group

Deletes the specified resource group and all the contained resources.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Azure client | No | Azure client |  | The client used to connect to Azure |
| Resource group name | No | Text value |  | The name of the resource group |

Exceções: Failed to delete the resource group

## Get disks

Gets the disks based on the specified criteria.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Azure client | No | Azure client |  | The client used to connect to Azure |
| Retrieve disks | N/A | All, With the specified resource group, With the specified name in all resource… | All | Specify which disks to retrieve |
| Resource group | No | Text value |  | The resource group where the disks reside |
| Disk name | No | Text value |  | The name of the disk |

Produz: `Disks` (List of Azure managed disks)

Exceções: Disk wasn't found; Resource group wasn't found; Failed to get the disks with the specified criteria

## Attach disk

Attaches an existing disk to the virtual machine with the specified name and resource group.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Azure client | No | Azure client |  | The client used to connect to Azure |
| Virtual machine name | No | Text value |  | The VM where the disk will be attached |
| VM resource group | No | Text value |  | The resource group of the VM |
| Disk is managed | N/A | Boolean value | True | Specify whether the disk to attach is managed |
| Disk name | No | Text value |  | The name of the disk to attach |
| Disk's resource group | No | Text value |  | The resource group of the disk |
| Storage account | No | Text value |  | The storage account where VHD file is located |
| Container | No | Text value |  | The container that holds the VHD file |
| VHD file | No | Text value |  | The name of the VHD file |

Exceções: VM wasn't found; Disk wasn't found; Both unmanaged and managed disk can't exist together in a VM; Failed to attach the disk

## Detach disk

Detaches the disk from the virtual machine with the specified name and resource group.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Azure client | No | Azure client |  | The client used to connect to Azure |
| Virtual machine name | No | Text value |  | The VM from where the disk will be detached |
| Virtual machine's resource group | No | Text value |  | The resource group of the VM |
| Disk name | No | Text value |  | The name of the disk to detach |
| Disk is managed | N/A | Boolean value | True | Specify whether the disk to detach is managed |

Exceções: VM wasn't found; Failed to detach because the disk isn't attached to the specified VM; Failed to detach disk

## Create managed disk

Creates a managed disk with the specified settings.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Azure client | No | Azure client |  | The client used to connect to Azure |
| Disk name | No | Text value |  | The name of the managed disk to create |
| Resource group option | N/A | Use existing, Create new | Use existing | Specify whether a new resource group will be created or an existing one will be used |
| Resource group name | No | Text value |  | The resource group of the disk |
| Location | No | Text value |  | The location where the new disk is created |
| Source type | N/A | None, Snapshot, Storage blob | None | Specifies whether to create an empty disk or use the snapshot of another disk or use a blob in a storage account |
| Snapshot name | No | Text value |  | The managed snapshot to use as a source |
| Snapshot's resource group | No | Text value |  | The resource group of the snapshot |
| Blob URL | No | Text value |  | The URL of the blob |
| Disk size in GB | No | Numeric value |  | Size of the disk in GB |
| Storage account type | N/A | Standard HDD, Premium SSD, Standard SSD, Ultra disk SSD | Standard HDD | The disk type |
| Storage account name | No | Text value |  | The name of the storage account where VHD file is stored |
| Availability zone | Yes | Text value |  | The availability zone for the managed disk |

Produz: `ManagedDisk` (Azure managed disk)

Exceções: Resource group already exists; Resource group wasn't found; The resource with the specified name already exists; Snapshot wasn't found; Failed to create disk

## Delete disk

Deletes the managed disk with the specified name and resource group.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Azure client | No | Azure client |  | The client used to connect to Azure |
| Disk name | No | Text value |  | The name of the managed disk to delete |
| Resource group | No | Text value |  | The resource group of the disk |

Exceções: Disk wasn't found; Failed to delete the disk because it's attached to a VM; Failed to delete disk

## Get snapshots

Gets the snapshots based on the specified criteria.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Azure client | No | Azure client |  | The client used to connect to Azure |
| Retrieve snapshots | N/A | All, With the specified resource group, With the specified name in all resource… | All | Specify which snapshots to retrieve |
| Resource group | No | Text value |  | The resource group where the snapshots reside |
| Snapshot name | No | Text value |  | The name of the snapshot |

Produz: `Snapshots` (List of Azure snapshots)

Exceções: Snapshot wasn't found; Resource group wasn't found; Failed to get the snapshots with the specified criteria

## Create snapshot

Creates a snapshot from the specified disk.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Azure client | No | Azure client |  | The client used to connect to Azure |
| Snapshot name | No | Text value |  | The name of the snapshot to create |
| Resource group option | N/A | Use existing, Create new | Use existing | Specifies whether a new resource group will be created or an existing one will be used |
| Resource group | No | Text value |  | The resource group where the snapshot will be created |
| Location | No | Text value |  | The location where the new disk will be created |
| Source disk | No | Text value |  | The name of the managed disk that will be used as source data |
| Source disk's resource group | No | Text value |  | The resource group of the managed disk that will be used as source data |

Produz: `Snapshot` (Azure snapshot)

Exceções: Resource group already exists; Resource group wasn't found; The resource with the specified name already exists; Disk wasn't found; Failed to create snapshot

## Delete snapshot

Deletes the snapshot with the specified name and resource group.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Azure client | No | Azure client |  | The client used to connect to Azure |
| Snapshot name | No | Text value |  | The name of the snapshot to delete |
| Resource group | No | Text value |  | The resource group of the snapshot |

Exceções: Snapshot wasn't found; Failed to delete snapshot

## Get virtual machines

Gets the basic information for the virtual machines.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Azure client | No | Azure client |  | The client used to connect to Azure |
| Resource group | Yes | Text value |  | The resource group of the virtual machine |
| Status | N/A | Running, Deallocating, Deallocated, Starting, Stopped, Stopping, Unknown, Any | Any | The status of the virtual machine |

Produz: `VirtualMachinesInfo` (List of Azure virtual machine info)

Exceções: Resource group wasn't found; Failed to get the VMs with basic information

## Describe virtual machine

Gets all the information for the virtual machine(s) based on the specified criteria.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Azure client | No | Azure client |  | The client used to connect to Azure |
| Describe virtual machines | N/A | All, With the specified resource group, With the specified name in all resource… | All | Specify which virtual machines to describe |
| Resource group | No | Text value |  | The resource group of the virtual machine |
| Virtual machine name | No | Text value |  | The name of the virtual machine |
| Status | N/A | Running, Deallocating, Deallocated, Starting, Stopped, Stopping, Unknown, Any | Any | The status of the virtual machine |

Produz: `VirtualMachines` (List of Azure virtual machines)

Exceções: VM wasn't found; Resource group wasn't found; Failed to get basic information of the VM(s)

## Start virtual machine

Starts the virtual machine.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Azure client | No | Azure client |  | The client used to connect to Azure |
| Virtual machine name | No | Text value |  | The name of the virtual machine |
| Resource group | No | Text value |  | The resource group of the virtual machine |

Exceções: VM wasn't found; Failed to start the VM

## Stop virtual machine

Stops the virtual machine and delocates the related hardware (CPU and memory) and network resources.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Azure client | No | Azure client |  | The client used to connect to Azure |
| Virtual machine name | No | Text value |  | The name of the virtual machine |
| Resource group | No | Text value |  | The resource group of the virtual machine |

Exceções: VM wasn't found; Failed to stop the VM

## Shut down virtual machine

Shuts down the operating system of a virtual machine.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Azure client | No | Azure client |  | The client used to connect to Azure |
| Virtual machine name | No | Text value |  | The name of the virtual machine |
| Resource group | No | Text value |  | The resource group of the virtual machine |

Exceções: VM wasn't found; Failed to shut down the VM

## Restart virtual machine

Restarts a virtual machine.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Azure client | No | Azure client |  | The client used to connect to Azure |
| Virtual machine name | No | Text value |  | The name of the virtual machine |
| Resource group | No | Text value |  | The resource group of the virtual machine |

Exceções: VM wasn't found; Failed to restart the VM

## Create session

Creates an Azure session.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Client ID | No | Text value |  | The client ID of the application, also known as application ID, which identifies the application that is using the token |
| Client secret | No | Direct encrypted input or Text value |  | The secret for the client ID |
| Tenant ID | No | Text value |  | The directory ID of the Microsoft Entra |
| Subscription ID | Yes | Text value |  | The Azure subscription ID. If not provided, the default subscription will be used |

Produz: `AzureClient` (Azure client)

Exceções: Failed to create Azure client

## Get subscriptions

Gets subscriptions that the current account can access.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Azure client | No | Azure client |  | The client used to connect to Azure |

Produz: `Subscriptions` (List of Azure subscriptions)

Exceções: Failed to get the subscriptions with the specified criteria

## End session

Ends an Azure session.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Azure client | No | Azure client |  | The client used to connect to Azure |
