#!/bin/sh

set -e

host="$1"
shift
port="$1"
shift 
timeout=60
echo "waiting for $host:$port.."
start_time=$(date +%s)
while ! nc -z "$host" "$port"; do
  if [ "$(($(date +%s) - start_time))" -gt "$timeout" ]; then
    echo "Error: Timeout waiting for $host:$port"
    exit 1
  fi
  sleep 1
done

echo "$host:$port is available, starting app..."
exec "$@"