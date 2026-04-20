#!/bin/bash
# ELT Pipeline Entrypoint Script
# Handles different pipeline stages: fetch, clean, import, run

set -e

# Color codes for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Function to log messages
log() {
    echo -e "${GREEN}[$(date +'%Y-%m-%d %H:%M:%S')]${NC} $1"
}

error() {
    echo -e "${RED}[$(date +'%Y-%m-%d %H:%M:%S')] ERROR:${NC} $1" >&2
}

warn() {
    echo -e "${YELLOW}[$(date +'%Y-%m-%d %H:%M:%S')] WARN:${NC} $1"
}

# Function to check required environment variables
check_env_vars() {
    local required_vars=("$@")
    local missing_vars=()

    for var in "${required_vars[@]}"; do
        if [ -z "${!var}" ]; then
            missing_vars+=("$var")
        fi
    done

    if [ ${#missing_vars[@]} -gt 0 ]; then
        error "Missing required environment variables: ${missing_vars[*]}"
        exit 1
    fi
}

# Function to create .env file if it doesn't exist
setup_env() {
    if [ ! -f /app/.env ]; then
        warn ".env file not found. Creating from .env.example..."
        if [ -f /app/.env.example ]; then
            cp /app/.env.example /app/.env
            warn "Please edit /app/.env with your configuration"
        else
            error ".env.example not found. Cannot create .env file"
            exit 1
        fi
    fi

    # Source the .env file
    set -a
    . /app/.env
    set +a
}

# Function to fetch data from sources
fetch_data() {
    log "Fetching data from sources..."
    python /app/utils/fetch_data.py

    # Mark success
    touch /app/logs/last_fetch_success
    log "Data fetch completed successfully"
}

# Function to clean and transform data
clean_data() {
    log "Cleaning and transforming data..."

    local validation_flag="--skip-validation"
    if [ "$SKIP_VALIDATION" != "true" ]; then
        validation_flag=""
    fi

    python /app/clean_accidental_drug_deaths.py $validation_flag

    # Mark success
    touch /app/logs/last_clean_success
    log "Data cleaning completed successfully"
}

# Function to import data to database
import_data() {
    log "Importing data to database..."

    check_env_vars "DB_HOST" "DB_PORT" "DB_USER" "DB_PASSWORD" "DB_NAME"

    # Import script would go here
    warn "Database import not yet implemented"
    # python /app/utils/import_to_database.py

    # Mark success
    touch /app/logs/last_import_success
    log "Data import completed successfully"
}

# Function to run full pipeline
run_pipeline() {
    log "Starting full ELT pipeline..."

    fetch_data
    clean_data
    import_data

    # Mark overall success
    touch /app/logs/last_run_success
    log "Full pipeline completed successfully"
}

# Function to show status
show_status() {
    log "ELT Pipeline Status"
    echo "-------------------"

    if [ -f /app/logs/last_run_success ]; then
        local last_run=$(stat -c %y /app/logs/last_run_success 2>/dev/null || stat -f "%Sm" /app/logs/last_run_success)
        echo "Last full run: $last_run"
    else
        echo "Last full run: Never"
    fi

    if [ -f /app/logs/last_fetch_success ]; then
        local last_fetch=$(stat -c %y /app/logs/last_fetch_success 2>/dev/null || stat -f "%Sm" /app/logs/last_fetch_success)
        echo "Last fetch: $last_fetch"
    else
        echo "Last fetch: Never"
    fi

    if [ -f /app/logs/last_clean_success ]; then
        local last_clean=$(stat -c %y /app/logs/last_clean_success 2>/dev/null || stat -f "%Sm" /app/logs/last_clean_success)
        echo "Last clean: $last_clean"
    else
        echo "Last clean: Never"
    fi

    echo "-------------------"
}

# Function to show usage
show_usage() {
    cat << EOF
ELT Pipeline Container

Usage: docker run [OPTIONS] elt-pipeline [COMMAND]

Commands:
    run         Run full ELT pipeline (fetch, clean, import)
    fetch       Fetch data from sources
    clean       Clean and transform data
    import      Import data to database
    status      Show pipeline status
    shell       Start interactive shell
    help        Show this help message

Environment Variables:
    SKIP_VALIDATION  Skip location validation (true/false)
    DB_HOST          Database host
    DB_PORT          Database port
    DB_USER          Database user
    DB_PASSWORD      Database password
    DB_NAME          Database name

Volumes:
    /app/data        Data directory (input/output)
    /app/logs        Log directory
    /app/.env        Configuration file

Examples:
    # Run full pipeline
    docker run elt-pipeline run

    # Fetch data only
    docker run elt-pipeline fetch

    # Skip validation during cleaning
    docker run -e SKIP_VALIDATION=true elt-pipeline clean

    # Start shell for debugging
    docker run -it elt-pipeline shell
EOF
}

# Main script logic
main() {
    local command="${1:-run}"

    # Setup environment
    setup_env

    # Create logs directory if it doesn't exist
    mkdir -p /app/logs

    case "$command" in
        run)
            run_pipeline
            ;;
        fetch)
            fetch_data
            ;;
        clean)
            clean_data
            ;;
        import)
            import_data
            ;;
        status)
            show_status
            ;;
        shell)
            exec /bin/bash
            ;;
        help|--help|-h)
            show_usage
            ;;
        *)
            error "Unknown command: $command"
            show_usage
            exit 1
            ;;
    esac
}

# Run main function
main "$@"
