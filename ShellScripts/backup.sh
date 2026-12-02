#!/bin/bash
mkdir -p "$HOME/DeveloperPortfolio_Backups"
tar -czf "$HOME/DeveloperPortfolio_Backups/backup_$(date +%Y%m%d_%H%M%S).tar.gz" Linux ShellScripts
echo "Backup completed successfully"
echo "Date: $(date)"
