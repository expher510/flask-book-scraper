#!/bin/sh
source .venv/bin/activate

# Use port 8080 if $PORT is not set, otherwise use the value of $PORT
PORT_TO_USE=${PORT:-8080}

echo "Starting server on port $PORT_TO_USE"
python -u -m flask --app main run --host=0.0.0.0 -p $PORT_TO_USE --debug
