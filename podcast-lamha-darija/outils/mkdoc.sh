#!/bin/bash
# usage: mkdoc.sh spec.json out.docx  -> out.docx + out.pdf
set -e
node "$(dirname "$0")/mkdoc.js" "$1" "$2"
zip -d "$2" '*/' >/dev/null 2>&1 || true
python3 /root/.claude/skills/synced/21aacdd2-9558-4796-b499-0fb5d0a573cb_6e7a0bcc-a2b0-42b2-9e5b-46afb1c21bc2/docx/scripts/office/soffice.py --headless --convert-to pdf --outdir "$(dirname "$2")" "$2" >/dev/null 2>&1
ls -la "${2%.docx}.pdf" | awk '{print $5, $9}'
