#!/bin/bash
set -euo pipefail

# Print versions for visibility
echo "Python version: $(python --version)"
echo "Poetry version: $(poetry --version)"
echo "Timezone: $TZ"

# Start cron in foreground
echo "Starting cron..."
exec cron -f
