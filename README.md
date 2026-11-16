# NetApp DevOps Toolkit Scripts

This repository contains scripts for working with applications managed by
NetApp Astra Control. The Python scripts use `astraSDK` to manage applications
and create or monitor backups and snapshots.

## Scripts

| Script | Purpose |
| --- | --- |
| `scripts/astra_toolkit_setup.sh` | Writes an Astra toolkit configuration file. |
| `scripts/manageApp.py` | Registers a discovered application with Astra Control. |
| `scripts/createBackup.py` | Creates a backup of a managed application. |
| `scripts/createSnapshot.py` | Creates a snapshot of a managed application. |
| `scripts/waitforBackup.py` | Polls for a named backup to complete. |

## Prerequisites

- Python 3 and an installed, configured `astraSDK` for the Python scripts.
- An accessible Astra Control endpoint and the relevant account permissions.
- A cluster and application available to Astra Control.

The setup script writes `netapp-astra-toolkits-2.0/config.yaml` relative to the
current working directory. Ensure that directory exists before running it and
review the generated configuration before use. Protect credentials and do not
commit them to the repository. The generated `Authorization` value is a
placeholder and must be configured separately.

## Examples

Use the cluster and application names from your environment:

```bash
python3 scripts/manageApp.py <cluster> <application>
python3 scripts/createBackup.py -c <cluster> -a <application> -b <backup-name>
python3 scripts/createSnapshot.py -c <cluster> -a <application> -s <snapshot-name>
python3 scripts/waitforBackup.py -c <cluster> -a <application> -b <backup-name>
```

For the backup and snapshot scripts, use `-h` to display available options.

## License

[](https://github.com/NetApp/na_deploy_astra_on_openshift#license)
By accessing, downloading, installing or using the content in this repository, you agree the terms of the License laid out in [License](https://github.com/NetApp/na_deploy_astra_on_openshift/blob/master/license.txt) file.

Note that there are certain restrictions around producing and/or sharing any derivative works with the content in this repository. Please make sure you read the terms of the [License](https://github.com/NetApp/na_deploy_astra_on_openshift/blob/master/license.txt) before using the content. If you do not agree to all of the terms, do not access, download or use the content in this repository.
