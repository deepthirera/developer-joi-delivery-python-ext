#!/bin/bash
set -e

echo "======================================================================"
echo "JOI Delivery - Automated Setup"
echo "======================================================================"
echo ""

GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m'

print_success() { echo -e "${GREEN}✓${NC} $1"; }
print_error()   { echo -e "${RED}✗${NC} $1"; }
print_warning() { echo -e "${YELLOW}⚠${NC} $1"; }
print_info()    { echo "ℹ $1"; }

# Check Docker
echo "Checking Docker..."
if ! docker ps > /dev/null 2>&1; then
    print_error "Docker is not running. Please start Docker and try again."
    exit 1
fi
print_success "Docker is running"
echo ""

# Check docker-compose
echo "Checking Docker Compose..."
if ! command -v docker-compose &> /dev/null; then
    print_error "docker-compose is not installed. Please install it first."
    exit 1
fi
print_success "Docker Compose is installed"
echo ""

# Clean up existing containers
echo "Cleaning up existing containers..."
docker-compose down 2>/dev/null || true
docker rm -f joi-delivery-app 2>/dev/null || true
print_success "Cleanup complete"
echo ""

# Build and start
echo "Building and starting JOI Delivery..."
docker-compose up -d --build
print_success "Container started"
echo ""

# Wait for health
echo "Waiting for app to be healthy..."
TIMEOUT=60
ELAPSED=0
while [ $ELAPSED -lt $TIMEOUT ]; do
    STATUS=$(docker inspect --format='{{.State.Health.Status}}' joi-delivery-app 2>/dev/null || echo "starting")
    if [ "$STATUS" = "healthy" ]; then
        print_success "App is healthy"
        break
    fi
    echo "  Waiting... ($ELAPSED/$TIMEOUT seconds)"
    sleep 5
    ELAPSED=$((ELAPSED + 5))
done

if [ $ELAPSED -ge $TIMEOUT ]; then
    print_error "App failed to become healthy within $TIMEOUT seconds"
    echo "  Check logs with: docker logs joi-delivery-app"
    exit 1
fi
echo ""

echo "======================================================================"
echo "Setup Complete!"
echo "======================================================================"
echo ""
echo "  API:       http://localhost:8020"
echo "  Swagger:   http://localhost:8020/docs"
echo ""
echo "Useful commands:"
echo "  View logs:     docker logs joi-delivery-app"
echo "  Stop:          docker-compose down"
echo "  Run tests:     poetry run pytest"
echo ""
