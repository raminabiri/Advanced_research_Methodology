#!/usr/bin/env sh
# Copy the launcher created by the Debian package into the user's desktop.
set -eu

source=/usr/share/applications/SRMA\ Course.desktop
if [ ! -f "$source" ]; then
  source=$(find /usr/share/applications -maxdepth 1 -type f -name '*.desktop' \
    -exec grep -l -E '^Exec=.*srma-course-desktop([[:space:]]|$)' {} + | head -n1)
fi
if [ ! -f "$source" ]; then
  printf '%s\n' 'Install the .deb package first.' >&2
  exit 1
fi

target=$(xdg-user-dir DESKTOP 2>/dev/null || true)
if [ -z "$target" ] || [ "$target" = "$HOME" ]; then
  target="$HOME/Desktop"
fi
mkdir -p "$target"
launcher="$target/SRMA Course.desktop"
if [ -e "$launcher" ]; then
  printf 'A desktop shortcut already exists: %s\n' "$launcher" >&2
  exit 1
fi
install -m 755 "$source" "$launcher"
if command -v gio >/dev/null 2>&1; then
  if ! gio set "$launcher" metadata::trusted true 2>/dev/null; then
    printf 'Could not mark the shortcut as trusted; use the desktop menu to allow launching it.\n' >&2
  fi
fi
printf '%s\n' "$launcher"
