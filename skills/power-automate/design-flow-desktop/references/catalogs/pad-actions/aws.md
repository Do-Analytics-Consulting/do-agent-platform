# AWS actions

Fonte: https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/aws

> [!IMPORTANT] > You need an active AWS subscription to deploy AWS actions in your desktop flows. Power Automate enables users to handle EC2 instances, volumes, and snapshots through the AWS group of actions. Before deploying any AWS action, create a new EC2 session using the **Create EC2 session** action. To use a credentials file for authentication, disable **Access keys** and populate **Profile name** and **Profile location**. If you don't want to reference a profile name explicitly, choose **default** in **Profile name** to use the default profile. :::image type="content" source="media/aws

Ações: 15

## Start EC2 instance

Start EC2 instance(s).

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| EC2 client | No | EC2 client |  | The EC2 client |
| Instance IDs | No | List of Text values |  | The instance IDs to start |

Produz: `StartingEc2Instances` (List of Instance state changes)

Exceções: Authentication failed; Unauthorized operation; Invalid instance ID; Insufficient capacity; Amazon service request failed

## Stop EC2 instance

Stop EC2 instance(s).

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| EC2 client | No | EC2 client |  | The EC2 client |
| Instance IDs | No | List of Text values |  | The instance IDs to stop |
| Force stop | N/A | Boolean value | False | Specifies whether to force the instances to stop. The instances don't have an opportunity to flush file system caches or file system metadata |
| Hibernation: | N/A | Boolean value | False | Specifies whether to hibernate the instance, if it was enabled for hibernation at launch. If the instance can't hibernate successfully, a normal shutdown occurs |

Produz: `StoppingEc2Instances` (List of Instance state changes)

Exceções: Authentication failed; Unauthorized operation; Unsupported operation; Invalid instance ID; Amazon service request failed

## Reboot EC2 instance

Reboot EC2 instance(s).

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| EC2 client | No | EC2 client |  | The EC2 client |
| Instance IDs | No | List of Text values |  | The instance IDs to reboot |

Exceções: Authentication failed; Unauthorized operation; Unsupported operation; Invalid instance ID; Incorrect state for the request; Amazon service request failed

## Get available EC2 instances

Get information for the relevant EC2 instances.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| EC2 client | No | EC2 client |  | The EC2 client |
| Availability zone | Yes | Text value |  | Specifies the availability zone, a region code followed by a letter identifier |
| Instance state | N/A | Pending, All, Unknown, Running, Shutting down, Terminated, Stopping, Stopped | All | The state of the instance (pending, running, shutting down, terminated, stopping, stopped) |

Produz: `Ec2InstancesInfo` (List of EC2 instances info)

Exceções: Authentication failed; Unauthorized operation; Amazon service request failed

## Describe instances

Returns all the information for the specified EC2 instance(s).

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| EC2 client | No | EC2 client |  | The EC2 client |
| Instance IDs | Yes | List of Text values |  | The instance IDs to describe |
| Availability zone | Yes | Text value |  | Specifies the availability zone, a region code followed by a letter identifier |
| Instance state | N/A | Pending, All, Unknown, Running, Shutting down, Terminated, Stopping, Stopped | All | The current state of the instance |

Produz: `Ec2Instances` (List of EC2 instances)

Exceções: Authentication failed; Unauthorized operation; Invalid instance ID; Amazon service request failed

## Create snapshot

Create a snapshot of an EBS volume and stores it in Amazon S3.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| EC2 client | No | EC2 client |  | The EC2 client |
| Volume ID | No | Text value |  | The ID of the EBS volume |
| Name | Yes | Text value |  | The name of the snapshot |
| Description | Yes | Text value |  | A description for the snapshot |
| Purpose | Yes | Text value |  | The purpose of the snapshot |

Produz: `Snapshot` (EBS snapshot)

Exceções: Authentication failed; Unauthorized operation; Invalid volume; Resource's limit is exceeded; Amazon service request failed

## Describe snapshots

Describes the specified EBS snapshots available.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| EC2 client | No | EC2 client |  | The EC2 client |
| Describe snapshots mode | N/A | All snapshots, Snapshots by ID, Snapshots by owner ID, Snapshots by restorable … | All snapshots | Specifies whether to get all snapshots of the defined region or filter snapshots by their ID, owner, or user by which they're restorable |
| Snapshot IDs | Yes | List of Text values |  | The snapshot IDs to describe |
| Owner IDs | Yes | List of Text values |  | The owner IDs who own the snapshots |
| Restorable by user IDs | Yes | List of Text values |  | The IDs of the AWS accounts that can create volumes from the snapshot |

Produz: `EBSSnapshots` (List of EBS snapshots)

Exceções: Authentication failed; Unauthorized operation; Invalid snapshot ID; Invalid user ID; Amazon service request failed

## Delete snapshot

Delete the specified snapshot.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| EC2 client | No | EC2 client |  | The EC2 client |
| Snapshot ID | No | Text value |  | The ID of the EBS snapshot to delete |

Exceções: Authentication failed; Unauthorized operation; Invalid snapshot ID; The resource is in use; Amazon service request failed

## Create volume

Create an EBS volume.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| EC2 client | No | EC2 client |  | The EC2 client |
| Name | Yes | Text value |  | The desired name for the volume |
| Purpose | Yes | Text value |  | The purpose of the volume, if any |
| Availability zone | No | Text value |  | Specifies the availability zone, a region code followed by a letter identifier |
| From snapshot | N/A | Boolean value | False | Specifies whether to create the volume from a specified snapshot |
| Snapshot ID | No | Text value |  | The snapshot from to create the volume from |
| Volume size | No | Text value |  | The size of the volume in GBs |
| Size | Yes | Text value |  | The size must be equal to or larger than the snapshot size |
| Encrypted | N/A | Boolean value | False | Specifies whether to encrypt the volume |
| Volume type | N/A | Gp2, Standard, Io1, Sc1, St1 | Gp2 | The type of the volume |

Produz: `Volume` (EBS volume)

Exceções: Authentication failed; Unauthorized operation; Invalid parameter; Invalid zone; Resource's limit is exceeded; Volume type isn't supported in the specified zone; Amazon service request failed

## Attach volume

Attach an EBS volume to an EC2 instance.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| EC2 client | No | EC2 client |  | The EC2 client |
| Volume ID | No | Text value |  | The ID of the EBS volume |
| Instance ID | No | Text value |  | The ID of the instance |
| Device name | No | Text value |  | The name of the device |

Exceções: Authentication failed; Unauthorized operation; Unsupported operation; Invalid parameter; Invalid volume; The resource is in use; Amazon service request failed

## Detach volume

Detach an EBS volume from an EC2 instance.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| EC2 client | No | EC2 client |  | The EC2 client |
| Volume ID | No | Text value |  | The ID of the EBS volume |
| Instance ID | Yes | Text value |  | The ID of the instance |
| Device name | Yes | Text value |  | The name of the device |
| Force detachment | N/A | Boolean value | False | Specifies whether to force detachment, if the previous detachment attempt didn't occur cleanly |

Exceções: Authentication failed; Unauthorized operation; Unsupported operation; Invalid parameter; Invalid attempt to detach; Incorrect state for the request; Amazon service request failed

## Describe volumes

Describe the specified EBS volumes.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| EC2 client | No | EC2 client |  | The EC2 client |
| Describe volumes mode | N/A | All volumes, Volumes of the specified instance, Volumes with the specified IDs | All volumes | Specifies whether to describe all volumes, volumes specified by ID or volumes of an instance |
| Volume IDs | No | List of Text values |  | The volume IDs to describe |
| Instance ID | No | Text value |  | The ID of the instance that the volume is attached to |

Produz: `EBSVolumes` (List of EBS volumes)

Exceções: Authentication failed; Unauthorized operation; Invalid parameter; Amazon service request failed

## Delete volume

Delete the specified EBS volume.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| EC2 client | No | EC2 client |  | The EC2 client |
| Volume ID | No | Text value |  | The ID of the EBS volume to delete |

Exceções: Authentication failed; Unauthorized operation; Invalid parameter; Invalid volume; Incorrect state for the request; The resource is in use; Amazon service request failed

## Create EC2 session

Create an EC2 client to automate EC2 web services.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Access keys | N/A | Boolean value | False | Specifies whether to use access key ID and secret access key in order to create the EC2 session |
| Access key ID | No | Text value |  | The AWS access key ID |
| Secret | No | Direct encrypted input or Text value |  | The AWS secret access key |
| Region endpoint | No | Text value |  | The region constant to use that determines the endpoint to use |
| Profile name | No | Text value | default | The name of the profile to use |
| Profile location | Yes | Text value |  | The location of the credentials file that contains the profile to use |

Produz: `Ec2Client` (EC2 client)

Exceções: Profile doesn't exist; Invalid profile; Create session failed

## End EC2 session

Dispose an open EC2 client.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| EC2 client | No | EC2 client |  | The EC2 client |
