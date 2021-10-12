cat << EOF > config.yaml
headers:
  Authorization: Bearer $1
uid: $2
astra_project: $3
verifySSL: false
EOF


