[![Python application test with Github Actions](https://github.com/jdarizasa/Python_Functions/actions/workflows/main.yml/badge.svg)](https://github.com/jdarizasa/Python_Functions/actions/workflows/main.yml)

# Python_Functions
Training on python and aws

## To call microservice
'''
curl -X 'POST' \
  'https://obscure-space-parakeet-595rj4gj5rqfvgw6-8080.app.github.dev/wiki' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "name": "Microsoft"
}'
'''

## To build container
'docker build .'

## To run container
'docker run -p '