#!/bin/sh
# Build a local review sheet from the first frame of an exported image.
set -eu

if [ "$#" -ne 2 ]; then
  echo 'Usage: preview.sh IMAGE NEW-SHEET.png' >&2
  exit 2
fi
src=$1
out=$2

command -v magick >/dev/null || { echo 'ImageMagick 7 (magick) is required.' >&2; exit 1; }
[ -f "$src" ] || { echo "Not a local file: $src" >&2; exit 1; }
case "$out" in
  *.png) ;;
  *) echo 'Choose a .png output path.' >&2; exit 2 ;;
esac

# Read via stdin so local filenames are not interpreted as ImageMagick options.
magick identify -format 'Source: %m %wx%h, %b\n' '-[0]' < "$src"

# Refuse to overwrite an existing sheet. Build each row from the same in-memory image.
set -C
magick '-[0]' -auto-orient -colorspace sRGB -write mpr:source +delete \
  -gravity center -background '#f5f5f4' -bordercolor '#f5f5f4' \
  \( \( mpr:source -resize 320x -border 8 \) \
     \( mpr:source -resize '160x160^' -extent 160x160 -border 8 \) +append \) \
  \( \( mpr:source -resize '320x160^' -extent 320x160 -border 8 \) \
     \( mpr:source -resize '320x180^' -extent 320x180 -border 8 \) +append \) \
  -append -strip png:- < "$src" > "$out"

printf 'Sheet: %s\nTop: original aspect and square. Bottom: 2:1 and 16:9.\n' "$out"
