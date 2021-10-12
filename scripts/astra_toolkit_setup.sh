cat << EOF > netapp-astra-toolkits-2.0/config.yaml
headers:
  Authorization: Bearer $1
uid: $2
astra_project: $3
verifySSL: false
EOF


