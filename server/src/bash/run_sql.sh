export MYSQL_PWD='password'
# Define the target file pattern
FOLDER="../../sql/*.sql"

# Loop through all files matching the pattern
for file in $FOLDER; do
    # Check if it is a file (ignores directories)
    # Note: We must use "$file" (lowercase) here
    if [ -f "$file" ]; then
        echo "Processing SQL script: $file"
        
        # We use "$file" here as well
        mysql -u root --password=password < "$file"

    fi
done
unset MYSQL_PWD