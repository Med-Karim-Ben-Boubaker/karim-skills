#!/usr/bin/env bash
# Stand-in for the LLM call: reads a message on stdin, prints it in house style.
read -r first
printf 'feat: %s\n' "$first"
