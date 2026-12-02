#!/bin/bash
echo "System Information"
echo "Date: $(date)"
echo "Hostname: $(hostname)"
echo "Current User: $(whoami)"
echo "Memory Usage:"
free -h
echo "Disk Usage:"
df -h
