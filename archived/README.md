# Archive Policy

**NEVER DELETE FILES - ALWAYS ARCHIVE HERE**

## Structure
```
archived/
├── YYYY-MM-DD/           # Date-based folders
│   ├── original-path/    # Mirrors original location
│   └── deletion-log.md   # Why files were archived
```

## Process
1. Create date folder: `YYYY-MM-DD`
2. Create subfolder matching original path
3. Move files (don't copy)
4. Document reason in `deletion-log.md`

## Example
To archive `src/old-module.py`:
```bash
mkdir -p archived/2026-01-18/src
mv src/old-module.py archived/2026-01-18/src/
echo "old-module.py - Replaced by new-module.py" >> archived/2026-01-18/deletion-log.md
```

## Why This Policy?

1. **Recoverability** - Old code can be retrieved if needed
2. **Audit trail** - Know what was removed and why
3. **Safety** - Prevents accidental permanent loss
4. **Git history** - Archives are tracked in version control
